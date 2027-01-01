"""Replay the first readings for the remaining selected sites of Review 22."""
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re
from string import ascii_letters
import sys

HERE=Path(__file__).resolve().parent
LETTERS=ascii_letters[26:]+ascii_letters[:26]
# In ascending supplier id order. These are judgments, not inferred from line numbers.
ANNOTATIONS="""129336 locate=C coordinate=A generate=B
139744 volume=A norm=D determinant=C positivity=B
139745 volume=A slopes=BC determinant=D inequality=E
143000 margin=A windows=BC
143001 levels=A specialize=B
143006 specialize=AB
143628 filter=B orthogonality=C normalize=AD
143629 primitive=A coset=B
143650 powers=A cutoff=B diagonal=C split=E unramified=F multiple=D ramified=G
143669 scale=A expansion=E partner=B cut=FG colour=IH complement=DC
143678 sum=A cardinality=B
143679 estimate=A weight=B balance=C sum=D
143689 integral=A split=B character=C sum=D core=E size=F
144607 value=CAD cardinality=B
144659 admissibility=AB normalization=C
145190 logarithm=A pole=B
145251 integrability=A term=B exchange=CD logarithm=E
145262 integrability=B norm=C exchange=D ramp=A
145264 nonzero=A ramp=B
145265 abstract=A change=B principal=C other=D
145266 character=G growth=D inverse=A measurable=B conjugate=C integral=E nonzero=F
145270 integrability=B kernel=A
145272 chernoff=A power=B
145282 integral=B maximum=A
145291 tails=A window=B coefficient=C
145300 finite=A real=B
145309 finite=A equidistant=B
145323 cauchy=A derivative=B
145326 window=A location=B dichotomy=C nearest=D positive=E pole=G regular=F contradiction=H
145329 image=A function=B
145330 pole=B apply=C logarithm=D nonzero=A
145333 apply=AB
145334 family=A window=B
145339 reduce=A levels=B window=C hypotheses=D family=E
150999 sphere=A cast=B coefficients=C relation=D
151003 relation=C range=AB cardinality=D
203033 substitute=A frobenius=B power=C segment=D minor=E
217728 context=A membership=B
237846 link=E remainder=G size=F map=AD twist=H selection=I closure=BCJ rows=KLM division=N design=PO conclude=QRSTUV
238732 order=B bound=ACD identity=E exceptional=JK twist=LM field=FGH size=I
240280 pair=A constant=B box=C lift=D auxiliary=E logarithm=F
240473 primes=A type=B rank=C modulus=D
245419 specialize=AB
245420 construct=A norm=B progression=C
329968 linear=BC injective=A square=D derivative=E opposite=F parabolic=G onto=H scalar=IJ recover=K
330040 triple=A kernels=B descend=C growth=E model=FG other=D scalar=H
395952 induction=DEFG constant=C good=H quotient=I twist=J unramified=AB
396315 stage=DFGLMN factor=B plane=O lattice=P orientation=QR constant=A descend=E rescale=S transport=HIT forms=JUV pair=K cast=W units=CX
571321 sum=AB
630364 scalar=BC factors=DE product=A
630369 spectrum=A unitary=B commute=C scalar=D
899760 apply=AB
967954 field=B injective=A
968294 apply=A green=B hypotheses=C bounds=D
1043712 finite=B units=D expansion=AC exponent=F representative=G valuation=H product=E
1044064 denominator=E field=D absolute=B nonzero=AC toric=F transport=G twisted=HI reflection=J
1065959 kernel=C lower=D polarization=AE scalar=B
1065960 kernel=B polarization=CD scalar=A
1067113 specialize=AB
1067368 wall=IJ parabolic=EFGH data=ABCD mirabolic=KLMNO assemble=ghj multiply=i all=PQ initial=RS induction=T gallery=UVW crossing=XYZ transfer=a twist=b levi=cd convergence=ef
1075224 assemble=C constant=D inputs=AB
1119506 frame=AD unit=BE evaluate=CF
1119511 exponent=L bundle=MNQ local=E restrict=FCG frame=O basis=AJB change=RS triangle=I evaluate=K inverse=HT determinant=P restriction=D
1138300 apply=AB
1138392 context=A points=CD degree=F chart=B nonzero=E rational=G lower=HI injective=J
1138666 apply=A height=BC
1200125 characters=AB metric=C charts=DE apply=F height=G sections=H nonvanishing=I chow=JKL slim=M
1268819 context=AB artin=H cuspidal=J extension=FGK dimension=L twist=M character=E dual=N injective=O depth=P first=D type=I inflate=CQ
1288099 embed=A tower=B descend=C
1338114 rank=A smooth=B span=C cotangent=D cut=EF maps=GH core=I
1338359 context=AD framed=JKL residue=BC relations=M series=F maximal=N part=IG kernel=H homogeneous=OPQ quotient=E localization=R lift=S obstruction=T detect=U pad=V vanish=W
1347445 context=B apply=C adjoint=D dimensions=EF presentation=G count=H rigid=IJ residual=KLM duality=A reduced=O finite=N
1359347 discriminant=B point=D bound=E exceptional=F degree=A layer=G logs=C valuation=H convert=I
1359839 context=DJ positive=C coefficient=I primes=KG index=F divisibility=BA cases=EM count=N odd=H reduction=LO pullback=P loss=Q split=R nonnegative=S conclude=T
1361385 trace=A integer=B product=CD
1361397 context=A cm=EF rational=DG norm=C classify=J product=H cardinality=I symmetry=BK
1361407 levels=AD restriction=B count=C admissible=EF
1362908 context=AB finite=C data=DE places=F apply=G twist=H
1362909 context=A data=CB local=F universal=DG ring=E presentation=H model=IJ
1363240 ideal=E cotangent=F points=H derivations=I signs=G valuation=JB matrix=C action=K signed=L right=D torus=A conjugation=M compose=NO irreducible=P
1380729 lemma=A endpoints=B symplectic=CD assemble=E first=FGH fifth=I
1388517 apply=AB
1396967 apply=A core=B seed=C congruence=DE
1484106 topology=B positive=C parabolic=DE continuation=H regular=FI height=GA
1484703 apply=AB
1484719 primitive=A reflect=B"""
# Avoid counting the tactic "exact", the wrong overloaded projection or another mul.
LIMITS={(238732,"H"):{57},(396315,"I"):{126,128,130},(396315,"T"):{127,129},
        (1484106,"D"):{30,31},(1484106,"F"):{52}}


