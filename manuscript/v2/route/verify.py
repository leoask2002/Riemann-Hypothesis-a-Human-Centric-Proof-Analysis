"""Recheck and regenerate all route chapters. Python 3.10+, standard library."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sqlite3
from urllib.parse import quote

HERE=Path(__file__).resolve().parent
PIN='40e56bab026552e089d7afcfeff08d2defb9c005'
BASE='https://github.com/leanprover-community/riemann-hypothesis/blob/'+PIN+'/src/'
OUTPUTS=dict(enumerate(['riemannHypothesis','riemannZeta_eq_zero_re','LFunction_ne_zero_of_half_lt_re',
                       'LFunction_eq_zero_re','LFunction_eq_zero_re_of_isPrimitive'],1022210))
EXTRA=['J-Aζ','J-log','J-native','J-local','J-Eis','J-toric','J-frame']
OPEN=set('G08 G13 G14 G17 G31 J09 J12 J14 J16 J18 J20'.split())
CHAPTERS=[
 ('01','Analytic windows and the signed moment',['A%02d'%i for i in range(1,12)]),
 ('02','From poles to the five conclusions',['A%02d'%i for i in range(12,22)]),
 ('03','Character fields, auxiliary primes and representations',['G%02d'%i for i in range(1,10)]),
 ('04','Prime costs, common choices and local fields',['G%02d'%i for i in range(10,19)]),
 ('05','Theta kernels, periods and sections',['G%02d'%i for i in range(19,28)]),
 ('06','Determinants, slopes and coherent data',['G%02d'%i for i in (29,30,31,32,33,34,35,49,50,51)]),
 ('07','Eight additions found by tracing the source',['R%02d'%i for i in range(1,9)]),
 ('08','Analytic connections and the Galois row',['J%02d'%i for i in range(1,10)]),
 ('09','Arithmetic and geometry on compatible inputs',['J%02d'%i for i in range(10,21)]),
 ('10','The common window and the exported statements',['J%02d'%i for i in range(21,28)]),
 ('11','Seven additional compatibility checks',EXTRA),
]
def canonical(obj):
    return json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=1)+'\n'
def require(test,detail):
    if not test: raise ValueError(detail)
def route(tree,start,target):
    if start in tree['absent']:return []
    seen=set(); path=[start]
    while start!=target:
        require(start not in seen, 'Cycle in breadth-first witness')
        seen.add(start)
        next_id,mask=tree['edges'][str(start)]
        require(mask in (1,2,3) and 0<=next_id<1063440,'Invalid edge')
        start=next_id
        path.append(start)
    return path
def audit(data,paths):
    expected={k for n,t,ids in CHAPTERS for k in ids}
    require(len(expected)==sum(len(ids) for n,t,ids in CHAPTERS)==100,'Bad chapter partition')
    require(data['release']==PIN and set(paths)==set(map(str,OUTPUTS)),'Wrong target or revision')
    rows=data['rows']; D=data['declarations']; files=data['source_files']
    require(len(rows)==100 and {r['id'] for r in rows}==expected,'Missing or duplicate row')
    require({r['id'] for r in rows if r['status']=='open'}==OPEN,'Open population changed')
    require({r['id'] for r in rows if r['status']=='scope'}=={'G07'},'G07 must stay separate')
    require(set(data['pair_masks'])=={r['id'] for r in rows if r['kind']=='operation' and r['pin_basis']=='register'},'Pair population')
    require(all(m in (0,1,2,3) for m in data['pair_masks'].values()),'Invalid direct mask')
    require(len(data['inputs'])==6 and all(re.fullmatch('[a-f0-9]{64}',s) for s in data['inputs'].values()),'Input fingerprints')
    totals=Counter((r['kind'],r['status']) for r in rows)
    require(totals=={('operation','derived'):60,('operation','scope'):1,('operation','open'):5,
                     ('junction','derived'):28,('junction','open'):6},'Totals')
    used=set(OUTPUTS); n_pins=0
    for r in rows:
        k=r['id']
        require((k[0]=='J')==(r['kind']=='junction') and r['argument'] and r['name'],k)
        require((k in EXTRA)==(r['pin_basis']=='supplementary'),k)
        require((k in OPEN)==bool(r.get('remaining')),k)
        require((k in OPEN or k=='G07')==bool(r.get('historical_example')),k)
        if 'historical_example' in r:
            a=r['historical_example']
            require(a['url'].startswith('https://') and a['source'] and a['comparison'],k)
        require(set(r['linked_cards'])-expected==({'G28'} if k=='J20' else set()),k)
        for side in ('left','right'):
            require(r[side],k)
            for n,L in r[side]:
                used.add(n); n_pins+=1
                d=D[str(n)]
                require(1<=(L or d['line'])<=files[d['file']]['lines'],k)
    require(set(map(int,D))==used,'Unexpected declarations')
    require({d['file'] for d in D.values()}==set(files),'Source population')
    for k,d in D.items():
        f=files[d['file']]
        require(d['name'] and d['file'].endswith('.lean') and '..' not in d['file'] and 1<=d['line']<=f['lines']
                and re.fullmatch('[a-f0-9]{64}',f['sha256']),k)
    absent=0; reachable=0; n_edges=0
    for n,name in OUTPUTS.items():
        require(D[str(n)]['name']==name and D[str(n)]['file']=='Main.lean',name)
        tree=paths[str(n)]; covered=set()
        require(set(tree['absent'])<=used and not (set(tree['absent']) & set(map(int,tree['edges']))),'Invalid absence')
        for start in used:
            seq=route(tree,start,n)
            if not seq:absent+=1
            else:
                reachable+=1
                covered.update(seq[:-1])
        require(covered==set(map(int,tree['edges'])),'Tree contains unrelated edges')
        n_edges+=len(covered)
    return {'operations':66,'junctions':34,'derived_operations':60,'derived_junctions':28,
            'open':11,'scope':1,'row_pins':n_pins,'declarations_including_exports':len(D),'lean_files':len(files),
            'direct_original_pairs':sum(bool(x) for x in data['pair_masks'].values()),
            'reachable_anchor_export_pairs':reachable,'absent_anchor_export_pairs':absent,'edges_across_witness_trees':n_edges}

def db_check(data,paths,db):
    for k,d in data['declarations'].items():
        require(db.execute('select name,file,line from nodes where id=?',(int(k),)).fetchone()==
                (d['name'],d['file'],d['line']),k)
    def edge(a,b):
        q=db.execute('select kind_mask from edges where prerequisite=? and consumer=?',(a,b)).fetchone()
        return q[0] if q else 0
    for r in data['rows']:
        if r['id'] in data['pair_masks']:
            require(edge(r['left'][0][0],r['right'][0][0])==data['pair_masks'][r['id']],r['id'])
    for t in paths.values():
        for k,(b,m) in t['edges'].items():
            require(edge(int(k),b)==m,(k,b))
def src_check(data,src):
    for f,entry in data['source_files'].items():
        raw=(src/f).read_bytes()
        require(hashlib.sha256(raw).hexdigest()==entry['sha256'] and len(raw.decode().splitlines())==entry['lines'],f)
def link(data,anchor):
    n,L=anchor
    d=data['declarations'][str(n)]
    line=L or d['line']; file=d['file']
    return f"[{d['name']} · {n} · L{line}]({BASE}{quote(file,safe='/')}#L{line})"
def render(data,paths,write=False):
    docs=HERE/'chapters'
    if write: docs.mkdir(exist_ok=True)
    rows={r['id']:r for r in data['rows']}
    for code,title,ids in CHAPTERS:
        txt=[f'# {code} · {title}',
             'A derived step is a local implication at its stated inputs. A source link identifies the location of a step in the pinned release. It does not certify the independent historical derivation.']
        if int(code)>=8:
            txt += ['The two sides identify related passages. They need not be a direct proof edge or appear in dependency order. The associated operation IDs are reading aids.']
        if code=='11':
            txt += ['These seven rows had blank link fields in the old table. The locations below were recovered from source, including the three earlier sets of supplementary node IDs.']
        for k in ids:
            r=rows[k]
            name='Representation input recorded under the large-image label' if k=='G07' else r['name']
            txt.append('## '+k+' · '+name)
            badge={'scope':'Scope correction','derived':'Derived at stated inputs','open':'Open inference'}[r['status']]
            txt.append('**'+badge+'.** '+r['argument'])
            if r.get('later'):txt.append('**Scope of the later result.** '+r['later'])
            if r.get('remaining'):txt.append('**Still required.** '+r['remaining'])
            if r.get('historical_example'):
                a=r['historical_example']
                txt.append('**Historical comparison.** '+a['comparison']+f" [{a['source']}]({a['url']})")
            if r.get('passages'): txt.append('**Earlier passages.** '+r['passages'])
            if r.get('linked_cards'):
                txt.append('Related operations include '+', '.join(x for x in r['linked_cards'] if x!='G28')+'.'+(' G28 was a teaching example in the earlier index and is excluded from the on-route count.' if k=='J20' else ''))
            for side,prefix in zip(['left','right'],['Input','Use'] if r['kind']=='operation' else ['First passage','Second passage']):
                txt.append(prefix+' · '+' · '.join(link(data,p) for p in r[side]))
            if k in data['pair_masks']:
                txt.append({0:'These two locations have no direct edge in the compiled graph.',1:'The compiled reference occurs in the type.',2:'The compiled reference occurs in the body.',3:'The compiled reference occurs in both the type and the body.'}[data['pair_masks'][k]])
            misses=[]
            for n in dict.fromkeys(p[0] for p in r['left']+r['right']):
                missing=[name for target,name in OUTPUTS.items() if n in paths[str(target)]['absent']]
                if missing:misses.append(str(n)+' has no path to '+('any export' if len(missing)==5 else ', '.join(missing)))
            if misses:txt.append('**Reachability qualification.** '+'. '.join(misses)+'.')
        content='\n\n'.join(txt)+'\n'
        require(len(content)<30000,code)
        target=docs/(code+'.md')
        if write:target.write_text(content,encoding='utf-8',newline='\n')
        else:require(target.read_text(encoding='utf8')==content,'Chapter mismatch '+code)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true',help='regenerate Markdown from the audited JSON')
    p.add_argument('--src',type=Path,help='checkout src directory, exact bytes at pinned commit')
    p.add_argument('--db',type=Path,help='rankings.sqlite for pinned graph checks')
    p.add_argument('--full',action='store_true',help='rerun all five search trees, including negative findings, requires --db')
    p.add_argument('--row',help='print one row and the shortest recorded anchor paths to the five outputs')
    args=p.parse_args()
    data,paths=(json.loads((HERE/name).read_text(encoding='utf8')) for name in ('rows.json','paths.json'))
    result=audit(data,paths)
    render(data,paths,args.write)
    if args.src:
        src_check(data,args.src)
        result['source_bytes_checked']=True
    if args.db:
        db=sqlite3.connect(args.db.resolve().as_uri()+'?mode=ro',uri=True)
        db_check(data,paths,db)
        result['database_edges_checked']=True
        if args.full:
            from build import graph_paths
            require(graph_paths(db,set(map(int,data['declarations'])))==paths,'Path replay differs')
            result['full_graph_rebuilt']=True
    elif args.full:p.error('--full requires --db')
    if args.row:
        r=next((x for x in data['rows'] if x['id']==args.row),None)
        if not r:p.error('Unknown row')
        print(canonical(r))
        for n in dict.fromkeys(x[0] for x in r['left']+r['right']):
            for end,name in OUTPUTS.items():
                print(n,name,route(paths[str(end)],n,end) or 'no directed path')
    print(canonical(result))

