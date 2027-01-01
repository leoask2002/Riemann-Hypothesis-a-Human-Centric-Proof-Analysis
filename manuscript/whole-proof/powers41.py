"""Exact finite checks for powers41.md. Valuations use v(p)=1."""
from fractions import Fraction as F
from math import comb


def valuation(x,p):
    assert x
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v


def digits(n,p):
    s=0
    while n:
        n,j=divmod(n,p)
        s+=j
    return s


def check_powers():
    count=atoms=adverse=0
    for p in [2,3,5,7,11,13,17,19]:
        # The quotient relation has every nonleading coefficient in lambda O.
        assert all(p*valuation(comb(p,k),p)+k-p==k for k in range(1,p))
        assert all(comb(p,k)%p==0 for k in range(1,p))
        # For y=D/lambda let z[k] = lambda^k y^n(x^k), initialized at n=0.
        # Coproduct: coefficient of the right x in Delta(x^k) is
        # k*x^(k-1)*(1+lambda*x). No reductions occur since k < p.
        z=[1]+[0]*(p-1)
        fac=0
        for n in range(1,2*p*p+1):
            count+=1
            fac+=valuation(n,p)
            s=digits(n,p)
            assert fac*(p-1)==n-s
            z=[0]+[k*(z[k]+z[k-1]) for k in range(1,p)]
            b=1+(n-1)%(p-1)
            costs=[]
            for k,u in enumerate(z):
                atoms+=1
                via_group=sum((-1)**(k-j)*comb(k,j)*j**n for j in range(k+1))
                assert via_group==u
                if u:
                    loss=F(k,p)-valuation(u,p)
                    assert loss<=F(s,p-1)
                    costs.append(loss)
            assert max(costs)==F(b,p)
            assert z[b]%p!=0
            if s==1:
                assert max(costs)==F(1,p)
        # Drop the group-like divisibility hypothesis, q=p^2 and c=p.
        q=p*p
        for i in range(q):
            for j in range(q):
                assert ((i+j)%q-i-j)%q==0
                adverse+=1
        assert F(1)>=F(1,p-1) and p%q!=0
    print(count,'powers,',atoms,'basis evaluations,',adverse,'group defects')


def lattice():
    # Work modulo p^a for N=p^a Z_(p), q=p^b, 1<=a<=b.
    checks=0
    for p in (2,3,5,7):
        for b in range(1,5):
            for a in range(1,b+1):
                for x in range(p**b):
                    # phi(x)=coordinate of q*x relative to generator p^a.
                    assert ((x*p**(b-a))%p**b==0)==(x%p**a==0)
                    checks+=1
        # N=p^2 O, q=p, x=p. No functional detects nonmembership.
        assert p%(p*p)!=0 and all(c*p%p==0 for c in range(p))
    print(checks,'coordinate tests and four failures without containment')


def doubling():
    # Build recurrences with large signed starting values and both error signs.
    tested=0
    for d in range(1,7):
        for N in (1,3,10):
            for sign in (-1,1):
                delta=F(1,7)
                f={j:F((-1)**j*123457*j) for j in range(N,2*N)}
                g=lambda j: abs(f[j])/j**d
                start=max(map(g,f))
                err=delta*(1+F(1,2**d))
                for n in range(N,1024):
                    f[2*n]=2**(d-1)*f[n]+sign*delta*n**d
                    f[2*n+1]=f[2*n]+(-1)**n*delta*(2*n)**d
                    for j in (2*n,2*n+1):
                        assert g(j)<=g(n)/2+err
                        k=(j//N).bit_length()-1
                        assert N<=j//2**k<2*N
                        assert g(j)<=start/2**k+2*err*(1-F(1,2**k))
                        tested+=1
        def bad(n):
            a=valuation(n,2)
            return 2**(a*(d-1))*(n>>a)**d
        for n in range(1,1025):
            assert bad(2*n)==2**(d-1)*bad(n)
            assert bad(n)<=n**d and (bad(n)==n**d)==(n%2==1)
    print(tested,'signed recursion checks and',6*1024,'doubling-only examples')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    check_powers()
    lattice()
    doubling()
