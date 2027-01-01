"""Rebuild joint first meetings beyond the 81 suppliers, on the five project value graphs."""
from collections import Counter,defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from urllib.parse import quote
import sys
import numpy as np
from scipy.sparse.csgraph import breadth_first_order
from owners37 import ROOTS,roots,BASE,inputs
from joins38 import graph
from single32 import connection,read,save
from sets51 import cliques


def bits(n):
    while n:
        k=n&-n
        yield k
        n-=k


def labels():
    notes,priority=inputs()
    cohorts={
        'old81':{int(r['kernel']) for r in read('inventory38')},
        'priority':set.union(*priority.values()),
        'statements':{int(r['kernel']) for r in read('statement-anchors') if r['kernel'].isdigit()},
        'reader':{int(r['kernel']) for r in read('ids51')},
        'additional':set(notes),
        'local':{int(r['body']) for r in read('local48')},
        'placements':{int(r[k]) for r in read('scope-placements')
                      for k in ('left_id','right_id','meeting') if r[k].isdigit()}}
    assert list(map(len,cohorts.values()))==[81,39,183,114,218,35,164]
    assert len(set.union(*cohorts.values()))==448
    link=defaultdict(set)
    for label,vs in priority.items():
        for v in vs:
            link[v].add(label)
    return cohorts,link


def project(g,seeds):
    # Export membership and supplier membership are distinct directions.
    active=np.zeros(g.shape[0],np.uint8)
    for j,k in enumerate(ROOTS):
        active[breadth_first_order(g,roots()[k]['id'],return_predecessors=False)]|=1<<j
    assert np.count_nonzero(active)==1241722
    rev=g.T.tocsr()
    mark={u:1<<j for j,u in enumerate(sorted(seeds))}
    known=defaultdict(int)
    for i,b in mark.items():
        for j in breadth_first_order(rev,i,return_predecessors=False):
            if active[j]:
                known[int(j)]|=b
    assert len(known)==210589
    kids={}
    loops=[]
    for c in sorted(known):
        row=sorted(int(j) for j in g.indices[g.indptr[c]:g.indptr[c+1]] if j in known)
        if c in row:
            loops.append(c)
            row.remove(c)
        kids[c]=row
    assert loops==[274548,341945,510355,626365,864038]
    assert sum(map(len,kids.values()))==3375231
    # A recursive evaluation checks the other direction, and fails on a remaining cycle.
    @lru_cache(None)
    def value(c):
        u=mark.get(c,0)
        for p in kids[c]:
            u |= value(p)
        return u
    for c in kids:
        assert value(c)==known[c]
    for j,k in enumerate(ROOTS):
        assert value(roots()[k]['id'])==sum(b for s,b in mark.items() if active[s]&(1<<j))
    return mark,kids,known,active,loops


def facets(rows):
    mx=[]
    for b in sorted(set(rows),key=lambda t:(-t.bit_count(),t)):
        if not any(v&b==b for v in mx):
            mx.append(b)
    return mx


def minimal(U,F):
    # Retain exactly the inclusion-minimal hitting sets for the complements processed so far.
    keep={0}
    for j,b in enumerate(F):
        prev=keep
        keep={k for k in prev if k&b!=k}
        for k in prev-keep:
            for x in bits(U^b):
                h=k|x
                if all(any((h^v)&f==h^v for f in F[:j+1]) for v in bits(h)):
                    keep.add(h)
    return keep


def union_size(family):
    # Cardinality of a union of power sets, including the empty set if any facet exists.
    terms=Counter()
    for b in family:
        for t,n in list(terms.items()):
            if n:
                terms[t&b]-=n
        terms[b]+=1
    return sum(n*(1<<t.bit_count()) for t,n in terms.items())


