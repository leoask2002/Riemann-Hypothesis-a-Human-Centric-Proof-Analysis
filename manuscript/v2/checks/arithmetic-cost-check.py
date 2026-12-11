"""Finite checks for periodic packing, depth saturation, and exceptional weights."""
from collections import Counter
from math import factorial
from pathlib import Path
import itertools
import subprocess
import sys

def vp(a,p):
    if not a:
        raise ValueError("valuation at zero")
    n=0
    while a%p==0:
        a//=p
        n+=1
    return n

def class_tests():
    total=0
    for p in (2,3,5,7,11,17,19):
        for d in range(1,p):
            if (p-1)%d:
                continue
            ranks=[(i*i+2*i+1)%5 for i in range(d)]
            for w in range(1,83):
                counts=Counter((-h)%d for h in range(1,w+1))
                assert sum(counts[i]*ranks[i] for i in range(d))<=((w+d-1)//d)*sum(ranks)
                assert (w//d)*sum(ranks)<=sum(counts[i]*ranks[i] for i in range(d))
                assert sum(d==1 or (h%d==0) for h in range(1,w+1))==w//d
                total+=1
    return total

def saturation_tests():
    total=0
    for a in range(1,6):
        for divisors in itertools.combinations_with_replacement(range(1,8),3):
            if sum(min(e,a) for e in divisors)<a:
                assert max(divisors)<a
                assert sum(divisors)==sum(min(e,a) for e in divisors)
            if max(min(e,a) for e in divisors)<a:
                assert all(e<a for e in divisors)
            total+=1
    return total

def tower_tests():
    total=0
    for p in (3,5,7,11):
        for w in (7,18,36,55,72):
            u=[(1+p)**h for h in range(1,w+1)]
            for k in (1,w//2,w):
                big=10
                alpha=u[k-1]*(1+p**big)
                lengths=[vp(abs(x-alpha),p) for x in u]
                assert lengths[k-1]==big
                lengths.pop(k-1)
                assert sum(lengths)==w-1+vp(factorial(k-1)*factorial(w-k),p)
                assert sum(lengths)*(p-1)<=(w-1)*p
                total+=1
    return total

def probe_tests():
    residues=[1,4]
    entries=[]
    for t in (1,2):
        value=1
        for i in residues:
            value=value*pow(1-pow(4,t*i,11),i*i,11)%11
        entries.append(value)
    logs=[next(k for k in range(10) if pow(2,k,11)==v)%5 for v in entries]
    assert entries==[6,10] and logs==[4,0]
    print("At level 11 the two residue units and reduced logs are", entries, logs)

if __name__=="__main__":
    print("Period and boundary counts:", class_tests())
    print("Invariant-factor checks:", saturation_tests())
    print("Exact exceptional-weight sums:", tower_tests())
    probe_tests()
    # Run additional author-supplied finite examples, if included in this release.
    for path in sorted(Path(__file__).parent.glob("arithmetic-cost-*-check.py")):
        subprocess.run([sys.executable,"-B",str(path)],check=True)
