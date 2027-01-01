"""Check the nearest-label bounds independently using cyclotomic resultants and the Newton polygon."""
from collections import Counter
from fractions import Fraction
from math import gcd,inf
from sympy import Poly,ZZ,cyclotomic_poly,resultant,symbols

x,z=symbols('x z')


def valuation(v,p):
    if v==0:
        return inf
    n=0
    while v%p==0:
        v//=p
        n+=1
    return n


def weighted(d,p,a):
    b=d
    for j in range(1,a+1):
        n=(p-1)*p**(j-1)
        b+=(n-(p**(j-1) if j==a else 0))*min(d,Fraction(1,n))
    return b


def exact(A,r,t,p,d,a,m,counts):
    if not d:
        return 0
    # Count distinct common roots using reduction before testing a collision.
    Q=Poly(z*z-A*(t-1)*z+A*A,z,modulus=p)
    matches=Q.gcd(Poly(cyclotomic_poly(m,z),z,modulus=p)).degree()
    assert matches in (1,2)
    L=valuation(A**(2*m)-1,p)
    if matches==2:
        counts['two residues']+=1
        return 2*weighted(d,p,a)-d+min(d,L)
    if (t-1)**2%p!=4%p:
        counts['one simple residue']+=1
        return weighted(d,p,a)
    counts['collision']+=1
    if not a:
        return d
    counts['ramified collision']+=1
    c=Fraction(1,(p-1)*p**(a-1))
    total=d+min(d,L+c)+(p-3)*p**(a-1)*min(d,2*c)
    for j in range(1,a):
        n=(p-1)*p**(j-1)
        total+=2*n*min(d,c+Fraction(1,n))
    return total


def test():
    counts=Counter()
    examples={}
    for A in (7,11,49):
        for r in (*range(1,23),25,27):
            # Roots x are the targets 1 + z/A + A/z for primitive labels z.
            P=Poly(resultant(cyclotomic_poly(r,z),z*z-A*(x-1)*z+A*A,z),x,domain=ZZ)
            for t in range(-15,16):
                coeff=list(map(int,reversed(P.shift(t).all_coeffs())))
                for p in (3,5,7,11,13):
                    if A%p==0 or not coeff[0]:
                        continue
                    assert gcd(coeff[-1],p)==1
                    # Integral roots imply exact total. The first lower-hull slope gives the maximum.
                    total=valuation(coeff[0],p)
                    d=max(Fraction(total-valuation(c,p),i) for i,c in enumerate(coeff) if i and c)
                    a=valuation(r,p)
                    m=r//(p**a)
                    b=weighted(d,p,a)
                    assert b<=total<=2*b
                    assert total==exact(A,r,t,p,d,a,m,counts)
                    assert total-d<=a+valuation(A**(2*r)-1,p)
                    if pow(A,2*m,p)!=1:
                        assert total==b
                    counts['tested']+=1
                    if not total:
                        continue
                    counts['positive']+=1
                    if a:
                        counts['prime divides order']+=1
                    if t in (-1,3):
                        counts['double root']+=1
                    if total==2*b:
                        counts['sharp']+=1
                        examples.setdefault(bool(a),(A,r,t,p,d,b,total))
    assert set(examples)=={True,False}
    print(counts)
    print(examples)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    test()
