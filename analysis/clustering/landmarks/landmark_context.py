"""Compare the exact transitive theorem contexts of 36 source-verified landmarks."""
import csv
import itertools
import json
import sqlite3
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ANALYSIS = HERE.parents[1]
ROOT_NAMES = ['riemannHypothesis', 'riemannZeta_eq_zero_re', 'LFunction_ne_zero_of_half_lt_re',
              'LFunction_eq_zero_re', 'LFunction_eq_zero_re_of_isPrimitive']
# Select named arithmetic interfaces before consulting overlaps. Excludes the final wrappers and headline targets.
CANDIDATES = ['UpperTheory.One.vwin_of_row', 'UpperTheory.Top.topDesWin',
    'UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter', 'UpperTheory.Zero.LLC.recTExists',
    'UpperTheory.Comparison₂.core_gm', 'Deduction.zeroFree_of_rpow_window',
    'UpperTheory.Comparison₂.windowInequality_of_artinInputs', 'PositivityTheory.Xj7N.small_sections_injective',
    'UpperTheory.Lit.every_character_of_theta_integrals_local_matching',
    'SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt',
    'UpperTheory.Top.shape_closed_link_n_of_green', 'Formalism.HC.level_of_tiedWin',
    'GlobalTheory.LocalData.isLocalField', 'Formalism.HC.zeroFreeOn_of_tiedWin_cyc']


def backwards_graph(src, dst, flags, allowed, body):
    keep = allowed[src] & allowed[dst]
    if body:
        keep &= (flags & 2) != 0
    src, dst = src[keep], dst[keep]
    return src[np.argsort(dst,kind='stable')], np.r_[0,np.cumsum(np.bincount(dst,minlength=len(allowed)))]


def closure(root, graph, proof):
    dep, off = graph
    seen = np.zeros(len(proof),dtype=bool)
    seen[root] = True
    layer = np.array([root],dtype=np.int32)
    while len(layer):
        start = off[layer]; width = off[layer + 1] - start
        if not width.sum():
            break
        index = np.arange(width.sum()) + np.repeat(start - np.r_[0,np.cumsum(width)[:-1]],width)
        following = np.unique(dep[index]); layer = following[~seen[following]]
        seen[layer] = True
    bits = int.from_bytes(np.packbits(seen & proof,bitorder='little').tobytes(),'little')
    return bits


def optimize(names, sets, size, js):
    eligible = [i for i,n in enumerate(names) if n in CANDIDATES and size[i] >= 2]
    rows = []
    for group in itertools.combinations(eligible,5):
        pairs = [js[i,j] for i,j in itertools.combinations(group,2)]
        a,b,c,d,e = (sets[i] for i in group)
        union = (a|b|c|d|e).bit_count()
        repeated = sum(size[i] for i in group) - union
        rows.append((group,union,sum(pairs)/10,max(pairs),repeated))
    max_union = max(row[1] for row in rows)
    strategies = {'minimum_mean_jaccard': min(rows,key=lambda x:(x[2],-x[1],x[0])),
        'maximum_coverage': min(rows,key=lambda x:(-x[1],x[2],x[0])),
        'minimum_mean_jaccard_at_least_95_percent_of_best_coverage':
            min((r for r in rows if r[1] * 100 >= 95 * max_union),key=lambda x:(x[2],-x[1],x[0]))}
    substantial = [r for r in rows if min(size[i] for i in r[0]) >= 10000 and r[1] * 100 >= 90 * max_union]
    if substantial:
        strategies['minimum_mean_jaccard_at_least_10000_each_and_90_percent_best_coverage'] = min(substantial,key=lambda x:(x[2],-x[1],x[0]))
    return {'eligible': [names[i] for i in eligible], 'subsets_evaluated':len(rows), 'max_union':max_union,
            'solutions':{k:{'names':[names[i] for i in v[0]], 'union':v[1], 'mean_jaccard':v[2],
                          'maximum_pair_jaccard':v[3], 'duplicate_memberships':v[4],
                          'sizes':[size[i] for i in v[0]]} for k,v in strategies.items()}}


def main():
    result = ANALYSIS/'results'
    db = sqlite3.connect((result/'rankings.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
    with (ANALYSIS/'pillars/source_anchors.csv').open(encoding='utf-8',newline='') as f:
        landmarks = list(csv.DictReader(f))
    ids = [int(r['id']) for r in landmarks]; names = [r['name'] for r in landmarks]
    assert len(set(names)) == len(landmarks) == 36 and set(CANDIDATES).issubset(names)
    kinds = [r[0] for r in db.execute('SELECT kind FROM nodes ORDER BY id')]
    proof = np.fromiter((k in ('theorem','lemma') for k in kinds),dtype=bool)
    no_notation = np.fromiter((k not in ('notation','generated') for k in kinds),dtype=bool)
    dst = np.load(result/'dest.npy',mmap_mode='r'); off = np.load(result/'offsets.npy',mmap_mode='r')
    src = np.repeat(np.arange(len(proof),dtype=np.int32),np.diff(off))
    flags = np.load(result/'edge_kind_mask.npy',mmap_mode='r')
    report = {'release':'40e56bab026552e089d7afcfeff08d2defb9c005','landmarks':landmarks,'views':{}}
    with (HERE/'pair_contexts.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['view','row_id','column_id','row_size','column_size','both','union','jaccard','row_fraction_in_column','row_root_in_column_cone'])
        for view,allowed,body in [('body_theorems',proof,True),('transparent_support',no_notation,False)]:
            graph = backwards_graph(src,dst,flags,allowed,body)
            bits = [closure(i,graph,proof) if allowed[i] else 0 for i in ids]
            sizes = [b.bit_count() for b in bits]; js={}; matrix=[]
            for i, a in enumerate(bits):
                row=[]
                for j,b in enumerate(bits):
                    shared=(a&b).bit_count(); union=sizes[i]+sizes[j]-shared
                    jac=shared/union if union else None; frac=shared/sizes[i] if sizes[i] else None
                    root_in_column=bool((b>>ids[i])&1) if proof[ids[i]] else None
                    w.writerow([view,ids[i],ids[j],sizes[i],sizes[j],shared,union,jac,frac,root_in_column]);row.append(shared)
                    js[i,j]=jac
                matrix.append(row)
            headline = [bits[names.index(n)] for n in ROOT_NAMES]
            a,b,c,d,e=headline
            report['views'][view]={'sizes':sizes,'intersections':matrix,'five_union':(a|b|c|d|e).bit_count(),
                                  'five_intersection':(a&b&c&d&e).bit_count(),'optimization':optimize(names,bits,sizes,js)}
    (HERE/'landmark_context.json').write_text(json.dumps(report,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    with zipfile.ZipFile(HERE/'landmark-matrices.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
        for n in ('landmark_context.py','landmark_context.json','pair_contexts.tsv'):
            z.write(HERE/n,n)
    for key,v in report['views'].items():
        print(key, v['five_union'],v['five_intersection'],json.dumps(v['optimization'],ensure_ascii=True))


if __name__=='__main__':
    main()
