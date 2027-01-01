"""Check all 11,755 old pairs under an enlarged supplier set, and the new joint readings."""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import sys
from roles41 import load_graph,key,HERE,read as table
from roles51 import source
from single32 import read,save


def screen(out,kids,known,mark):
    changes=[]
    tally=Counter()
    later={key(r) for g in 'defg' for r in table(HERE/('joint52'+g+'.csv'))}
    origin={key(r) for r in read('all-pairs42')}
    covered={key(r) for r in read('outside42') if r['reason']=='covered'}
    assert len(origin)==330 and len(covered)==449
    @lru_cache(None)
    def patterns(c):
        family=[known[x] for x in kids[c]]
        # To test for a pair with no common input, take the union of inputs carrying x.
        return {b:overlap(b,family) for b in bits(known[c]) if b!=mark.get(c)}
    def overlap(b,family):
        z=0
        for r in family:
            if b&r:
                z|=r
        return z
    def bits(n):
        while n:
            k=n&-n
            yield k
            n-=k
    ids={b:x for x,b in mark.items()}
    for j,r in enumerate(read('pairs51'),2):
        c,a,b=map(int,key(r))
        assert a in kids[c] and b in kids[c]
        l,h=known[a],known[b]
        before=r['reason']
        w=z=''
        if l==h:
            after='equal'
        elif l&h in (l,h):
            after='contained'
        elif any((l|h)&known[t]==l|h for t in kids[c]):
            after='covered'
        else:
            after='distributed'
            for x in bits(l&~h):
                miss=(h&~l)&~patterns(c)[x]
                if miss:
                    y=miss&-miss
                    assert not any(x&known[t] and y&known[t] for t in kids[c])
                    w,z=ids[x],ids[y]
                    after='first'
                    break
        assert before!='first' or after=='first'
        status='joint' if key(r) in origin|covered|later else 'open'
        assert (key(r) in later)==(before!=after and before in {'contained','equal'})
        tally[before,after,status]+=1
        if before!=after:
            changes.append([j,c,a,b,before,after,w,z,'open' if key(r) in later else status,status])
    print('Old input pairs after enlargement',tally)
    save(out,'shift52','line51 meeting a b before after first_a first_b on_entry interaction',changes)
    save(out,'flow52','before after status count',[[*k,v] for k,v in sorted(tally.items())])


def recount(out):
    # Independent weighted enumeration of all pairwise-intersecting signature families.
    hit=defaultdict(list)
    for r in table(out/'facets52.csv'):
        hit[r['meeting']].append(set(r['suppliers'].split()))
    full={r['meeting']:r for r in table(out/'missed52.csv')}
    assert len(full)==len(hit)==47
    results=[]
    for c,fs in hit.items():
        pattern=Counter(frozenset(i for i,s in enumerate(fs) if t in s) for t in set.union(*fs))
        def walk(p,common,w,n):
            if not common:
                yield n,w
            for i,t in enumerate(p):
                yield from walk([u for u in p[i+1:] if t&u],common&t,w*((1<<pattern[t])-1),n+1)
        counts=list(walk(sorted(pattern,key=lambda a:sorted(a)),set(range(len(fs))),1,0))
        assert min(i for i,n in counts)==3
        weighted=sum(n for i,n in counts)
        assert weighted==int(full[c]['without_new_pair'])
        results.append([c,len(pattern),len(counts),weighted])
    assert sum(r[3] for r in results)==546881385009
    save(out,'recount52','meeting patterns families first_groups_without_new_pair',results)
    sk={r['id'] for r in table(out/'nodes52.csv') if r['kind']=='theorem' and
        r['attribution']=='self' and 'supplier' in r['role'].split()}
    import csv
    csv.field_size_limit(2000000)
    pairs={t for r in table(out/'pair-sites52.csv') if {r['a'],r['b']}<=sk for t in r['meetings'].split()}
    triples=[r for r in table(out/'triples52.csv') if {r['a'],r['b'],r['c']}<=sk]
    print('Named theorem-only selection misses',set(r['meeting'] for r in triples)-pairs)
    print('Named triples by site',Counter(r['meeting'] for r in triples))


def check(out,graph,lean):
    recount(out)
    nodes=load_graph(graph/'dag38.csv')
    todo=[r for r in read('outside42') if r['reason']=='covered']
    old_out={key(r):r for r in read('outside42')}
    for r in table(out/'shift52.csv'):
        if r['before'] in {'equal','contained'}:
            todo.append(old_out[r['meeting'],r['a'],r['b']])
    lookup={key(r):r for r in todo}
    role={(r['meeting'],r['dependency']):r['role'] for r in read('roles51')}
    old={key(r) for r in read('all-pairs42')}
    seen=set()
    sites=defaultdict(Counter)
    codes={}
    anchor=[]
    for group in 'abcdefg':
        name='joint52'+group+'.csv'
        new=table(HERE/name)
        for i,r in enumerate(new,2):
            k=key(r)
            c,a,b=k
            assert k not in seen|old and all(t.strip() for t in r.values()) and None not in r
            assert r['cover']==lookup[k]['cover']
            seen.add(k)
            assert c in nodes
            if c not in codes:
                codes[c]=source(lean,nodes[c])
            x,y,z=[set(nodes[t]['suppliers'].split()) for t in (a,b,r['cover'])]
            assert (x|y)<=z and bool(x-y and y-x)==(group in 'abc')
            assert all(t in nodes[c]['inputs'].split() for t in (a,b,r['cover']))
            nums=list(map(int,r['lines'].split()))
            assert nums==sorted(set(nums)) and all(codes[c][v].strip() for v in nums),(name,i)
            h=sha256('\n'.join(codes[c][v] for v in nums).encode()).hexdigest()
            anchor.append([name+'#L'+str(i),c,a,b,r['cover'],role[c,a],role[c,b],role[c,r['cover']],r['lines'],h])
            roles={role[c,a],role[c,b]}
            sites[c]['new']+=1
            for flag in ('unused','nested','type','apply'):
                sites[c][flag]+=int(flag in roles)
    assert seen==set(lookup) and len(seen)==634
    assert len(old|seen)==964
    for r in read('pairs51'):
        c=r['meeting']
        sites[c]['all']+=1
        sites[c]['prior']+=int(key(r) in old)
        sites[c]['left']+=int(key(r) not in old|seen)
    assert sum(v['left'] for v in sites.values())==10791
    print('Pairs newly read',len(anchor),'sites',len(codes),'line incidences',sum(len(x[-2].split()) for x in anchor))
    print('New flags',sum(sites.values(),Counter()),'fully read sites',sum(not v['left'] for v in sites.values()))
    save(out,'joint52','reading meeting a b cover role_a role_b role_cover lines sha256',anchor)
    save(out,'queue52','meeting pairs prior new left unused nested type apply',[
        [c,*(v[k] for k in ('all','prior','new','left','unused','nested','type','apply'))]
        for c,v in sorted(sites.items(),key=lambda p:int(p[0]))])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(*map(Path,sys.argv[1:4]))