def read(name):
    with (HERE/"receipts"/(name+".csv")).open(newline="") as f:
        yield from csv.DictReader(f)


def write(out,name,header,rows):
    with (out/("signed-"+name+".csv")).open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def assign():
    assignments={}
    for line in ANNOTATIONS.splitlines():
        c,*groups=line.split()
        a={}
        for group in groups:
            name,letters=group.split("=")
            for letter in letters:
                assert letter not in a
                a[letter]=name
        assert set(a)==set(LETTERS[:len(a)]) and int(c) not in assignments
        assignments[int(c)]=a
    return assignments


def check(lean,out):
    out.mkdir(parents=True,exist_ok=True)
    marks=assign()
    sites={int(r["c"]):r for r in read("address-sites")}
    suppliers=defaultdict(dict)
    for r in read("address-inputs"):
        suppliers[int(r["c"])][int(r["p"])]=r
    old={(int(r["c"]),int(r["left"]),int(r["right"])) for r in read("review-disposition")}
    descent={(int(r["c"]),int(r["left_id"]),int(r["right_id"])) for r in read("address-descent")}
    assert len(old)==1680 and len(descent)==123 and not old & descent
    addresses={(int(r["c"]),int(r["left_id"]),int(r["right_id"])):int(r["ordinal"]) for r in read("address-pairs")}
    assert len(addresses)==len(set(addresses.values()))==4980
    assert old|descent <= addresses.keys()
    todo=addresses.keys()-old-descent
    assert len(todo)==3177 and {c for c,a,b in todo}==marks.keys()
    items=[]
    roles=[]
    tally=Counter()
    used=set()
    for c,roles_here in sorted(marks.items()):
        s=sites[c]
        ps=sorted(suppliers[c])
        assert len(ps)==len(roles_here)==int(s["inputs"])
        raw=(lean/s["file"]).read_bytes().split(b"\n")
        lo,hi=map(int,[s["start"],s["end"]])
        assert 1<=lo<=hi<=len(raw)
        digest=sha256(b"\n".join(raw[lo-1:hi])).hexdigest()
        group={}
        locations={}
        for p,j in zip(ps,LETTERS):
            r=suppliers[c][p]
            word=r["name"].split(".")[-1]
            rx=re.compile(r"(?<![\w'])"+re.escape(word)+r"(?![\w'])")
            hits={i for i in range(lo,hi+1) if rx.search(raw[i-1].decode())}
            places=LIMITS.get((c,j),hits)
            assert places<=hits
            if (c,j) in LIMITS:
                used.add((c,j))
            group[p]=roles_here[j]
            assert (group[p]=="context")== (not places), (c,p)
            locations[p]=places
            roles.append([c,p,j,word,group[p]," ".join(map(str,sorted(places))),digest])
        for a,b in combinations(ps,2):
            key=c,a,b
            assert key in todo
            x,y=group[a],group[b]
            both=locations[a]&locations[b]
            mode="context" if "context" in [x,y] else ("same" if x==y else "different")
            line="unlocated" if mode=="context" else ("shared" if both else "apart")
            items.append([addresses[key],c,a,b,x,y,mode,line,min(both) if both else ""])
            tally[mode,line]+=1
    assert set(LIMITS)==used
    assert len(items)==3177 and len(roles)==562 and len(marks)==86
    assert {(c,a,b) for _,c,a,b,*_ in items}==todo
    write(out,"roles","c p label supplier_tail step plausible_lines consumer_sha256",roles)
    write(out,"pairs","ordinal c left_id right_id left_role right_role comparison text first_shared",sorted(items))
    write(out,"cross","comparison text count",[[x,y,v] for (x,y),v in sorted(tally.items())])
    print(len(sites),"selected,",len(marks),"new joint sites,",len(roles),"roles,",len(items),"pairs")
    print(sorted(tally.items()))
    print(sum(not r[-2] for r in roles),"unlocated inputs,",len({r[0] for r in roles if not r[-2]}),"sites")
    print("Remaining outside selection",4880686-len(addresses))


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Use assertions")
    check(*map(Path,sys.argv[1:]))
