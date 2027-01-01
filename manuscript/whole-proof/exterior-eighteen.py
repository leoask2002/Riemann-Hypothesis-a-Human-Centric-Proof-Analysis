"""Finite controls for the numerical envelope in exterior-eighteen.md."""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd, isqrt, lcm, prod

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))


def residues():
    # Recover via two independent enumerations. Do not rely on a floating bit cutoff.
    B=[Q(1)]
    for i in range(1,181):
        B.append(-sum(comb(i+1,j)*b for j,b in enumerate(B))/(i+1))
    assert B[100].denominator==33330 and B[180].denominator==7225713885390
    for k in range(2,len(B),2):
        f=[d for v in range(1,isqrt(k)+1) if k%v==0
           for d in ((v,k//v) if v*v!=k else (v,)) if prime(d+1)]
        sel=sorted(d+1 for d in f)
        assert sel==[p for p in range(2,k+2) if prime(p) and k%(p-1)==0]
        den=prod(sel)
        assert den==B[k].denominator
        # A modular power sum gives B_k mod p for p>k+1.
        # For smaller good primes use the Kummer relation in bern_modp.
        n,r,p=1,0,5
        while n<=2*abs(B[k].numerator):
            if prime(p) and k%(p-1):
                i=k%(p-1)
                sm=sum(pow(j,i,p*p) for j in range(1,p))
                assert sm%p==0
                residue=sm//p*k*pow(i,-1,p)%p
                assert (residue*den-B[k].numerator)%p==0
                r+=n*((residue-r)*pow(n,-1,p)%p)
                n*=p
            p+=1
        num=den*r%n
        if k%4==0:
            num-=n
        assert Q(num,den)==B[k]
    assert 12%4==12%6==0 and 12%(4*6)!=0
    # Repeating the square divisor would falsely introduce an extra 11.
    assert B[100].denominator%121!=0
    print("90 denominator and signed CRT recoveries")


def quotients():
    checked=0
    # Kernel on the m-factor is the kernel of reduction to units mod f,
    # a test subgroup. Count classes without using the predicted bound.
    for a,m in product(range(2,7),range(1,25)):
        z=2**(a+2)
        L=lcm(z,m)
        for f in range(1,m+1):
            if m%f:
                continue
            classes={(min(x%z,-x%z),x%f) for x in range(L) if gcd(x,L)==1}
            units={x%f for x in range(L) if gcd(x,L)==1}
            r=len(units)
            while r%2==0:
                r//=2
            n=len(classes)*4
            assert n%(z*r)==0 and n//2<=L and 16*(n//2-r)>=7*n
            checked+=1
    print(checked,"finite quotient checks")


def envelopes():
    samples=0
    for t in range(2,161):
        u=t-1
        q=next(p for p in range(2*t+2,2000) if p%8==3 and prime(p))
        d=next(p for p in range(2*t+2,2000) if p%16==7 and prime(p))
        N=16*q*d
        M=N*t
        assert M>64*t**3
        assert 64*u**3<M
        good=[p for p in range(5,2*t) if prime(p)]
        pairs={(p,h) for p in good for h in range(1,t) if 2*h%(p-1)==0}
        assert pairs=={(p,j*((p-1)//2)) for p in good for j in range(1,2*u//(p-1)+1)}
        assert 2*sum(Q((2*v+1)**2,v) for v in range(2,t))<=5*t*t
        for K in range(9):
            total=sum((p*h)**K for p,h in pairs)
            by_divisor=sum(sum(((2*v+1)*v*j)**K for j in range(1,u//v+1))
                           for v in range(2,t) if prime(2*v+1))
            assert total==by_divisor
            if K==0:
                assert total<=t*t
            elif K==1:
                assert 2*total<=5*t**3
            else:
                assert 2*total<=5*t**5*(2*t*t)**(K-2)
            # Allow n/2 to reach L here, even if the quotient does not.
            other=16*N**K*total
            assert (8*other)**3<=125*M**max(3*K+3,4*K+1)
            for A in range(6):
                cap=u*M**A+other
                power=max(3*A+1,3*K+3,4*K+1)
                assert (8*cap)**3<=343*M**power
                assert (power+2)//3<A+3*K+4
                samples+=1
    print(samples,"integer cap checks")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    residues()
    quotients()
    envelopes()