def independent(U,F):
    # Supplier membership patterns, including their multiplicities. A minimal nonface
    # has at most one supplier per pattern. Every four labels in a larger minimal
    # nonface would require the four distinct three-out-of-four input patterns.
    groups=defaultdict(list)
    for x in bits(U):
        groups[sum(1<<i for i,b in enumerate(F) if b&x)].append(x)
    sig=sorted(groups)
    assert sig and sig[0]>0
    for four in combinations(F,4):
        assert not all(a&b&c&~d for a,b,c,d in (four[j:]+four[:j] for j in range(4)))
    missing={(a,b) for a,b in combinations(sig,2) if not a&b}
    pairs={x|y for a,b in missing for x in groups[a] for y in groups[b]}
    triples={x|y|z for a,b,c in combinations(sig,3) if a&b and a&c and b&c and not a&b&c
             for x in groups[a] for y in groups[b] for z in groups[c]}
    hidden=0
    if triples:
        # Count every first group without a new pair, including nonminimal supersets.
        full=[sum(x for v in clique for x in groups[v]) for clique in cliques(sig,missing)]
        assert all(any(a&b==a for b in full) for a in F)
        hidden=union_size(full)-union_size(F)
        assert hidden>=len(triples)
    return pairs,triples,hidden


def record(db,lean,indices):
    loc={}
    for i,n,k,r,f,a,b in db.execute("""select id,name,kind,aux_rule,file,start_line,end_line
             from k where id in (select unnest(?)) order by id""",[sorted(indices)]).fetchall():
        assert f.startswith('src/') and '..' not in Path(f).parts
        data=(lean/f).read_bytes().split(b'\n')
        assert 1<=a<=b<=len(data)-int(not data[-1]),(i,n)
        sample=b'\n'.join(data[a-1:b])
        assert sample.strip()
        loc[i]=[n,k,r,BASE+quote(f,safe='/')+f'#L{a}-L{b}',sha256(sample).hexdigest()]
    assert loc.keys()==indices
    return loc


