"""Reconcile the public reader's 114 addresses and 56 directed examples with Shore."""
import csv
import gzip
import json
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZipFile

from bridge import ZIPHASH
from paths import ROOTS, check, connection

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / 'data'
AUDIT = HERE.parents[1] / 'backwards-audit'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def save(path, rows):
    with path.open('w', encoding='utf8', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def run(out, work, lean):
    out.mkdir(exist_ok=True, parents=True)
    info = json.loads((DATA / 'graph-summary.json').read_text())
    base = 'https://github.com/leanprover-community/riemann-hypothesis/blob/' + info['release'] + '/'
    assert tuple(r[1] for r in info['roots']) == ROOTS
    addresses = read(DATA / 'declaration-anchors.csv')
    urls = {int(r['id']): r['source'] for r in addresses}
    examples = [(int(r['prerequisite']), int(r['consumer'])) for r in read(DATA / 'example-edges.csv')]
    frozen = {(int(r['producer']), int(r['consumer'])): r for r in read(AUDIT / 'explicit-pairs.csv')
              if r['tier'] == 'frozen_example'}
    assert len(addresses) == len(urls) == 114
    assert len(examples) == len(frozen) == 56 and set(examples) == frozen.keys()
    ends = {i for edge in examples for i in edge}
    assert len(ends) == 98 and ends <= urls.keys()

    archive = AUDIT / 'rh-backwards-audit.zip'
    check(archive, ZIPHASH)
    legacy = {}
    with ZipFile(archive) as z:
        for part in (1, 2):
            with gzip.open(z.open(f'declarations-{part}.csv.gz'), 'rt', newline='', encoding='utf8') as f:
                for r in csv.DictReader(f):
                    k = int(r['declaration_id'])
                    if k in urls:
                        assert k not in legacy
                        legacy[k] = r
    assert legacy.keys() == urls.keys()
    db = connection(work)
    db.execute('create table selected(reader integer, path varchar, at_line integer)')
    for i, u in urls.items():
        r = legacy[i]
        assert u.startswith(base)
        f, a = unquote(u[len(base):]).split('#L')
        assert f == 'src/' + r['file'] and a == r['line']
        db.execute('insert into selected values (?,?,?)', [i, f, int(a)])
    # Collect every interval hit before using any name or prior kernel mapping.
    hits = db.execute("""select reader,id,name,kind,decl,module,aux_rule,shared_aux,thm_mask,
                        file,start_line,end_line from k join selected on file=path and
                        at_line between start_line and end_line order by reader,id""")
    columns = [c[0] for c in hits.description]
    pool, byid = defaultdict(list), {}
    for row in hits.fetchall():
        t = dict(zip(columns, row))
        pool[t['reader']].append(t)
        assert t['id'] not in byid
        byid[t['id']] = t
    assert len(byid) == 368 and pool.keys() == urls.keys()
    prior = {int(t['matched_owner']): int(t['id']) for t in read(HERE/'receipts/leg-nodes.csv')
             if t['matched_owner'] and t['aux_rule']=='self'}
    owners, members, primary = [], [], {}
    for i, u in urls.items():
        old, group = legacy[i], pool[i]
        matches = [t for t in group if t['name'].removeprefix('_private.' + t['module'] + '.0.')
                   == old['name'] and t['aux_rule'] == 'self' and t['name'] == t['decl']]
        assert len(matches) == 1, (i, matches)
        m, = matches
        primary[i] = m['id']
        assert i != m['id'] and m['thm_mask'] == int(old['export_mask'])
        assert m['kind'] == {'lemma':'theorem','structure':'inductive'}.get(old['kind'], old['kind'])
        assert all(t['decl'] == m['name'] for t in group)
        if i in prior:
            assert prior[i] == m['id']
        a, b = m['start_line'], m['end_line']
        lines = (lean / m['file']).read_text().splitlines()
        assert 1 <= a <= int(old['line']) <= b <= len(lines)
        span = '\n'.join(lines[a-1:b])
        assert span.strip() and lines[int(old['line'])-1].strip()
        owners.append(dict(reader=i, in_examples=int(i in ends), reader_name=old['name'], reader_kind=old['kind'],
                           anchor=u, kernel=m['id'], name=m['name'], kind=m['kind'],
                           span=base+m['file']+f'#L{a}-L{b}', sha256=sha256(span.encode()).hexdigest(),
                           reader_mask=old['export_mask'], kernel_mask=m['thm_mask'],
                           **{'root_'+str(1<<n): int(bool(m['thm_mask'] & (1<<n))) for n in range(5)},
                           candidates=len(group), shared=sum(t['shared_aux'] for t in group),
                           earlier_leg=prior.get(i,'')))
        for t in group:
            members.append(dict(reader=i, kernel=t['id'], name=t['name'], kind=t['kind'], rule=t['aux_rule'],
                                shared=int(t['shared_aux']), main=int(t['id']==m['id']),
                                mask=t['thm_mask'], first=t['start_line'], last=t['end_line']))
    assert len(set(primary.values())) == 114 and len(prior.keys() & urls.keys()) == 108
    assert Counter(r['kernel_mask'] for r in owners) == {31:107, 3:2, 4:1, 8:4}
    # Check that an interval search retained even the aliases and shared auxiliaries
    # attributed elsewhere by name to these same declarations.
    db.execute('create table names(label varchar)')
    db.executemany('insert into names values (?)', [(o['name'],) for o in owners])
    assert {t for t, in db.execute('select id from k join names on decl=label').fetchall()} == byid.keys()
    ids = ','.join(map(str, sorted(byid)))
    raw = db.execute(f"""select dst_id,src_id,via from e where src_id in ({ids})
                       and dst_id in ({ids}) order by dst_id,src_id,via""").fetchall()
    uses = defaultdict(dict)
    for p, c, via in raw:
        if via not in ('type','value'):
            continue
        assert byid[c]['thm_mask'] & ~byid[p]['thm_mask'] == 0
        group = uses[byid[p]['reader'], byid[c]['reader']]
        group[p,c] = group.get((p,c),0) | (1 if via=='type' else 2)
    older = defaultdict(list)
    for row in read(HERE/'receipts/connections.csv'):
        if row['test'] == 'type_or_value' and row['population'] in ('operation','forwarding'):
            older[int(row['left']),int(row['right'])].append(row)
    edges, witnesses = [], []
    for i, j in examples:
        p0, c0 = primary[i], primary[j]
        direct = uses[i,j].get((p0,c0),0)
        assert older[i,j]
        for row in older[i,j]:
            assert (p0,c0,direct) == tuple(int(row[k]) for k in ('left_kernel','right_kernel','raw_direct_mask'))
        admissible = []
        for (p,c), mask in uses[i,j].items():
            a,b = byid[p],byid[c]
            shared = int(a['shared_aux'] or b['shared_aux'])
            witnesses.append(dict(reader_prerequisite=i, reader_consumer=j, prerequisite=p, consumer=c,
                                  reference=('','type','value','both')[mask], shared=shared,
                                  main_pair=int((p,c)==(p0,c0)), prerequisite_role=a['aux_rule'],
                                  consumer_role=b['aux_rule'], prerequisite_mask=a['thm_mask'],
                                  consumer_mask=b['thm_mask']))
            if not shared and mask & 2:
                admissible.append((p,c))
        assert admissible
        p,c = min(admissible, key=lambda z:(z[1]!=c0,z[0]!=p0,z))
        edges.append(dict(reader_prerequisite=i, reader_consumer=j, operations=frozen[i,j]['operation_ids'],
                          reader_reference=frozen[i,j]['kind_mask'], main_prerequisite=p0, main_consumer=c0,
                          main_reference=direct, earlier_relation=older[i,j][0]['relation'],
                          earlier_meeting=older[i,j][0]['meeting'], raw_pairs=len(uses[i,j]),
                          unshared_value_pairs=len(admissible), value_prerequisite=p, value_consumer=c,
                          prerequisite_mask=byid[p]['thm_mask'], consumer_mask=byid[c]['thm_mask']))
    assert Counter(e['main_reference'] for e in edges) == {2:52, 3:2, 0:2}
    assert len(witnesses)==79 and sum(w['shared'] for w in witnesses)==16
    assert uses[760896,554318][89148,1087689] == 2
    assert uses[760896,760896][89051,89148] & 1
    assert set(uses[15274,15278]) == {(110293,v) for v in (110297,110298,320721,329927)}
    save(out/'ids51.csv',owners)
    save(out/'members51.csv',members)
    save(out/'examples51.csv',edges)
    save(out/'references51.csv',witnesses)
    print('Reader IDs',len(owners),'multiple candidates',sum(r['candidates']>1 for r in owners))
    print('Raw references',Counter(w['reference'] for w in witnesses),'example masks',
          Counter(w['consumer_mask'] for w in edges))


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:4]))
