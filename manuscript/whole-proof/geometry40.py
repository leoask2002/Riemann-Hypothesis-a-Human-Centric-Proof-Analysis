"""Trace the named dependencies in hsChain and check the Euclidean estimate by exact sums."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re
import sys


def graph(lines):
    closure={}
    roots={}
    for i,line in enumerate(lines,1):
        m=re.match(r"  have s(\d+) := (.*)",line)
        if not m: continue
        k=int(m[1])
        assert k==i-184==len(closure)+1
        refs=set(map(int,re.findall(r'\bs(\d+)\b',m[2])))
        closure[k]={k}.union(*(closure[j] for j in refs))
        roots[k]=set(re.findall(r'\b(hResK|hAIS|hDBH)\b',m[2])).union(*(roots[j] for j in refs))
    assert lines[364].strip()=='exact ⟨s90, s119, s138, s176, s180⟩'
    return closure,roots


def trace(checkout):
    base=checkout/'src/Development/WeilBound/CoreStatements/AutomorphicKernels/MoriwakiBigness'
    closure,roots=graph((base/'MoriwakiBigTheorem/HSChain.lean').read_text().splitlines())
    outputs=(90,119,138,176,180)
    assert [len(closure[k]) for k in outputs]==[90,32,136,50,54]
    assert [roots[k] for k in outputs]==[
        {'hResK','hAIS','hDBH'},set(),{'hResK','hAIS','hDBH'},{'hResK','hAIS'},{'hResK','hAIS'}]
    big=closure[90]|closure[119]
    hs=closure[138]|closure[176]|closure[180]
    assert big|hs==set(range(1,181)) and big-hs=={118,119}
    assert closure[90]<=closure[138] and closure[176]<=closure[180]
    assert (len(big),len(hs),len(big&hs))==(119,178,117)
    print('Moriwaki',len(big),'HSUse',len(hs),'shared',len(big&hs))


def norm2(x):
    return sum(a*a for a in x)


def test_rounding():
    # Rows are basis vectors of an integer sublattice. They need not generate Z^r.
    points=outcomes=sharp=0
    for r in range(1,5):
        for slope in (-3,-1,0,1,2):
            for scale in (1,2):
                b=[[scale if i==j else slope if i+1==j else 0 for j in range(r)]
                   for i in range(r)]
                for x in product((F(0),F(1,3),F(1,2),F(3,4)),repeat=r):
                    expected=sum(t*(1-t)*norm2(u) for t,u in zip(x,b))
                    total=mean=0
                    best=None
                    for v in product((0,1),repeat=r):
                        p=1
                        for t,y in zip(x,v):
                            p*=t if y else 1-t
                        error=norm2(sum((t-y)*u[j] for t,y,u in zip(x,v,b)) for j in range(r))
                        total+=p
                        mean+=p*error
                        best=error if best is None else min(best,error)
                        outcomes+=1
                    assert total==1 and mean==expected
                    radius2=F(r*max(map(norm2,b)),4)
                    assert best<=mean<=radius2
                    if slope==0 and all(t==F(1,2) for t in x):
                        assert best==radius2
                        sharp+=1
                    points+=1
    assert (points,outcomes,sharp)==(3400,46800,8)
    print(points,'points,',outcomes,'corners,',sharp,'orthogonal equality tests')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    trace(Path(sys.argv[1]))
    test_rounding()
