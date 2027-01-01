"""Which larger supplier sets can first occur without any new pair?"""
from collections import Counter,defaultdict
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
import sys
from roles41 import read,RECEIPTS,load_graph
from single32 import save
from paths import ROOTS


def maximal(blocks):
    b=set(blocks)
    return sorted((r for r in b if r and not any(r<t for t in b)),key=lambda a:sorted(a))


def minimum_new(blocks):
    """Minimal sets hitting every complement. Include a singleton for a supplier at the site."""
    if not blocks:
        return set()
    u=frozenset.union(*blocks)
    candidates={frozenset()}
    for b in blocks:
        # A set inside b still needs one supplier outside b.
        t={s for s in candidates if s-b}|{s|{x} for s in candidates if s<=b for x in u-b}
        candidates={s for s in t if not any(h<s for h in t)}
    return candidates


def cliques(vertices,missing):
    """Independent enumeration of maximal cliques by a pivoted Bron-Kerbosch search."""
    adj={x:set(vertices)-{x} for x in vertices}
    for u,v in missing:
        adj[u].remove(v)
        adj[v].remove(u)
    def walk(chosen,possible,excluded):
        if not possible and not excluded:
            yield chosen
            return
        pivot=max(possible|excluded,key=lambda x:len(possible&adj[x]))
        for x in sorted(possible-adj[pivot]):
            yield from walk(chosen|{x},possible&adj[x],excluded&adj[x])
            possible.remove(x)
            excluded.add(x)
    return set(walk(frozenset(),set(vertices),set()))


def polynomial(blocks):
    """All first sets by size via inclusion-exclusion on maximal incoming supplier sets."""
    u=frozenset.union(*blocks)
    terms=Counter({u:1})
    for b in blocks:
        for t,c in list(terms.items()):
            terms[t&b]-=c
    count=[sum(v*comb(len(t),j) for t,v in terms.items()) for j in range(len(u)+1)]
    assert count[:2]==[0,0] and min(count)>=0
    return count


def inspect(nodes,roots,arcs):
    links=defaultdict(set)
    for c,t in arcs:
        links[c].add(t)
    @lru_cache(None)
    def supp(c):
        return frozenset({c} & roots).union(*(supp(t) for t in links[c]))
    used=set()
    def visit(c):
        if c in used:
            return
        used.add(c)
        for t in links[c]:
            visit(t)
    exports={r['name']:k for k,r in nodes.items() if r['name'] in ROOTS}
    assert len(exports)==5
    for c in exports.values():
        visit(c)
    sets={c:supp(c) for c in nodes}
    assert all(sets[c]==roots for c in exports.values()) or len(arcs)<3498
    gathered=set()
    report=[]
    sizes=Counter()
    larger=[]
    for c in sorted(used,key=int):
        u=sets[c]
        if len(u)<2:
            continue
        members=[sets[t] for t in links[c]]
        if c in roots:
            members.append(frozenset([c]))
        blocks=maximal(members)
        if len(blocks)<2:
            continue
        new=minimum_new(blocks)
        assert all(len(a)>=2 and all(a-t for t in blocks) and
                   all(any(a-{x}<=t for t in blocks) for x in a) for a in new)
        for a in new:
            if len(a)>2:
                larger.append((c,' '.join(sorted(a))))
        p={tuple(sorted(a,key=int)) for a in new if len(a)==2}
        assert p=={ab for ab in combinations(sorted(u,key=int),2) if not any(set(ab)<=b for b in members)}
        missing={ab for ab in combinations(sorted(u,key=int),2) if not any(set(ab)<=b for b in members)}
        maxcl=cliques(u,missing)
        assert (maxcl==set(blocks))==all(len(a)==2 for a in new)
        gathered.update((a,b,c) for a,b in p)
        counts=polynomial(blocks)
        assert counts[2]==len(p)
        for j,v in enumerate(counts):
            sizes[j]+=v
        # Cubic enumeration is independent of both the clique and complement computations.
        assert counts[3:4]==([sum(not any(set(x)<=b for b in blocks) for x in combinations(u,3))]
                                if len(u)>=3 else [])
        report.append([c,nodes[c]['name'],len(u),len(blocks),len(maxcl),len(p),sum(counts[3:]),
                       ' '.join(str(q) for q in counts[2:]),
                       '|'.join(' '.join(sorted(z,key=int)) for z in blocks),nodes[c]['url']])
    return sets,gathered,report,sizes,larger,[sets[exports[x]] for x in ROOTS]


