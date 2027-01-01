"""Exact phase checks for the induction product and its exceptional axis."""
from fractions import Fraction as F
from math import gcd,prod
from functools import cache
import csv,sys
from pathlib import Path

def divisors(n):
    return [k for k in range(1,n+1) if n%k==0]

def primes(n):
    return [p for p in divisors(n) if len(divisors(p))==2]

@cache
def characters(n):
    # Values on units as phases in Q/Z. Enumerate extensions one cyclic
    # quotient at a time, without invoking a primitive root for 2-powers.
    U=set(k for k in range(n) if gcd(k,n)==1)
    result=[{1%n:F(0)}]
    while len(result[0])<len(U):
        a=min(U-result[0].keys())
        d=1
        while pow(a,d,n) not in result[0]:d+=1
        result=[{b*pow(a,i,n)%n:(y+i*phase)%1 for b,y in orig.items() for i in range(d)}
               for orig in result for j in range(d) for phase in [(orig[pow(a,d,n)]+j)/d]]
    assert len(result)==len(U)==len({tuple(t[x] for x in sorted(U)) for t in result})
    return result

def run(out):
    if not __debug__:raise ValueError('Enable assertions')
    rows=[]
    for q in range(1,97):
        seen=set()
        multiple=0
        maximal=0
        solutions=0
        for chi in characters(q):
            for f in divisors(q):
                induced={x%f:y for x,y in chi.items()}
                if all(induced[x%f]==y for x,y in chi.items()):break
            assert induced in characters(f)
            assert (not any(chi.values()))==(not any(induced.values()))==(f==1)
            seen.add(f)
            removed={p:induced[p%f] for p in primes(q) if f%p}
            at_zero=sum(y==0 for y in removed.values())
            multiple+=int(at_zero>=2)
            maximal=max(maximal,at_zero)
            for p,phase in removed.items():
                assert p>=2 and phase.denominator<=len(induced)
                assert F(1,p)<1 and F(p)>1
                for k in range(-2,3):
                    ratio=phase+k
                    assert (phase-ratio)%1==0
                    if ratio==0:continue
                    # If 2π ratio/log(p) were a zero at r as well, log(r)/log(p)
                    # would be rational. Cross-multiplication fails by unique factorization.
                    for r,other in removed.items():
                        if p==r:continue
                        for j in range(-2,3):
                            w=(other+j)/ratio
                            if w>0:assert pow(p,w.numerator)!=pow(r,w.denominator)
                    solutions+=1
            if f==1:
                assert prod(F(p-1,p) for p in removed)==F(len(chi),q)
                assert at_zero==len(primes(q))
        rows.append([q,len(characters(q)),len(seen),multiple,maximal,solutions])
    assert next(t for t in rows if t[0]==30)[4]==3
    assert [c[2] for c in characters(3) if c[2]]==[F(1,2)]
    assert 1+F(1,2)==F(3,2) and 1-F(1,2**2)==F(3,4)
    with (out/'source-levels.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('level characters conductors multiple_at_zero maximum_at_zero nonzero_samples'.split())
        w.writerows(rows)
    print('Totals',sum(t[1] for t in rows),sum(t[3] for t in rows),sum(t[5] for t in rows))
if __name__=='__main__':run(Path(sys.argv[1]))
