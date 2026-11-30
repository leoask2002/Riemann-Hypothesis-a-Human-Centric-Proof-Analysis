"""Inventory mathematical results, literal proposition interfaces and documented objects.

Run from the workspace: python analysis/clustering/selection/select_results.py
Requires NumPy, the pinned source archive and the preceding rankings database.
"""
import csv
import json
import re
import sqlite3
import sys
import zipfile
from collections import Counter, defaultdict
from contextlib import ExitStack
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ANALYSIS = HERE.parents[1]
sys.path.insert(0, str(ANALYSIS))
from audit_source import authenticated_parts, regular_members

LABELS = ['other context', 'theorem or lemma', 'documented mathematical object',
          'explicit Prop interface', 'notation', 'generated']
OBJECTS = {'Formalism.BasicNotions.D7', 'Formalism.BasicNotions.Ranks'}
PREDICATE_KINDS = {'def', 'abbrev', 'class', 'inductive', 'structure'}
# Catch tokens glued to delimiters/assignments. Comments/strings stay one unit.
TOKENS = re.compile(r'/-|-/|--[^\n]*|"(?:\\.|[^"\\])*"|:=|=>|[(){}⦃⦄\[\]:]|[\w\'!?]+|[^\s]')


def literal_prop(command, short_name):
    """High-precision surface evidence. Skip nested binders, comments and strings."""
    seen_name = False
    depth = comment = 0
    result = []
    after_colon = False
    for m in TOKENS.finditer(command):
        t = m[0]
        if t == '/-':
            comment += 1
        elif t == '-/' and comment:
            comment -= 1
        elif comment or t.startswith('--') or t.startswith('"'):
            continue
        elif not seen_name:
            seen_name = (t == short_name)
        elif t in ('(', '[', '{', '⦃'):
            depth += 1
            if after_colon and depth == 1:
                result.append('binder')
        elif t in (')', ']', '}', '⦄'):
            depth -= 1
            if depth < 0:
                return False
        elif depth == 0:
            if t in (':=', 'where'):
                return result == ['Prop']
            if t == ':':
                after_colon, result = True, []
            elif after_colon:
                result.append(t)
    return False


def select(db):
    n = db.execute('SELECT count(*) FROM nodes').fetchone()[0]
    category = np.zeros(n, dtype='uint8')
    groups = defaultdict(list)
    for i, name, file, line, kind in db.execute('SELECT id,name,file,line,kind FROM nodes ORDER BY id'):
        if kind in ('theorem', 'lemma'):
            category[i] = 1
        elif name in OBJECTS:
            category[i] = 2
        elif kind in ('notation', 'generated'):
            category[i] = LABELS.index(kind)
        if line > 0:
            groups[file].append((line, i, name.rsplit('.', 1)[-1] if kind in PREDICATE_KINDS else None))
    checked = Counter()
    with ExitStack() as stack:
        parts, _ = authenticated_parts(ANALYSIS / 'data', stack)
        for path, raw in regular_members(parts):
            file = path.removeprefix('lean/src/')
            if file not in groups:
                continue
            group = sorted(groups.pop(file))
            content = raw.decode('utf-8').split('\n')
            next_line = len(content) + 1
            for j in range(len(group) - 1, -1, -1):
                line, i, short_name = group[j]
                if short_name and not category[i]:
                    checked['visited'] += 1
                    # Stop before the next declaration in this file; count the conservative cap.
                    bound = min(next_line - 1, line - 1 + 180)
                    candidate = '\n'.join(content[line - 1:bound])
                    if ': Prop' in candidate or re.search(r':\s*Prop\b', candidate):
                        if literal_prop(candidate, short_name):
                            category[i] = 3
                            checked['prop_interfaces'] += 1
                    if next_line - line > 180:
                        checked['ranges_limited_to_180_lines'] += 1
                if j and line != group[j-1][0]:
                    next_line = line
    if groups:
        raise ValueError('Unmatched source files: ' + str(len(groups)))
    return category, dict(checked)