def run(work,lean,out):
    out.mkdir(parents=True,exist_ok=True)
    db=connection(work)
    cohorts,priority=labels()
    seeds=set.union(*cohorts.values())
    mark,kids,known,mask,loops=project(graph(db),seeds)
    ids={b:i for i,b in mark.items()}
    def decode(m):
        return tuple(ids[i] for i in bits(m))
    def join(seq):
        return ' '.join(map(str,seq))
    first=defaultdict(list)
    reports=[]
    details={}
    four_tests=0
    for c in kids:
        u=known[c]
        if u.bit_count()<2:
            continue
        m={p:known[p] for p in kids[c]}
        if u in m.values():
            continue
        if c in mark:
            m[c]=mark[c]
        f=facets(m.values())
        if len(f)<2:
            continue
        four_tests+=sum(1 for _ in combinations(f,4))
        pairs,triples,hidden=independent(u,f)
        assert pairs|triples==minimal(u,f),c
        for k in pairs|triples:
            first[decode(k)].append(c)
        reports.append([c,int(mask[c]),len(kids[c]),u.bit_count(),len(f),len(pairs),len(triples),hidden])
        if triples:
            details[c]=(m,f)
    assert len(reports)==33575
    pairrows=[(*a,join(sites)) for a,sites in sorted(first.items()) if len(a)==2]
    assert {t[:2] for t in pairrows}=={(i,j) for i,j in combinations(sorted(seeds),2) if mask[i]&mask[j]}
    assert sum(len(first[r[:2]]) for r in pairrows)==150809
    triple=sorted((c,*t) for t,cs in first.items() if len(t)==3 for c in cs)
    assert len(triple)==444 and len(details)==47
    assert not set(loops)&set(r[0] for r in reports)
    print('Four-facet tests',four_tests,'sites',len(reports),'pairs',len(pairrows),'triples',
          len({t[1:] for t in triple}),'hidden groups',sum(r[-1] for r in reports))
    save(out,'first52','meeting mask inputs reached facets pairs triples without_new_pair',reports)
    save(out,'pair-sites52','a b meetings',pairrows)
    save(out,'manifest52','file rows sha256',[[f+'.csv',n,sha256((out/(f+'.csv')).read_bytes()).hexdigest()]
         for f,n in [('first52',len(reports)),('pair-sites52',len(pairrows))]])
    # Preserve actual paths for the three proper pairs at every missed triple.
    @lru_cache(None)
    def path(c,x):
        if c==x:
            return (x,)
        return (c,)+min((path(p,x) for p in kids[c] if known[p]&mark[x]),key=lambda t:(len(t),t))
    route={}
    def witness(c,x,y):
        p=min(t for t in kids[c] if known[t]&mark[x] and known[t]&mark[y])
        for a in (x,y):
            route[p,a]=path(p,a)
        return p
    tr=[]
    for c,x,y,z in triple:
        k=mark[x]|mark[y]|mark[z]
        assert k&known[c]==k and all(k&known[p]!=k for p in kids[c])
        src=[witness(c,a,b) for a,b in combinations((x,y,z),2)]
        assert len(set(src))==3
        tr.append([c,x,y,z,*src,join(first[x,y,z]),join(sorted(priority[c])),
                   join(sorted(priority[x]|priority[y]|priority[z]))])
    save(out,'triples52','meeting a b c ab ac bc all_sites meeting_priority supplier_priority',tr)
    save(out,'paths52','input supplier hops value_path',[
         [p,a,len(v)-1,join(v)] for (p,a),v in sorted(route.items())])
    rr={r[0]:r for r in reports}
    bindings=[]
    for c,(m,f) in sorted(details.items()):
        for i,b in enumerate(f,1):
            bindings.append([c,i,join(sorted(t for t in m if m[t]==b)),int(mark.get(c)==b),join(decode(b))])
    save(out,'facets52','meeting ordinal representatives singleton_at_site suppliers',bindings)
    downstream=defaultdict(list)
    for i,vs in kids.items():
        for t in vs:
            if t in details:
                downstream[t].append(i)
    assert set(downstream)==set(details) and all(mask[u]==31 for u in details)
    targets={i for vs in downstream.values() for i in vs}|seeds|set(details)|set(loops)|{t for (p,a),v in route.items() for t in v}
    loc=record(db,lean,targets)
    from screen52 import screen
    screen(out,kids,known,mark)
    save(out,'nodes52','id mask groups priority role name kind attribution url sha256',[
         [i,mask[i],join(k for k,g in cohorts.items() if i in g),join(sorted(priority[i])),
          join(k for k,g in [('supplier',seeds),('triple',details),('loop',loops)] if i in g) or 'path',
          *loc[i]] for i in sorted(targets)])
    save(out,'missed52','meeting mask inputs reached facets pairs triples without_new_pair priority name url',
         [[*rr[c],join(sorted(priority[c])),loc[c][0],loc[c][3]] for c in sorted(details)])
    save(out,'consumers52','meeting consumer mask name span',[
         [t,i,mask[i],loc[i][0],loc[i][3]] for t in sorted(downstream) for i in downstream[t]])
    print('Triple site consumers',sum(map(len,downstream.values())))
    def summary(name,vs):
        p=[cs for t,cs in first.items() if len(t)==2 and set(t)<=vs]
        q=[cs for t,cs in first.items() if len(t)==3 and set(t)<=vs]
        ps=set().union(*p)
        qs=set().union(*q)
        return [name,len(vs),sum(mask[x]!=0 for x in vs),len(p),sum(map(len,p)),len(ps),
                len(q),sum(map(len,q)),len(qs),len(qs-ps)]
    cohorts['anchored']=cohorts['statements']|cohorts['placements']|cohorts['priority']
    cohorts['named_theorems']={i for i in seeds if loc[i][1:3]==['theorem','self']}
    cohorts['common']={i for i in seeds if mask[i]==31}
    cohorts['combined']=seeds
    for j,k in enumerate(ROOTS):
        cohorts[k]={i for i in seeds if mask[i]&(1<<j)}
    stats=[summary(k,vs) for k,vs in cohorts.items()]
    assert stats[0][3:]==[3240,3294,74,0,0,0,0]
    save(out,'populations52','inventory listed active pairs pair_hits pair_sites triples triple_hits triple_sites skipped_sites',stats)
    print(*stats,sep='\n')
    print('source records',len(loc),'routes',len(route),'different inputs',len(set(p for p,a in route)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run(*map(Path,sys.argv[1:4]))
