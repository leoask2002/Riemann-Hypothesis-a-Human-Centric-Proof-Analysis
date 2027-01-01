"""Finite tests for the exterior character reduction. Standard library only."""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod


def valuation(x, p):
    if x == 0:
        return float("inf")
    if isinstance(x, Fraction):
        return valuation(x.numerator, p) - valuation(x.denominator, p)
    count = 0
    while x % p == 0:
        count += 1
        x //= p
    return count


def primes(limit):
    return [q for q in range(2, limit+1) if all(q%i for i in range(2,isqrt(q)+1))]


def legendre(d,q):
    if q == 2:
        return (0 if d%2 == 0 else 1 if d%8 in (1,7) else -1)
    v = pow(d, (q-1)//2,q)
    return v if v <= 1 else -1


def quadratic():
    p = 13
    assert 341 == 11*31 and {11,31} <= set(primes(31))
    assert isqrt(341)//2 == 9
    assert [legendre(341,q) for q in primes(9)] == [-1,-1,1,-1]
    assert 19**2-341 == 4*5
    first = [(x,y) for y in range(1,16) for sign in (-1,1)
             if (x:=isqrt(341*y*y+sign*4))**2 == 341*y*y+sign*4]
    assert first == [(277,15)]
    assert 17**2-341 == -4*p
    roots = [j for j in range(p**3) if (j*j-341)%p**3==0]
    assert roots == [615,1582]
    values = [[(x+y*r)*pow(2,-1,p**3)%p**3 for r in roots]
              for x,y in [(277,15),(17,1)]]
    assert values == [[357,2117],[316,1898]]
    assert [[pow(v,12,p**3) for v in row] for row in values] == [[2029,170],[1860,0]]
    assert valuation(2029-1,p)==valuation(170-1,p)==valuation(1860-1,p)==2
    assert valuation(1898,p)==1
    print("341 unit and prime generator", values)


def cubic():
    p = 17
    roots = [x for x in range(p*p) if (x**3-3*x+1)%(p*p)==0]
    assert roots == [75,82,132]
    assert [pow(x,p-1,p*p) for x in roots]==[1,103,188]
    assert p%9 == 8 and legendre(17,3)==-1
    assert 9*factorial(3) == 2*3**3 and pow(2,3,9)==8
    # Degree-six Euler factors at every rational prime within the Minkowski bound.
    B=isqrt((81*factorial(6))**2*17**3)//6**6
    assert B == 87
    counts=[0,1]+[0]*(B-1)
    for q in primes(B):
        f=1 if q%9 in (1,8) or q==3 else 3
        if legendre(17,q)==-1:
            f*=2
        e=(3 if q==3 else 1)*(2 if q==17 else 1)
        assert 6%(e*f)==0
        for _ in range(6//(e*f)):
            for j in range(1,B//q**f+1):
                counts[j*q**f]+=counts[j]
    support={i:v for i,v in enumerate(counts) if v}
    assert support == {1:1,8:2,9:1,17:3,19:6,53:6,64:3,72:2,81:1}
    assert sum(counts)==25 < p**2
    print("conductor 9, prime 17, ideal counts",support)


def interpolation():
    checks = caps = 0
    for p in (3,5,7):
        u=1+p
        H=2*p+2
        x={h:pow(u,h)-1 for h in range(1,H+1)}  # gamma changed to its inverse
        for i,j in combinations(x,2):
            assert valuation(x[i]-x[j],p)==1+valuation(i-j,p)
        for C in range(1,4):
            for a,b in product(range(-2,3),repeat=2):
                # Two independent 1-by-1 presentation minors.
                f=lambda y:p**C+a*y+b*y*y+y**(C+1)
                V={h:min(valuation(f(y),p),valuation(y**(C+1),p)) for h,y in x.items()}
                for h in x:
                    v=1+valuation(h,p)
                    assert min(v,V[h])==min(v,C)
                    if v>C:
                        assert V[h]==C
                    caps+=1
                for S in combinations(x,C+1):
                    interp=sum(Fraction(f(x[i]))*prod(Fraction(-x[j],x[i]-x[j])
                                                       for j in S if j!=i) for i in S)
                    assert valuation(f(0)-interp,p)>=sum(1+valuation(i,p) for i in S)
                    assert any(V[i] <= C+sum(valuation(i-j,p)-valuation(j,p)
                                              for j in S if j!=i) for i in S)
                    checks+=1
        # Constant precision alone cannot determine all remaining lengths.
        for depth in (3,7,12):
            assert valuation((-p+p**depth),p)==1
            assert valuation(x[1]-p+p**depth,p)==depth
    print("interpolation samples",checks,"truncations",caps)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    quadratic()
    cubic()
    interpolation()