def cone(n, sources, consumers, flags, eligible, body, targets):
    keep = eligible[sources] & eligible[consumers]
    if body:
        keep &= (flags & 2) != 0
    src, dst = sources[keep], consumers[keep]
    order = np.argsort(dst, kind='stable')
    dependencies = src[order]
    offsets = np.r_[0, np.cumsum(np.bincount(dst, minlength=n))]
    destination_mask = np.zeros(n, dtype=np.uint8)
    lens = []
    for bit, root, _ in targets:
        seen = np.zeros(n, dtype=bool)
        seen[root] = True
        current = np.array([root], dtype=np.int32)
        depth = 0
        while len(current):
            start = offsets[current]
            widths = offsets[current + 1] - start
            if not widths.sum():
                break
            picks = np.arange(widths.sum()) + np.repeat(start - np.r_[0, np.cumsum(widths)[:-1]], widths)
            following = np.unique(dependencies[picks]); current = following[~seen[following]]
            seen[current] = True
            depth += int(bool(len(current)))
        destination_mask[seen] |= bit
        lens.append([int(seen.sum()), depth])
    return destination_mask, {'edges': len(src), 'target_size_depth': lens, 'union': int((destination_mask != 0).sum()),
        'all_five': int((destination_mask == 31).sum()), 'eligible': int(eligible.sum())}


def main():
    result = ANALYSIS / 'results'
    db = sqlite3.connect((result / 'rankings.sqlite').resolve().as_uri() + '?mode=ro', uri=True)
    category, scan = select(db)
    n = len(category)
    proof = category == 1
    extended = (category >= 1) & (category <= 3)
    consumers = np.load(result / 'dest.npy', mmap_mode='r')
    flags = np.load(result / 'edge_kind_mask.npy', mmap_mode='r')
    offsets = np.load(result / 'offsets.npy', mmap_mode='r')
    sources = np.repeat(np.arange(n,dtype=np.int32), np.diff(offsets))
    targets = list(db.execute('SELECT t.bit,n.id,n.name FROM target_key t JOIN nodes n ON t.name=n.name ORDER BY t.bit'))
    full_mask = np.fromiter((r[0] for r in db.execute('SELECT target_mask FROM scores ORDER BY id')), dtype=np.uint8, count=n)
    masks = {}
    summary = {'classification': dict(zip(LABELS, np.bincount(category, minlength=len(LABELS)).tolist())),
               'source_read': scan, 'targets': targets, 'graphs': {}}
    for key, eligible, body in [('theorems_body',proof,True),('theorems_type_or_body',proof,False),
                                ('interfaces_body',extended,True),('interfaces_type_or_body',extended,False),
                                ('without_notation_or_generated',category < 4,False)]:
        mask, report = cone(n,sources,consumers,flags,eligible,body,targets)
        masks[key] = mask
        if np.any((mask & full_mask) != mask):
            raise ValueError('An induced graph cannot add reachable targets')
        report['proof_union'] = int(np.sum(proof & (mask > 0)))
        report['proof_intersection'] = int(np.sum(proof & (mask == 31)))
        summary['graphs'][key] = report
    summary['all_context_proof_union'] = int(np.sum(proof & (full_mask > 0)))
    summary['all_context_proof_intersection'] = int(np.sum(proof & (full_mask == 31)))
    summary['all_context_five_mask_distribution_theorems'] = np.bincount(full_mask[proof],minlength=32).tolist()
    summary['all_context_source_kinds'] = dict(db.execute('SELECT kind,count(*) FROM nodes GROUP BY kind'))
    for low, high in [('theorems_body','theorems_type_or_body'),('theorems_body','interfaces_body'),
                      ('interfaces_body','interfaces_type_or_body'),('interfaces_type_or_body','without_notation_or_generated')]:
        assert np.all((masks[low] & masks[high]) == masks[low])
    # Matrix of relation counts from role to role, separating type-only/body-only/dual.
    pair_codes = category[sources].astype('int32') * len(LABELS) + category[consumers]
    counts = np.bincount(pair_codes * 4 + flags, minlength=len(LABELS)**2 * 4).reshape(len(LABELS),len(LABELS),4)
    with (HERE/'role_edges.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(['prerequisite_role','consumer_role','type_only','body_only','both'])
        for i,a in enumerate(LABELS):
            for j,b in enumerate(LABELS):
                w.writerow([a,b,*counts[i,j,1:].tolist()])
    with (HERE/'filter_memberships.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['id','role','full_mask',*masks])
        for i,row in enumerate(zip(category,full_mask,*masks.values())):
            w.writerow([i,*map(int,row)])
    (HERE/'filter_summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding='utf-8')
    with zipfile.ZipFile(HERE/'result-selection.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for name in ('filter_memberships.tsv','role_edges.csv','filter_summary.json','select_results.py'):
            z.write(HERE / name, name)
        z.write(ANALYSIS/'audit_source.py','audit_source.py')
    print(json.dumps(summary,ensure_ascii=True))


if __name__ == '__main__':
    main()
