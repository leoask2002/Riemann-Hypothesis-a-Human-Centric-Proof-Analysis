"""Authenticate the routes for the v2 residuals using the original graph and source."""
import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path
import sys
from inspect_release import ROOT, connect, lines
sys.path.insert(0, str(ROOT/'proof-comprehension-v3/checks'))
from junction_paths import find_paths
from verify_cones import incoming

HERE=Path(__file__).resolve().parent
BASE=ROOT/'reconstruction-v2'
PIN='40e56bab026552e089d7afcfeff08d2defb9c005'

# Force coalescing only where the mechanism and mathematical objects agree.
LINKS={
    'P1': 'G02 J11',                       # one pair simultaneously in progressions and twist families
    'P2': 'G04 G51 G06 J09',               # definite descent at one automorphic representation
    'P3': 'G05 G06 J09 J-local',           # restricted local dictionary and one global Galois row
    'P4': 'G06 J09',                       # finite integral congruences and theta change of rank
    'P5': 'G08 G10 G14 J12 J14',           # negative-twist obstruction and 2-adic bounds
    'P6': 'G13 G14 J14',                   # same-orbit valuation certificate, all coefficient primes
    'P7': 'G17 G49 J16',                   # uniform arithmetic and existence on the selected design
    'P8': 'G19 G20 G21 G22 J17',           # matching, kernels, preserved class and scalar
    'P9': 'G19 G23 J-Eis',                 # realization of the normalized period in the standard model
    'P10': 'G25 G27 G31 G49 J16 J18 J20',  # separating tests and integral small sections on one model
    'P11': 'R02 G31 G49 J-toric J20',       # bad-prime period and jet denominators
    'P12': 'G31 G17 J20',                  # length-dependent gain and loss along one admitted chain
    'P13': 'G51 J09',                      # unitary to isobaric GL transfer used by the window
}
SUPPLEMENTARY={'J-local':[546375,533517,556496], 'J-Eis':[655523,685973,556496], 'J-toric':[232335,254339,254347]}
CHECKPOINTS=[514633,502037,556496,552487,519471,514708,559312,559316,514691]
EXPORTS=list(range(1022210,1022215))

def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=HERE/'route-evidence.json')
    args=p.parse_args()
    records={}
    for r in read_csv(BASE/'operations-v2.csv'):
        if r['decision']=='open':
            records[r['id']]=[int(r['producer_id']),int(r['consumer_id'])]
    named={r['junction']:r for r in json.loads((BASE/'junction-routes.json').read_text(encoding='utf-8'))}
    for r in read_csv(BASE/'junctions-v2.csv'):
        if r['decision']!='open':
            continue
        if r['id'] in SUPPLEMENTARY:
            records[r['id']]=SUPPLEMENTARY[r['id']]
        else:
            pair=named[r['name']]
            records[r['id']]=[pair['left']['id'],pair['right']['id']]
    assert set(records)==set(' '.join(LINKS.values()).split()) and len(records)==31
    cone_nodes=set(x for v in records.values() for x in v)
    graph=connect()
    starts,premises=incoming(graph,graph.execute('select count(*) from nodes').fetchone()[0])
    destinations=CHECKPOINTS+EXPORTS
    paths={}
    for end in destinations:
        paths.update(find_paths(end,cone_nodes|set(CHECKPOINTS),starts,premises))
    traversed=set()
    verified={}
    for (a,b),seq in paths.items():
        traversed.update(seq)
        masks=[]
        for u,v in zip(seq,seq[1:]):
            row=graph.execute('select kind_mask from edges where prerequisite=? and consumer=?',(u,v)).fetchone()
            assert row is not None
            masks.append(row[0])
        verified[f'{a}>{b}']={'nodes':seq,'mask':masks}
    headers={}
    for n in sorted(traversed|cone_nodes):
        item=dict(graph.execute('select id,name,file,line from nodes where id=?',(n,)).fetchone())
        item['header']=lines(item['file'])[item['line']-1]
        item['source']='https://github.com/leanprover-community/riemann-hypothesis/blob/'+PIN+'/src/'+item['file']+'#L'+str(item['line'])
        headers[str(n)]=item
    for label,ns in records.items():
        if label.startswith(('G','R')):
            assert graph.execute('select 1 from edges where prerequisite=? and consumer=?',tuple(ns)).fetchone()
        for n in ns:
            assert all(verified[f'{n}>{b}']['nodes'] for b in EXPORTS)
    result={'release':PIN,'operation_and_junction_anchors':records,
            'shared_obligations':{k:v.split() for k,v in LINKS.items()},'checkpoints':CHECKPOINTS,
            'exports':EXPORTS,'header_count':len(headers),'paths':verified,'headers':headers,
            'scope':'Shortest paths in the project type/body graph. Empty paths are tested non-reachability. Simultaneous mathematical use is established in the accompanying reports, not by path counts.'}
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'{len(records)} residual rows; {len(LINKS)} shared obligations; {len(headers)} distinct pinned declarations; {len(verified)} path tests.')

if __name__=='__main__':
    main()
