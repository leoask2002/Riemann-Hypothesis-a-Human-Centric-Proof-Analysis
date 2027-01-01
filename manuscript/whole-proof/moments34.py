"""Finite checks. The asymptotic proof separately uses the quantitative PNT modulo four."""
from math import comb,log
from fractions import Fraction
import sympy as sp


def powers(n,j):
    # Telescope (k+1)^(j+1)-k^(j+1), starting at k=1.
    sums=[]
    for r in range(j+1):
        v=(n+1)**(r+1)-1-sum(comb(r+1,i)*a for i,a in enumerate(sums))
        s,b=divmod(v,r+1)
        assert b==0
        sums.append(s)
    return sums[j]


def divided(u,P,j):
    S=E=0
    for h in range(1,u+1):
        for v in sp.divisors(h):
            p=2*v+1
            if p not in P and sp.isprime(p):
                S+=(p*h)**j
                if h%2==0:
                    E+=(p*h)**j
    return S,E


def split(u,P,j):
    def T(n,c):
        return sum((p*v)**j*powers(n//v,j)
                   for p in sp.primerange(3,2*n+2) if p not in P and p%4==c
                   for v in [(p-1)//2])
    return T(u,1)+T(u,3),T(u,1)+2**j*T(u//2,3)


def direct(u,P,j):
    # No parity by residue class or formula for a sum of powers.
    s=e=0
    for p in sp.primerange(3,2*u+2):
        if p in P: continue
        v=(p-1)//2
        for h in range(v,u+1,v):
            z=(p*h)**j
            s+=z
            if h%2==0: e+=z
    return s,e


def run():
    count=0
    for a in range(13):
        for b in range(13):
            c=max(a+1,b+3)+1
            assert 2*(2**a+4*2**b)>2**(c-1)
            for m in range(2,49):
                for t in [-2,0,1,m-1,m]:
                    assert t*(m**a+2*m*m**b)<=m**c
                    count+=1
    print('Scalar comparisons',count)
    total=0
    for P in [{3},{3,7,13}]:
        for u in [1,2,3,4,7,30,31,257,1000,20000]:
            for j in range(5):
                S,E=split(u,P,j)
                assert (S,E)==direct(u,P,j)
                if u<=1000:
                    assert (S,E)==divided(u,P,j)
                for r in [1,3,5]:
                    for n in [16*r,32*r,128*r]:
                        assert (n//2-r)*E+n//2*(S-E)==n*S//2-r*E>=7*n*S//16
                total+=1
    print('Moment pairs',total)
    for j in range(5):
        S,E=direct(200000,{3},j)
        beta=(1+Fraction(1,2**(j+1)))/2
        # Numerical illustrations only. No tolerance test purports to prove a limit.
        print('j',j,'even fraction',round(E/S,6),'limit',beta,
              'two terms' if j else 'leading term',
              round(float(beta)+(2**(-j-2)*log(2)/log(200000) if j else 0),6))


if __name__=='__main__':
    run()
