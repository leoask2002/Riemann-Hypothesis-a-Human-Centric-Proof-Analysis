"""Join Shore's two unused-argument diagnostics to the audit without altering dependency counts."""
from collections import Counter, defaultdict
import csv,gzip,sys
from hashlib import sha256
from pathlib import Path
from paths import connection
from roles41 import HERE,load_graph,graph_path
from single32 import read,save

HASHES={
    'binders':('396d21cba220e52f4c60679f0d10b081a29e98e0904e32b824898a07424db8aa',
               'c9274555688884668938d4611264aefb3344bc87ed78e9796af1e2fb6a95e323'),
    'deadlet':('47ea1840c9a79d7adad4dbee8d26d98ff71cb10d75938672abd805b618ef623f',
               '34cb8f88b1eb115de86ceb0d59a9800131778863fc995d83b9a463b27600d543')}
PIN='https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/'

def tsv(path,digest):
    assert sha256(path.read_bytes()).hexdigest()==digest
    with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as f:
        return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))

def run(out,graph,work):
    out.mkdir(exist_ok=True,parents=True)
    nodes=load_graph(graph_path(out,graph))
    db=connection(work)
    tags=list(HASHES)
    pos,dropped={},{}
    sets=defaultdict(set)
    places=read('scope-placements')
    catalog=read('register44')
    pop={r['id']:r['population'] for r in catalog}
    assert len(places)==132 and len(pop)==297
    for r in places:
        assert pop[r['id']]==r['population']
        for key in ('left_id','right_id','meeting'):
            if r[key].isdigit() and r[key]!='0':
                sets[r['id']].add(r[key])
    assert len(sets)==100
    wm=read('wider-targets')
    assert {r['id'] for r in wm}=={i for i in pop if pop[i]=='wider'}
    byname={r['nearest_name'] for r in wm if r['main_id']}
    # nearest_next_consumer is a declaration id. Resolve the kernel id separately by name.
    names={}
    for r in wm:
        if not r['main_id']:
            continue
        file='src/'+r['nearest_span'].split('/src/')[-1].split('#')[0]
        cand=db.execute("select id,name from k where file=? and start_line=? and end_line=? and aux_rule='self'",
                        [file,int(r['nearest_start']),int(r['nearest_end'])]).fetchall()
        [(i,name)]=cand
        assert name.endswith(r['nearest_name']) or name.split('.')[-1]==r['nearest_name'].split('.')[-1],(name,r['nearest_name'])
        names[r['nearest_name']]=str(i)
    assert set(names)==byname
    for r in wm:
        if r['main_id']:
            assert r['reach']=='in all five'
            sets[r['id']].update([r['main_id'],names[r['nearest_name']]])
    scope={r['id']:r for r in read('scope-nodes')}
    groups={'route inventory':set(scope),'selected graph':set(nodes),
            'Review 46 queue':{r['meeting'] for r in read('pending46')},
            'local candidates':{r['body'] for r in read('local38')},
            'additional bodies':{r['body'] for r in read('extra44')},
            'wider five-path endpoints':{i for k in sets if pop[k]=='wider' for i in sets[k]}}
    ids=set.union(*groups.values(),*sets.values(),{'1195738','1195739'})
    rows=db.execute(f"""select id,name,kind,thm_mask,file,start_line,end_line from k
                 where id in ({','.join(ids)})""").fetchall()
    info={str(i):(name,kind,m,PIN+file+f'#L{lo}-L{hi}') for i,name,kind,m,file,lo,hi in rows}
    assert set(info)==ids
    for d in (scope,nodes):
        assert all(info[i][0]==r['name'] for i,r in d.items())
    for r in wm:
        if r['main_id']:
            assert info[r['main_id']][0].split('.')[-1]==r['decl'].split('.')[-1],r['id']
    assert all(info[i][2]==31 for i in groups['wider five-path endpoints'])
    data=work/'shore'/'data'
    for tag,(hp,hd) in HASHES.items():
        p=tsv(data/f'removable-hypotheses-{tag}.tsv.gz',hp)
        d=tsv(data/f'relevance-dropped-{tag}.tsv',hd)
        pos[tag]={r['name']:r for r in p}
        dropped[tag]={r['decl'] for r in d}
        assert len(pos[tag])==len(p) and len(dropped[tag])==len(d)
        print(tag,len(p),sum(len(r['removable'].split()) for r in p),len(d))
    def flags(i,tag='deadlet'):
        return pos[tag].get(info[i][0],{}).get('removable','').split()
    def coords(i,tag='deadlet'):
        return [a.split(':',1)[0] for a in flags(i,tag)]
    def summarize(g):
        return [len(g)]+[n for tag in tags for n in (
            sum(bool(flags(i,tag)) for i in g),sum(len(flags(i,tag)) for i in g),
            sum(info[i][0] in dropped[tag] for i in g))]
    header='distinct flagged_b slots_b lost_name_b flagged_d slots_d lost_name_d'
    results=[[k,*summarize(g)] for k,g in groups.items()]
    print(*results,sep='\n')
    save(out,'cohorts47','source '+header,results)
    index=[]
    for r in catalog:
        k=r['id']
        g=sets[k]
        index.append([k,pop[k],' '.join(sorted(g)),*summarize(g),
                      ' '.join(i for i in sorted(g) if flags(i))])
    save(out,'scope47','id population addressed '+header+' flagged_ids',index)
    assert len(index)==297
    print('By scope',Counter(x[1] for x in index if x[2]),Counter(x[1] for x in index if x[-1]))
    sels=[]
    for i in sorted(ids):
        if not flags(i) and not flags(i,'binders'):
            continue
        n,kind,mask,url=info[i]
        for tag in tags:
            if flags(i,tag):
                assert pos[tag][n]['kind']==kind
        sels.append([i,n,kind,mask,' '.join(coords(i,'binders')),' '.join(coords(i)),
                     pos['deadlet'][n]['in_pruned_cone'],url])
    save(out,'flags47','kernel name kind mask binders deadlet remains_d source',sels)
    assert all(coords(i)==coords(i,'binders') for i in scope)
    assert {i for i in nodes if coords(i)!=coords(i,'binders')}=={'1195759','1195760'}
    assert all(coords(i)==['0','17'] and coords(i,'binders')==['0'] for i in ('1195759','1195760'))
    assert coords('1195739')==['18']
    with (HERE/'drops47.csv').open(newline='') as f:
        manual=list(csv.DictReader(f))
    keys=[(i,*a.split(':',1)) for i in scope for a in flags(i)]
    assert len(keys)==32 and keys==[(r['id'],r['index'],r['raw']) for r in manual]
    for r in manual:
        i=r['id']
        assert r['name']==info[i][0] and r['target']==info[i][3],(i,r['target'],info[i][3])
        assert pos['deadlet'][r['name']]['binders']==r['binders']
    assert Counter(r['role'] for r in manual)=={'ignored':14,'forwarded':18}
    # Check the chain where strictness passes into a locally unused proof.
    chain=[1195760,1195759]
    next_id=db.execute("select id from k where name='GlobalTheory.T.good_origin_root_weight_bound'").fetchone()[0]
    chain.extend([next_id,1195739,1195738])
    links=db.execute(f"select src_id,dst_id from e where via='value' and src_id in ({','.join(map(str,chain))})").fetchall()
    assert set(zip(chain,chain[1:]))<=set(links)
    print('Checked source path',chain)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:4]))
