"""Direct applications at the priority endpoints, their suppliers and G31 uses."""
from collections import Counter, defaultdict
import csv
from hashlib import sha1, sha256
from itertools import combinations
from pathlib import Path
import re
import subprocess
import sys

import numpy as np
from paths import check, connection

PIN = '40e56bab026552e089d7afcfeff08d2defb9c005'
ROOT = Path(__file__).resolve().parent
PRIORITY = 'G31 G08 G13 G14 G17 J09 J12 J14 J16 J18 J20'.split()


def save(out, stem, columns, rows):
    with (out / ('paths30-'+stem+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)


def listing(xs):
    return ' '.join(str(x) for x in sorted(xs))


def values(xs):
    return '('+','.join(map(str,sorted(xs)))+')'


def controls():
    # Exact scalar identities, including Lean's conventions for zero inverses.
    # The log term is fixed when comparing budgets. At H=0 it vanishes.
    from fractions import Fraction as F
    from itertools import product
    cases=0
    for d,H,T,C in product((0,F(1,2),1),range(5),range(5),range(-2,13)):
        if H==0 and T!=0:
            continue
        D=F(1,1-d) if d!=1 else F(0)
        need=(max(F(0), (C/D-T)/H) if D*H else F(0) if C<=0 else None)
        for eta,sqrte in product(range(4),(F(0),F(1,4),F(1,2))):
            B=eta+4*sqrte
            ok=need is not None and need<=B
            assert ok==(C<=D*(T+B*H))
            assert ok==any(C<=D*(T+(a+4*b)*H) for a in range(eta+1)
                           for b in (F(0),F(1,4),F(1,2)) if b<=sqrte)
            cases+=1
    # x=r^3, eps=1/3, CH=2. Test both coefficients at a fixed x and
    # absorption after shifting x0. Include the closed boundary.
    passed=insufficient=0
    for r,n,b,k in product(range(1,9),range(1,6),range(1,5),range(1,26)):
        x=r**3
        K=F(k,4)
        B=K*n*F(r,x)
        for s in (0,B,B+F(1,100),F(6,x*x)):
            good=s*x**2*b<=K*r*n*(x*b)
            assert good==(s<=B)
            if s==F(6,x*x) and x>=6/K:
                assert good
            passed+=int(good)
            insufficient+=int(not good)
    # Removing the factor x*n or replacing the pointwise scale by 6
    # changes the test. At r=2, K=1 and n=2 take s=1/2.
    assert F(1,2)*8**2==2*2*8>6
    print('Budget controls, fits and misses',cases,passed,insufficient)


def run(work,address,bridge,lean,out):
    controls()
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
    db.sql("""create table direct as select src_id c,dst_id p from e join k on dst_id=k.id
              where via='value' and k.origin='project' and k.kind='theorem' and k.aux_rule='self'""")
    base=defaultdict(set)
    links=[]
    for r in csv.DictReader((rec/'connections.csv').open()):
        if r['test']!='value' or r['id'] not in PRIORITY:
            continue
        for k in ('left_kernel','right_kernel','meeting'):
            c=int(r[k])
            base[c].add(r['id'])
            links.append((r['id'],k,c,0))
    assert len(base)==22 and len(links)==33
    ordinary=defaultdict(set)
    for c,p in q('select c,p from direct where c in '+values(base)):
        ordinary[p].update(base[c])
        links.extend((r,'supplier',p,c) for r in base[c])
    users=defaultdict(set)
    for c,p in q("""select src_id,dst_id from e join k on src_id=k.id where via='value'
              and dst_id in (142798,142831) and kind='theorem' and origin='project' and aux_rule='self'"""):
        users[c].add(p)
        links.append(('G31','uses_definition',c,p))
    assert len(users)==8
    tags={c:base.get(c,set())|ordinary.get(c,set())|({'G31'} if c in users else set())
          for c in set(base)|set(ordinary)|set(users)}
    save(out,'links','record role c adjacent', sorted(links))
    names={c:{} for c in tags}
    for c,p,n in q('select c,p,k.name from direct join k on p=k.id where c in '+values(tags)+' order by 1,2'):
        names[c][p]=n
    print('Base supplier user distinct',len(base),len(ordinary),len(users),len(tags))
    hops=np.memmap(bridge/'distances.u8',mode='r',dtype='u1')
    start={}
    total=0
    compared=set(tags)
    for filename in ('nesting-register.csv','scope-readings.csv','paths29-readings.csv'):
        compared.update(int(r['c']) for r in csv.DictReader((rec/filename).open()))
    for c,n in q('select c,count(*) from front where named=1 group by c order by c'):
        if c in compared:
            start[c]=total
        total+=n*(n-1)//2
    assert total==58028980 and len(hops)==total
    pos=defaultdict(dict)
    for c,p in q('select c,p from front where named=1 and c in '+values(compared)+' order by c,p'):
        pos[c][p]=len(pos[c])
    def index(c,a,b):
        i,j=pos[c][a],pos[c][b]
        assert i<j
        return start[c]+j*(j-1)//2+i
    prior={}
    for f in ('nesting-register.csv','scope-readings.csv','paths29-readings.csv'):
        for r in csv.DictReader((rec/f).open()):
            key=tuple(int(r[k]) for k in ('c','left_id','right_id'))
            assert key not in prior
            prior[key]=(f,int(r['hops']),int(r.get('original_ordinal',r.get('ordinal'))))
    nested=sum(int(hops[index(*key)]>0) for key in prior)
    assert nested==493
    print('Prior, prior nested, expanded nested',len(prior),sum(h>0 for f,h,i in prior.values()),nested)
    assert len(prior)==6600
    ords={(c,a,b):d for c,a,b,d in q('select c,left_id,right_id,ordinal from original where c in '
           +values(tags)+' and left_depth=1 and right_depth=1 and body_mask=31')}
    keys={(c,a,b) for c in names for a,b in combinations(sorted(names[c]),2)}
    print('Differences',len(keys-set(ords)),len(set(ords)-keys),sorted({c for c,a,b in keys-set(ords)}))
    assert keys==set(ords)
    changes=[]
    for key in sorted(keys&set(prior)):
        f,h,i=prior[key]
        assert i==ords[key]
        h2=int(hops[index(*key)])
        if h!=h2:
            changes.append((*key,i,h,h2,f))
    save(out,'distances','c left_id right_id ordinal earlier_hops expanded_hops source',changes)
    assert len(changes)==29 and sum(r[4]==0 for r in changes)==2
    new=keys-set(prior)
    selected={c for c,a,b in new}
    print('New',len(new),len(selected),sum(hops[index(*k)]>0 for k in new))
    print('Old',Counter(prior[k][0] for k in keys&set(prior)))
    assert all((c in selected)==((c,a,b) in new) for c,a,b in keys)
    # Additional source spans used in the conditional frame calculation.
    proof={89246,89301,89432,89433,142803,142804,142806,143691,143692,
           172112,172677,172710,173262,173263,173273,173274,173275,173669,173736}
    nodes=proof|set(names)|set().union(*(set(d) for d in names.values()))
    decls=q('select id,name,file,start_line,end_line,thm_mask,kind from k where id in '+values(nodes)+' order by id')
    assert len(decls)==len(nodes)
    def git(*args):
        return subprocess.check_output(['git','-C',lean,*args])
    assert git('rev-parse','HEAD').decode().strip()==PIN
    files=sorted({r[2] for r in decls})
    hashes={p.split('\t')[1]:p.split()[2] for p in git('-c','core.quotePath=false','ls-tree','-r',PIN,'--',*files).decode().splitlines()}
    assert set(hashes)==set(files),set(files)-set(hashes)
    contents={}
    for f in files:
        b=(lean/f).read_bytes()
        assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==hashes[f]
        contents[f]=b.decode().splitlines()
    locations=[]
    source={}
    for k,n,f,a,b,m,kind in decls:
        assert 1<=a<=b<=len(contents[f]) and m==31,(k,n,a,b,m)
        source[k]={i:contents[f][i-1] for i in range(a,b+1)}
        url=f'https://github.com/leanprover-community/riemann-hypothesis/blob/{PIN}/{f}#L{a}-L{b}'
        locations.append([k,n,kind,m,url,sha256('\n'.join(source[k].values()).encode()).hexdigest()])
    save(out,'sites','id name kind mask url span_sha256',locations)
    print('Locations',len(nodes),len(files))
    evaluate(out,names,tags,users,base,ordinary,source,prior,ords,selected,index,hops)


# Applications with at least two distinct named inputs including the head.
# The keys are consumers, values are (line,recipient,*argument_origins).
# Zero denotes an anonymous recipient, local premise or displayed tuple.
GROUPS={
    144601:[],
    173836:[
        (128,0,173696,173697,173706,173707),
        (133,173719,173720),
        (159,0,173690,173691),
        (187,173763,172739),
        (204,0,173798,173804),
        (221,0,173691,172739,173762,173809),
        (267,173719,173720),
        (290,0,173829,173832,173833,173834,173835),
        (296,0,173761,173769,173770,173793,173794,173797,173807,173808)],
    177043:[
        (706,172005,171847),
        (707,172042,172005),
        (708,172017,172042),
        (709,172050,172017,172005,171847),
        (713,172705,172188,172675),
        (715,172745,173225),
        (715,173225,173261,172042,172050),
        (715,173261,172005),
        (716,173270,172017,172050,172108),
        (717,173562,173589,173270,172017),
        (718,173589,172017,172050,173590,173661),
        (718,173590,172005),
        (720,173836,172188,172705,172745,173270,173855,173562,173857,177008,177042),
        (721,173857,177007)],
    240299:[],
    1038776:[(22,1036298,1038775)],
    1038800:[
        (28,1038799,1038739),
        (29,1038741,1038739),
        (30,1038760,1038739,1038741),
        (31,0,1038739,1038799,1038741,1038760)],
    1038943:[
        (66,1038838,1038804),
        (67,1038839,1038804),
        (68,1038840,1038804),
        (69,1038864,88175,105315,1038824,1038865,846450,846299,1038831,1038833,1038835,1038838,1038839,1038840,1038933,1038938,1038942),
        (77,105315,88175)],
    1359917:[(28,1359588,1359916)],
    1359921:[(33,1359580,1359917,1359920)],
    1361227:[],
    1361228:[(50,613861,1288153)],
    1361230:[(69,1361229,1361193),(79,1361229,1361193),(93,1361229,1361193)],
    143686:[],143687:[],
    241970:[],242145:[],
    242200:[(348,0,242175,242199)],
    242207:[],242212:[],242279:[],242309:[],242319:[],
    242339:[(138,242337,242320),(144,242337,242338)],
    1334900:[],1338121:[],
    1347135:[(31,1347134,1294628)],
    1359564:[],
    1359615:[
        (56,1359607,1359557,1334145,1334146,1334147,1334148),
        (64,1359612,1359613),
        (65,1359614,1359613),(66,1359614,1359613)],
    1359659:[],
    1359669:[(25,1276021,1334709),(32,0,1334709,1276021)],
    1359820:[],
    1359861:[
        (106,1359842,1334678),
        (113,583859,1359853),
        (123,1347323,1359853,583859),
        (124,1359318,1359298,1359853,583859),
        (126,1347435,1359853,583859),
        (144,1359306,1359853)],
    1359889:[
        (55,1334904,1359584),
        (58,1359876,1359584),
        (60,583859,1359876),
        (61,0,1359876,583859),
        (74,1359828,1359584),
        (82,1347435,1359876,583859)],
    1359905:[(27,1359727,1359687)],
    1361170:[
        (242,1286696,1286731),
        (248,1361143,1361144,1286696),
        (250,1361138,1361143),
        (266,1276227,1286731,1361143),
        (281,1287281,1361148),
        (303,1361167,1287242,1290690),
        (327,1361169,1361167),
        (338,1287285,1361167),
        (338,0,1276227,1287281,1287285,1361169)],
    1361171:[
        (46,1323019,1294629,1306114,1324173,1306121,1306122,1305849,1322311,1315548,
         1306219,1281988,1282008,1333067,1334066),
        (46,1324173,1332658,1324527),
        (47,1306122,1294629),
        (47,1305849,1305850),
        (47,1305850,1294628),
        (48,1333067,1288731,1287289),
        (48,1334066,1294628)],
    1361200:[
        (27,1349248,1334872),
        (75,0,1361184,1361191),
        (75,1361191,1334678),
        (87,1361198,1361193)],
    1363489:[
        (81,1361430,1361422),
        (83,1336971,1361422),
        (93,1363488,1361422,1361430)],
    1363573:[
        (88,1288730,1362710),
        (128,1363528,1362710,1363532,1363533),
        (128,1363533,1363532),
        (131,1363546,1362923),
        (133,0,1362710,1288730,1363532,1363528,1363572,1363546),
        (134,1363572,1362710,1363532,1363528)],
    1363661:[
        (93,1288730,1362710),
        (133,1363528,1362710,1363492,1363529),
        (133,1363529,1363492),
        (139,1363592,1363573),
        (143,1363660,1362710,1288730,1363492,1363528,1363572,1363592),
        (144,1363572,1362710,1363492,1363528)],
    1363698:[
        (60,1288730,1362710),
        (64,1275923,1363663),
        (65,1363528,1362710,1363663,1363664),
        (71,1363335,1362923),
        (79,1363362,1362923),
        (91,1346341,1281740),
        (92,1281740,1363365),
        (93,1346394,1363335),
        (96,1346383,1346341,1363666,1346394),
        (98,1363697,1362710,1276119,1288730,1363663,1363528,1363666),
        (99,1363016,1362923)],
    1391934:[(5,1391933,1389225)],
    1392827:[(9,1392416,1392826)],
    1394446:[(44,1392837,1394443,1394445)],
}

def evaluate(out,names,tags,users,base,ordinary,source,prior,ords,selected,index,hops):
    assert set(GROUPS)==selected
    rows=[]
    calls=[]
    evidence=[]
    summary=[]
    for c in sorted(tags):
        context=set()
        if c in selected:
            for p,n in names[c].items():
                token=n.split('.')[-1]
                lines=[i for i,s in source[c].items() if re.search(r"(?<![\w'])"+re.escape(token)+r"(?![\w'])",s)]
                if not lines:
                    context.add(p)
                evidence.append([c,p,token,listing(lines),int(not lines)])
        edges=set()
        same=defaultdict(set)
        for line,x,*xs in GROUPS.get(c,[]):
            assert line in source[c] and (not x or x in names[c])
            assert xs and set(xs)<=set(names[c]) and x not in xs and len(set(xs))==len(xs)
            assert not context.intersection([x]+xs)
            calls.append((c,line,x,' '.join(map(str,xs))))
            if x:
                edges.update((x,y) for y in xs)
            for a,b in combinations(sorted(xs),2):
                same[a,b].add(x)
        cnt=Counter()
        for a,b in combinations(sorted(names[c]),2):
            key=(c,a,b)
            if key in prior:
                cnt['r29' if prior[key][0].startswith('paths29') else 'old']+=1
                continue
            idx=index(c,a,b)
            recipients={x for x,y in ((a,b),(b,a)) if (x,y) in edges}
            sib=same[a,b]
            label=('context' if {a,b}&context else 'feeds' if recipients else
                   'joint' if sib else 'separate')
            rows.append((c,a,b,idx,hops[idx],label,listing(recipients),listing(sib),ords[key]))
            cnt[label]+=1
            cnt['new']+=1
            cnt['nested']+=int(hops[idx]>0)
        summary.append([c,listing(tags[c]),int(c in base),int(c in ordinary),int(c in users),len(names[c]),
                        *(cnt[g] for g in ('old','r29','new','nested','context','feeds','joint','separate'))])
    assert len(rows)==len(set(r[3] for r in rows))==len(set(r[-1] for r in rows))==3732
    assert sum(r[4]>0 for r in rows)==429
    save(out,'readings','c left_id right_id offset hops relation recipient common_recipient original_ordinal',rows)
    save(out,'consumers','c records endpoint_or_meeting supplier G31_user inputs old review29 new nested_new context feeds joint separate',summary)
    save(out,'calls','c line recipient arguments',calls)
    save(out,'tokens','c p token lines context',evidence)
    print('Totals',list(map(sum,zip(*(r[5:] for r in summary)))))
    print('Calls and token records',len(calls),len(evidence),sum(r[-1] for r in evidence))
    print('Relations',Counter((r[5],bool(r[4])) for r in rows),'also joint',sum(bool(r[6] and r[7]) for r in rows))
    print('Stage split',Counter('base' if r[0] in base else 'user' if r[0] in users else 'supplier' for r in rows))
    for tag in PRIORITY:
        sites=[r for r in summary if tag in tags[r[0]]]
        print(tag,len(sites),list(map(sum,zip(*(r[6:] for r in sites)))))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    run(*map(Path,sys.argv[1:]))