def duplicates(out,report,sizes):
    # Two sites can share a first set only inside their intersection. Discard the
    # entire intersection if one incoming block at either site already covers it.
    blocks={r[0]:[set(x.split()) for x in r[-2].split('|')] for r in report}
    repeated=defaultdict(set)
    n=0
    for c,d in combinations(blocks,2):
        a,b=blocks[c],blocks[d]
        cap=set.union(*a)&set.union(*b)
        if any(cap<=t for t in a+b):
            continue
        n+=1
        assert 2<=len(cap)<=7
        for j in range(2,len(cap)+1):
            for v in combinations(sorted(cap,key=int),j):
                if not any(set(v)<=t for t in a+b):
                    repeated[v].update([c,d])
    assert n==31
    for j in range(2,82):
        assert sizes[j]==comb(81,j)+sum(len(z)-1 for x,z in repeated.items() if len(x)==j)
    assert sum(len(z)-1 for z in repeated.values())==226
    print('Repeats',Counter((len(x),len(t)) for x,t in repeated.items()))
    save(out,'repeat51','size suppliers copies sites',[
        [len(x),' '.join(x),len(t),' '.join(sorted(t,key=int))]
        for x,t in sorted(repeated.items(),key=lambda e:(len(e[0]),e[0]))])


def run(out,graph):
    nodes=load_graph(graph/'dag38.csv')
    check=next(i for i in read(RECEIPTS/'index38.csv') if i['file']=='joins38.csv')
    path=graph/check['file']
    assert sha256(path.read_bytes()).hexdigest()==check['sha256']
    should={(r['i'],r['j'],r['meeting']) for r in read(path)}
    roots={c for c,r in nodes.items() if c in r['suppliers'].split()}
    assert len(roots)==81 and len(should)==3294
    roles={(r['meeting'],r['dependency']):r['role'] for r in read(out/'roles51.csv')}
    types={(r['meeting'],r['dependency']) for r in read(out/'typeonly51.csv')}
    value=set(roles)
    baseline={c:frozenset(r['suppliers'].split()) for c,r in nodes.items()}
    assert value=={(c,t) for c,r in nodes.items() for t in r['inputs'].split()}
    trials=[('original',value),('also internal type edges',value|types),
            ('omit unused',{e for e in value if roles[e]!='unused'}),
            ('also omit type and nested',{e for e in value if roles[e] not in ('unused','type','nested')})]
    summary=[]
    diff=[]
    arity=[]
    omitted=[]
    for label,arcs in trials:
        sets,found,report,sizes,larger,reach=inspect(nodes,roots,arcs)
        if label=='original':
            assert sets==baseline and found==should and not larger
            duplicates(out,report,sizes)
            save(out,'higher51','meeting name suppliers blocks cliques new_pairs larger by_size maximal_inputs url',report)
        if label=='omit unused':
            assert found==should
            print('Affected supplier sets after removing unused',sum(sets[c]!=baseline[c] for c in nodes))
        for j in range(2,82):
            arity.append([label,j,comb(81,j),sizes[j]])
        oldpairs={(a,b) for a,b,_ in should}
        newpairs={(a,b) for a,b,_ in found}
        assert newpairs<=oldpairs
        for e in sorted(found^should):
            diff.append([label,*e,'lost' if e in should else 'gained'])
        for c,ss in larger:
            omitted.append([label,c,ss])
        summary.append([label,len(arcs),len(report),len(newpairs),len(found),len(should-found),len(found-should),
                        len(larger),sizes[3],sum(sizes.values()),*map(len,reach),
                        ' '.join(sorted(roots-set.intersection(*map(set,reach))))])
        print(summary[-1])
        if larger:
            print('Examples',larger[:3])
    save(out,'models51','model edges sites pairs meetings lost gained larger_minimal triples all_sets root1 root2 root3 root4 root5 missing_somewhere',summary)
    save(out,'arity51','model size possible first_incidents',arity)
    save(out,'delta51','model supplier1 supplier2 meeting change',diff)
    save(out,'newsets51','model meeting suppliers',omitted)
    # The triangle shows why testing pairs alone is invalid on an arbitrary inventory.
    tri=[frozenset(s) for s in ('ab','bc','ac')]
    assert minimum_new(tri)=={frozenset('abc')} and polynomial(tri)==[0,0,0,1]


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(*map(Path,sys.argv[1:3]))
