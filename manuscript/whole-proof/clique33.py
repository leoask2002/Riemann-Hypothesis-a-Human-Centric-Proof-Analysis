"""Exact arithmetic and reduced tests for the fixed clique argument."""
from fractions import Fraction as F
from math import ceil, comb, isqrt
from random import Random


def arithmetic():
    rng=Random(339)
    for _ in range(2500):
        K=rng.randint(1,10)
        y=rng.randint(200*(1+K)**2,400*(1+K)**2)
        x=y**2
        n=rng.randint(2*x,4*x)
        nt=rng.randint(n//2,n)
        nt2=rng.randint(n//y+1,n)
        b=rng.randint(1,6)
        m=rng.randint(1,isqrt(x))
        # Permit arbitrary a large enough for k in the same window.
        k=rng.randint(x*m,n**2)
        b=ceil(F(k,x))*b
        a=x*b
        bp=F(a,k)
        la=rng.randint(0,2*y)
        L=rng.randint(0,2*y)
        Xpp=rng.randint(0,a)
        de,le=rng.randrange(4),rng.randrange(4)
        D,C=max(1,de,le),de+le+3
        B0=2*n*m*b*y
        Nc=F(nt2*k*b*y*y,n*n)
        T=nt*a*(1+F(m*m,k))+m*(B0+Nc)
        J=T
        A=rng.randint(0,2*nt*a)
        # Select consistent count bounds.
        Uc=K*m*L
        Lam=rng.randint(-10,Uc)
        t=rng.randint(Lam,Uc)
        delta=K*la*(1+F(m*m,k))
        lg=rng.randint(-8,8)
        Sdiv=rng.randint(-100,100)
        main=Sdiv-A*(Lam+delta)+m*A*lg
        Ediv=K*(nt*a*la+m*(B0+Nc)*y**de)
        meanallow=K*nt*a*la*(1+F(m,k))
        K0=A*delta+Ediv+m*K*B0+meanallow
        LoP=K*nt*m*b*y**le
        V=K*LoP+K*nt*m*(F(a,k)+bp)*Uc+K*Xpp+1
        U=meanallow+K*nt*a*la+K*m*B0+V
        c,ga,fo=(rng.randint(-200,200) for j in range(3))
        s0=ga+c-main-K0-V
        # Tight lower and upper quotients with independent slacks elsewhere.
        muM=-meanallow+rng.randint(0,25)
        maxM=max(muM,K*nt*a*la)
        if muM>K*nt*a*la:
            muM=maxM=K*nt*a*la
        loss=K*(LoP-rng.randint(0,10))+K*nt*m*(F(a,k)+bp)*t+K*Xpp+1
        e=m*(A*lg+K*B0)-rng.randint(0,10)
        h=Sdiv-A*t+Ediv+fo-c-rng.randint(0,10)
        muN=muM+ga+fo-e-loss
        maxN=maxM+ga+fo-e+K*m*B0
        assert muN-h>=s0 and 0<=maxN-muN<=U
        # Actual costs are compared term by term to the claimed envelopes.
        unit=y**D*T
        assert K0<=12*K*unit and LoP<=K*unit
        assert V<=(5*K*K+K+1)*unit
        assert U<=(5*K*K+8*K+1)*unit
        assert 8*(K0+LoP+V+4*U)<=8*(25*K*K+46*K+5)*unit<=y**(C-1)*T
        N=nt*m*b
        d=F(nt2,n)
        Z=y*y**(C+4)
        R=N*d*Z/2
        assert (J/N)**8<=10**8*y**(8+13)  # sqrt(x)=y
        assert 8*y*(K0+LoP+V+4*U)<=y**C*J
        o=rng.randint(1,1000)
        assert K0+LoP+V+4*U+N*d*2*(o+1)*y*y+F(2*N,x)<=R/y
    print('2500 arithmetic and final budget tests')


def projection():
    count=0
    for den in [50,100,500]:
        s=F(1,den)
        E=s**5
        for B in [s,2*s,5*s,F(1,3),F(9,10),1-s]:
            for G in [1,2,7,F(21,4),10**9]:
                l=ceil(G/B)
                M=ceil(3*G/s)
                ell=ceil(M*s/(3*B))
                assert l<=ell<=M and F(G,ell)<=B and F(comb(ell,2),comb(M,2))<=(s/(3*B)+F(1,M))**2
                assert l<=M and F(comb(l,2),comb(M,2))<=(s*(1+B)/(3*B))**2
                # Worst-case upper bound from the centered trace.
                eta=(1+E)*((1+E)*(1-F(1,l))+(1+E)**2*G/((1-E)*l))/(1-E)**2-1
                for a in range(33):
                    v=F(a,32)
                    beta=(v+E+E*E)/(1-E)
                    assert (eta+2*beta)/(1+eta)<=B+2*v
                    for j in range(17):
                        q=F(j,16)
                        if q<=beta or (q-beta)**2<=eta*q*(1-q):
                            assert q<=B+2*v
                    count+=1
    assert 8-F(1,100)+1-F(1,8)-F(2,100)==F(1769,200)
    assert 8-F(1,100)-F(1,8)-F(1,16)-F(1,100)-1+4==F(4317,400)
    assert 8-2*F(1,16)+1==F(71,8)
    assert 8-F(1,8)-F(1,16)+4==F(189,16)
    print(count,'projection tests including unequal scales and the endpoint')


def obstruction():
    # Singer supports modulo p^2+p+1. Every nonzero difference occurs once.
    for p,S in [(2,[0,1,3]),(3,[0,1,3,9]),(5,[0,1,3,8,12,18])]:
        G=p+2
        d=p+1
        N=d*d-d+1
        assert sorted((a-b)%N for a in S for b in S if a!=b)==list(range(1,N))
        assert G*(d-1)<d*d
        B=F(G-1,G*G)
        # Measure heights in units of log d and take Z'=2G^2 log d.
        Z=2*G**2
        assert F(Z,G)-1>B*(Z-1)
        s=B/G
        M=ceil(3*G/s)
        assert M>N and ceil(G/B)>N
    print('3 exact Singer obstructions')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    arithmetic()
    projection()
    obstruction()
