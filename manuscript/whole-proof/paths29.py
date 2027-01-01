"""Read direct theorem pairs one level beneath the J20 and J18 consumers."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re
import subprocess
import sys

import numpy as np
from paths import check, connection

PIN = '40e56bab026552e089d7afcfeff08d2defb9c005'
ROOT = Path(__file__).resolve().parent
ANCHORS = (245508,968290)
CONTEXT = {113962,123198}


def save(out, stem, columns, rows):
    with (out / ('paths29-'+stem+'.csv')).open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)


def listing(xs):
    return ' '.join(str(x) for x in sorted(xs))


def read_calls(sources, names):
    # Rows give the receiving theorem, then the arguments supplied by other
    # named theorem results. Project through local binders as documented.
    groups = {
        245507: [(11,245421,245506)],
        315104: [(19,309141,315103)],
        315681: [(255,315680,315127)],
        315764: [(11,315762,315763),(12,315762,315763)],
        454905: [(16,454904,354715)],
        620641: [(19,616127,616136),(19,0,616127,620635)],
        622505: [(37,621609,621744),(38,621610,621609,620916),
                 (46,622502,621642),(49,620916,621755,622502,622504)],
        780357: [(32,780319,780348,780320),(32,780320,780348)],
        780363: [(34,621609,621650),(35,621610,621609,780362),
                 (42,622502,621642),(45,780362,621755,622502,622504)],
    }
    # The grid proof is a single application expression. Recover its tree
    # directly, retaining duplicate occurrences. The only projection on
    # a named proof in the expression is intSt_and_archSt.1.
    c=620732
    ns={key.split('.')[-1]:k for k,key in names[c].items()}
    assert len(ns)==38
    stack=[[]]
    rows=[]
    seen=Counter()
    for line in range(25,45):
        for tok in re.findall(r"[()]|[A-Za-z_][A-Za-z_0-9]*",sources[c][line-1]):
            if tok=='(':
                stack.append([])
            elif tok==')':
                term=stack.pop()
                assert term
                head,*rest=term
                stack[-1].append(head)
                if rest:
                    rows.append((*head,*(a for _,a in rest)))
            elif tok in ns:
                stack[-1].append((line,ns[tok]))
                seen[ns[tok]]+=1
    assert len(stack)==1 and len(stack[0])==2
    (line,a),(_,b)=stack[0]
    rows.append((line,a,b))
    groups[c]=sorted(rows)
    assert set(ns.values())==set(seen)
    assert sum(seen.values())==49 and sum(len(row)-2 for row in rows)==48
    assert len({(a,b) for _,a,*bs in rows for b in bs})==45
    print("Grid occurrences",sum(seen.values()),"repeated",[(k,n) for k,n in sorted(seen.items()) if n>1])
    print("Grid edges",sum(len(row)-2 for row in rows),"distinct",len({(a,b) for _,a,*bs in rows for b in bs}))
    return groups


def finite_controls():
    # A universe of three formal requirements with all possible bad images.
    # A family is represented by an eight-bit vector indexed by image mask.
    def excluded(m,t):
        return all(not (m>>a & 1) or a&t!=t for a in range(8))
    def witness(m):
        return next((t for t in range(8) if excluded(m,t)),None)
    count=0
    for a in range(256):
        assert (witness(a) is None)==bool(a>>7)
        for b in range(256):
            s,t=witness(a),witness(b)
            assert (witness(a|b) is None)==(s is None or t is None)
            if s is not None and t is not None:
                assert excluded(a|b,s|t)
            count+=1
    assert witness((1<<1)|(1<<2)|(1<<4))==3
    # Two epsilon values and three candidate grid constants. Compare
    # one parameter for both epsilon values with a choice after epsilon.
    joint=pointwise=0
    for fit in range(8):
        for norm in range(8):
            for a in range(8):
                for b in range(8):
                    s=fit&norm
                    good=bool(a&b&s)
                    assert good==any(all((x>>i)&1 for x in (fit,norm,a,b)) for i in range(3))
                    joint+=good
                    pointwise+=bool(a&s and b&s)
    assert joint<pointwise
    print("Finite pairs of bad families",count,"joint and pointwise grid tests",joint,pointwise)


def run(work,address,bridge,lean,out):
    out.mkdir(exist_ok=True,parents=True)
    rec=ROOT/'receipts'
    db=connection(work)
    def q(s):
        return db.sql(s).fetchall()
    for row in csv.DictReader((rec/'bridges27-digests.csv').open()):
        if row['file'] in ('fronts.csv','distances.u8'):
            check(bridge/row['file'],row['sha256'])
    [row]=csv.DictReader((rec/'address-digest.csv').open())
    assert row['file']=='pairs.csv'
    check(address/row['file'],row['sha256'])
    db.read_csv(str(address/'pairs.csv'),header=True).create_view('original')
    db.read_csv(str(bridge/'fronts.csv'),header=True).create_view('front')
    db.sql('create table ar as select c::int c,p::int p from front where named=1')
    db.sql("""create table raw as select src_id c,dst_id p from e where via='value'""")
    db.sql("""create table direct as select c,p from raw join k on p=k.id where
          k.origin='project' and k.kind='theorem' and k.aux_rule='self'""")
    db.sql("""create table entry as select c as anchor,p as c from direct where c in (245508,968290)""")
    db.sql("""create table branch as select x.c,x.p v,f.p,1+f.depth dep from raw x join front f
             on f.c=x.p where x.c in (245508,968290) and not f.named
             union all select c,p,p,1 from direct where c in (245508,968290)""")
    db.sql("create table typ as select src_id c,dst_id v from e where via='type' and src_id in(245508,968290)")
    pv=defaultdict(set)
    shared=defaultdict(set)
    depth={}
    for c,p,v,t,d in q('select c,p,v,typ.v is not null,dep from branch left join typ using(c,v) order by c,p,dep,v'):
        pv[c,p].add(v)
        if t:
            shared[c,p].add(v)
        depth.setdefault((c,p),(d,v))
    assert depth=={(c,p):(d,v) for c,p,d,v in q('select c,p,depth,via from front where c in (245508,968290)')}
    save(out,'first','consumer supplier depth chosen all_first_steps also_in_type',
         [(c,p,*depth[c,p],listing(v),listing(shared[c,p])) for (c,p),v in sorted(pv.items())])
    direct={c:{p for a,p in pv if a==c and depth[c,p][0]==1} for c in ANCHORS}
    first={c:a for a,c in q('select anchor,c from entry')}
    assert len(first)==19 and all({c for c in first if first[c]==a}==direct[a] for a in ANCHORS)
    names=defaultdict(dict)
    for c,p,name in q('select d.c,d.p,k.name from direct d join entry using(c) join k on d.p=k.id order by 1,2'):
        names[c][p]=name
    # Use the same complete projection order as Review 27, zero-based.
    grouped=q('select c,count(*) n from ar group by c order by c')
    start={}
    total=0
    for c,n in grouped:
        if c in first or c in ANCHORS:
            start[c]=total
        total+=n*(n-1)//2
    assert total==58028980
    hops=np.memmap(bridge/'distances.u8',mode='r',dtype='u1')
    pos=defaultdict(dict)
    for c,p in q('select c,p from ar where c in (245508,968290) or c in (select c from entry) order by c,p'):
        pos[c][p]=len(pos[c])
    def index(c,a,b):
        i,j=pos[c][a],pos[c][b]
        assert i<j
        return start[c]+j*(j-1)//2+i
    old=set()
    for f in ('nesting-register.csv','scope-readings.csv'):
        for r in csv.DictReader((rec/f).open()):
            old.add(tuple(int(r[k]) for k in ('c','left_id','right_id')))
    assert len(old)==5806
    for c in ANCHORS:
        ps=set(pos[c])
        print("Anchor",c,len(ps),len(direct[c]),len({v for p in ps for v in pv[c,p]}),
              sum(len(pv[c,p]) for p in ps),sum(1 for p in ps if shared[c,p]))
        assert sum(int(hops[index(c,a,b)]>0) for a,b in combinations(sorted(ps),2))=={245508:461,968290:3182}[c]
        assert all((c,a,b) in old for a,b in combinations(sorted(direct[c]),2))
        print("old",sum(cc==c for cc,a,b in old),"shared entry histogram",
              Counter((len(shared[c,p])>0,len(pv[c,p])>1) for p in ps))
    assert {p for c,p in pv if c==ANCHORS[0]} & {p for c,p in pv if c==ANCHORS[1]} == {
        p for c,p in pv if c==ANCHORS[0] and shared[c,p]}
    assert [sum(142110 in pv[a,p] for p in pos[a]) for a in ANCHORS]==[120,120]
    assert [sum(142110==depth[a,p][1] for p in pos[a]) for a in ANCHORS]==[118,76]
    assert [sum({142110}==pv[a,p] for p in pos[a]) for a in ANCHORS]==[117,38]
    assert [sum(shared[a,p]==pv[a,p] for p in pos[a]) for a in ANCHORS]==[117,64]
    assert {p for p in pos[245508] if not shared[245508,p]}-direct[245508]=={142799}
    internal=q("""select c,left_id,right_id,ordinal from original where c in (select c from entry)
                and left_depth=1 and right_depth=1 and body_mask=31""")
    ords={(c,a,b):d for c,a,b,d in internal}
    assert len(ords)==len(internal)==1171
    # Verify locations of all named suppliers, first steps and direct consumers.
    nodes={315686,620651,620884,967365}|set(first)|set(ANCHORS)|{p for c,p in pv}|set().union(*pv.values())|set().union(*(set(x) for x in names.values()))
    decls=q('select id,name,file,start_line,end_line,thm_mask from k where id in ('+','.join(map(str,nodes))+') order by id')
    assert len(decls)==len(nodes)
    def git(*args):
        return subprocess.check_output(['git','-C',lean,*args])
    assert git('rev-parse','HEAD').decode().strip()==PIN
    files=sorted({r[2] for r in decls})
    hashes={p.split('\t')[1]:p.split()[2] for p in git('ls-tree','-r',PIN,'--',*files).decode().splitlines()}
    assert set(hashes)==set(files)
    contents={}
    sources={}
    for f in files:
        b=(lean/f).read_bytes()
        import hashlib
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==hashes[f]
        contents[f]=b.decode().splitlines()
    locations=[]
    for k,n,f,a,b,m in decls:
        assert 1<=a<=b<=len(contents[f]) and m==31,(k,n,a,b,m)
        sources[k]=contents[f]
        url=f'https://github.com/leanprover-community/riemann-hypothesis/blob/{PIN}/{f}#L{a}-L{b}'
        locations.append([k,n,m,url,sha256('\n'.join(sources[k][a-1:b]).encode()).hexdigest()])
    save(out,'sites','id name mask url span_sha256',locations)
    print('Locations',len(nodes),len(files))
    groups=read_calls(sources,names)
    rows=[]
    pair_rows=[]
    calls=[]
    for c in sorted(first):
        edges=set()
        partners=defaultdict(set)
        paired=set()
        for ln,x,*xs in groups.get(c,[]):
            assert x in names[c] or x==0
            assert all(y in names[c] for y in xs)
            calls.append([c,ln,x,' '.join(map(str,xs))])
            if x:
                edges.update((x,y) for y in xs)
            paired.update((x,*xs))
            paired.discard(0)
            for a,b in combinations(sorted(xs),2):
                partners[a,b].add(x)
        subset=set()
        cnt=Counter()
        for a,b in combinations(sorted(names[c]),2):
            key=c,a,b
            idx=index(*key)
            if key in old:
                cnt['old']+=1
                continue
            subset.add(key)
            immediate=sorted(x for x,y in [(a,b),(b,a)] if (x,y) in edges)
            sib=partners[a,b]
            label=('context' if {a,b}&CONTEXT else 'feeds' if immediate else
                   'joint' if sib else 'separate')
            cnt[label]+=1
            pair_rows.append([first[c],c,a,b,idx,hops[idx],label,listing(immediate),listing(sib),ords[key]])
        if subset:
            assert c in groups and set(names[c])-CONTEXT==paired
        rows.append([first[c],c,len(names[c]),cnt['old'],len(subset),
                     *(cnt[g] for g in ('context','feeds','joint','separate'))])
    assert len(pair_rows)==794 and sum(r[3] for r in rows)==377
    assert len(set(r[4] for r in pair_rows))==794
    assert Counter((r[6],r[5]>0) for r in pair_rows)=={
        ('context',False):15,('context',True):9,('feeds',False):64,('feeds',True):4,
        ('joint',False):128,('separate',False):569,('separate',True):5}
    assert sum(bool(r[7]) and bool(r[8]) for r in pair_rows)==4
    assert len(set(ords)|old)==6600 and len(set(ords)&old)==377
    print("New dispositions",Counter(r[6] for r in pair_rows),"nested",sum(r[5]>0 for r in pair_rows))
    save(out,'readings','anchor c left_id right_id offset hops relation recipient common_recipient original_ordinal',pair_rows)
    save(out,'calls','c line recipient arguments',calls)
    save(out,'consumers','anchor c inputs old new context feeds joint separate',rows)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    finite_controls()
    run(*map(Path,sys.argv[1:]))
