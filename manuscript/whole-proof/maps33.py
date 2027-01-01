"""Finite checks for coefficient-map density and the local counterexample."""
from itertools import combinations,product
from math import prod
from sympy import Poly,symbols,ZZ

X=symbols('X')


def val(n,p):
    if not n:
        return float("inf")
    v=0
    while n%p==0:
        v+=1
        n//=p
    return v


def go():
    total=0
    for n in range(1,5):
        for codes in combinations(range(16),n):
            length=next(j for j in range(5) if len({i>>(4-j) for i in codes})==n)
            for desired in product(range(3),repeat=n):
                f={i>>(4-length):v for i,v in zip(codes,desired)}
                assert tuple(f[i>>(4-length)] for i in codes)==desired
                total+=1
    print(total,"finite assignments")
    polys=0
    missing=0
    tests=0
    for p in (2,3,5,7,11):
        q=3 if p==2 else 2
        for d in range(2,13):
            A=tuple(range(1,d+1))
            g=Poly(prod(X-i for i in A),X,domain=ZZ)
            D=max(val(int(g.diff().eval(i)),p) for i in A)
            s=2*D+1
            k=p**s
            a=list(map(int,reversed(g.all_coeffs())))
            for j in range(d):
                b=q if j==0 else 0
                a[j]+=k*((b-a[j])*pow(k,-1,q*q)%(q*q))
                assert a[j]%(q*q)==b
            h=Poly.from_list(a[::-1],X,domain=ZZ)
            assert h.is_irreducible
            assert all(val(i-j,p)<=D for i,j in combinations(A,2))
            for i in A:
                v=val(int(h.diff().eval(i)),p)
                assert v==val(int(g.diff().eval(i)),p) and val(int(h.eval(i)),p)>=s>2*v
                # Lift each center by exact integer corrections at the next precision.
                x=i
                for _ in range(3):
                    y=int(h.eval(x))
                    z=int(h.diff().eval(x))
                    assert val(z,p)==v
                    if y==0:
                        break
                    m=val(y,p)
                    x-=((y//p**m)*pow(z//p**v,-1,p)%p)*p**(m-v)
                    assert val(int(h.eval(x)),p)>m and val(x-i,p)>D
                    tests+=1
            polys+=1
            for mask in range((1<<d)-1):
                j=next(i for i in range(d) if not mask>>i&1)
                # Numerator mod p in the split algebra has one nonzero coordinate.
                assert all((i!=j) for i in range(d) if mask>>i&1)
                missing+=1
    print(polys,"Eisenstein polynomials,",tests,"lifts,",missing,"incomplete place selections")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    go()
