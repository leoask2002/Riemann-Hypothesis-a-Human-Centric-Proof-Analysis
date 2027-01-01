"""Regression tests for the independent derivation in thin45.md. Standard library only."""
from cmath import exp, pi
from functools import lru_cache
from itertools import product
from math import log, log1p, isclose
from statistics import mean

GAMMA=0.5772156649015329
zero=(0,0,0)
sign=(1,0,0)


def same(a,b):
    assert isclose(a,b,abs_tol=2e-8,rel_tol=1e-11),(a,b)


def support(n):
    return {p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,p))}


def powers(top):
    for p in range(2,top+1):
        if support(p)!={p}:
            continue
        n,k=p,1
        while n<=top:
            yield n,p,k
            k,n=k+1,n*p


def run(h,step,T,A,b,bprime,eta,N,m,example=False):
    """H=Z/h. A maps t to a(t). T=T2. HostFactsS with S={2,5}, d=3."""
    assert h%step==0 and m>0 and A and min(A.values())>0 and b>0 and eta>=0
    U=range(0,h,step)
    assert set(T)<=set(U)
    G=list(product(range(2),range(2),range(h)))
    phi=[r for r in G if r[0]==0]
    f=len(phi)
    L=max(A.values())/N
    I={False:(L,2*bprime),True:(max(b,L),b+eta+1)}
    ns=list(powers(max(N,int(max(A.values())/b)+1)))
    J={u:{(0,1,(k+u)%h) for k in T} for u in U}
    prob={r:len(T)/len(U) if r[1]==1 and r[2] in U else 0 for r in phi}
    for r in phi:
        same(prob[r],mean(int(r in J[u]) for u in U))

    @lru_cache(None)
    def chi(c,g):
        i,j,k=c
        a,d,t=g
        return (-1)**(i*a+j*d)*exp(2j*pi*k*t/h)

    def partner(r,t):
        return (1,1-r[1],(r[2]-t)%h)

    def coset(p,k):
        if example:
            fr=zero
        else:
            fr=(int(p not in (2,5)),int(p%3==1),p%h)
        inertia=[zero]
        if p==3:
            inertia.append(sign)
        elif p==2 and not example:
            inertia.append((0,1,0))
        return [tuple((v*k+w)%q for v,w,q in zip(fr,i,(2,2,h))) for i in inertia]

    mu={n:coset(p,k) for n,p,k in ns}
    val={(n,c):sum(chi(c,g) for g in mu[n])/len(mu[n]) for n,p,k in ns for c in G}

    def original(r,t,w,ell):
        # Evaluate the definition first at y, before multiplying by w.
        y=A[t]/w
        def term(c):
            main=y*ell[c] if c!=zero else y*(1+GAMMA-log(y))
            return main+sum(log(p)*val[n,c]*(y/n-1) for n,p,k in ns if n<=y)
        return w/f*sum((chi(c,partner(r,t)).conjugate()*term(c)).real for c in G)

    @lru_cache(None)
    def ramp(r,t,w):
        z=w/A[t]
        g=partner(r,t)
        return A[t]/f*(1+GAMMA+log(z)+2*f*sum(
            log(p)*max(0,1/n-z)/len(mu[n]) for n,p,k in ns if g in mu[n]))

    def base(r,w):
        return sum(ramp(r,t,w) for t in A)

    def offset(r,ell):
        return sum(A[t]/f*(chi(c,partner(r,t)).conjugate()*ell[c]).real
                   for c in G if c!=zero for t in A)

    ell={c:0 if example else complex(c[0]-c[1]+0.2,c[2]/h) for c in G}
    best={}
    visits=inside=joint=0
    for r,thick in product(phi,(False,True)):
        if all((r in J[u])!=thick for u in U):
            continue
        lo,hi=I[thick]
        assert lo<=hi
        active={A[t]/n for n,p,k in ns for t in A
                if n<=N and partner(r,t) in mu[n] and lo<A[t]/n<hi}
        pts=sorted({lo,hi}|active)
        best[r,thick]=w=min(pts,key=lambda v:base(r,v))
        inside+=int(lo<w<hi)
        # Independently test all knots, including those with zero coset mass.
        allpts=sorted({lo,hi}|{a/n for n,p,k in ns for a in A.values() if lo<a/n<hi})
        samples=allpts+[(x+y)/2 for x,y in zip(allpts,allpts[1:])]
        for v in samples:
            assert base(r,v)>=base(r,w)-1e-8
        for v in {b,w,lo,hi,(lo+hi)/2}:
            same(sum(original(r,t,v,ell) for t in A),base(r,v)+offset(r,ell))
            visits+=1
        # Check the relaxation that lets every top choose a separate weight.
        relaxed=sum(min(ramp(r,t,v) for v in allpts) for t in A)
        assert relaxed<=base(r,w)+1e-8
        joint+=int(relaxed<base(r,w)-1e-8)

    def compute(coeff):
        off={r:offset(r,coeff) for r in phi}
        B=m*sum(prob[r]*(base(r,b)+off[r]) for r in phi)
        D=[m*sum(base(r,best[r,r in J[u]])+off[r] for r in phi) for u in U]
        lower=m*sum((prob[r] if c else 1-prob[r])*(base(r,v)+off[r])
                    for (r,c),v in best.items())
        same(lower,mean(D))
        return B-max(D), B-mean(D),D

    star,avg,D=compute(ell)
    same(avg-star,max(D)-mean(D))
    raw=[]
    for u in U:
        loss=m*sum(original(r,t,b,ell) for r in J[u] for t in A)
        gap=m*sum(original(r,t,best[r,r in J[u]],ell) for r in phi for t in A)
        same(gap,D[len(raw)])
        raw.append(loss-gap)
    same(mean(raw),avg)
    if example:
        assert T==[0] and U==range(2) and b==480 and N==4 and A=={0:4*b}
        assert 6*f*5*(eta+1)==b/4 and 2*bprime==b
        same(D[1]-D[0],log(3)-b*log1p(1/b))
        target=2*b/4
        shifted=ell|{sign:(target-star)/(3*b)}
        sharp,plain,_=compute(shifted)
        same(sharp,target)
        assert plain>target+0.049
        print('Separated tests',sharp,plain,'tolerance',target)
    for c in G:
        if c==zero:
            continue
        de=complex(1,-0.7)
        sharp,plain,_=compute(ell|{c:ell[c]+de})
        delta=m*sum(A.values())*de.real if c==sign else 0
        if all(abs(chi(c,(0,0,u))-1)<1e-9 for u in U):
            delta+=m*len(T)/f*sum(A[t]*(de*chi(c,(1,0,t))).real for t in A)
        same(sharp-star,delta)
        same(plain-avg,delta)
    return visits,inside,joint,len(G)-1


def main():
    primes=[p for p in range(2,38) if support(p)=={p}]
    for x,q in product(range(1,61),primes):
        assert support(x*q)==support(x)|{q}
    assert support(0)!=(support(0)|{2}) and support(9)=={3}
    totals=[run(2,1,[0],{0:1920},480,240,0,4,1,True)]
    for h in range(1,7):
        for step in range(1,h+1):
            if h%step:
                continue
            U=list(range(0,h,step))
            # x=5, b=4, X'=1. Some runs have inactive thick intervals.
            for s in sorted({0,1,len(U)}):
                for N in (5,13):
                    totals.append(run(h,step,U[:s],{t:16+(3*t+2)%9 for t in range(h)},4,3,1,N,2))
    visits,inside,joint,offsets=map(sum,zip(*totals))
    assert inside and joint
    print(len(totals),'cases,',visits,'Fourier comparisons,',inside,'interior minima,',
          joint,'strict shared-weight costs,',offsets,'offset tests,',60*len(primes),'support checks')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    main()
