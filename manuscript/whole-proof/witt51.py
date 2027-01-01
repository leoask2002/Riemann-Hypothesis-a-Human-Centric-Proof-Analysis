"""Independent expansions over an unramified quadratic ring at finite precision."""
from itertools import product
from math import comb,inf
from random import Random
from functools import lru_cache


def run(p,r,n=8):
    # b^2=r, Frobenius b -> -b. Each pair is a+b*y modulo p^n.
    assert pow(r,(p-1)//2,p)==p-1
    P=p**n
    one=(1,0)
    zero=(0,0)
    def plus(x,y):
        return ((x[0]+y[0])%P,(x[1]+y[1])%P)
    def neg(x):
        return ((-x[0])%P,(-x[1])%P)
    def sub(x,y):
        return plus(x,neg(y))
    def mul(x,y):
        return ((x[0]*y[0]+r*x[1]*y[1])%P,(x[0]*y[1]+x[1]*y[0])%P)
    def power(x,t):
        z=one
        while t:
            if t%2:
                z=mul(z,x)
            x=mul(x,x)
            t//=2
        return z
    def frob(x,s=1):
        return (x[0],(-x[1])%P) if s%2 else x
    def inv(x):
        a=mul(x,frob(x))
        assert a[1]==0
        return mul(frob(x),(pow(a[0],-1,P),0))
    def v(x):
        if x==zero:
            return inf
        a,b=x
        e=0
        while not (a%p or b%p):
            a//=p
            b//=p
            e+=1
        return e
    @lru_cache(None)
    def rep(z):
        x=z
        for _ in range(n):
            x=power(x,p*p)
        assert power(x,p)==frob(x)
        return x
    def prec(x):
        return v(sub(x,rep((x[0]%p,x[1]%p))))
    def defect(h):
        u,b,_,_=h
        return min(2*prec(u),2*prec(mul(b,inv(u)))-1)
    def literal(h,d,s):
        # Directly form B and its inverse and collect every coefficient of S/w-H.
        q=p**d
        a,b,c,f=map(lambda x:frob(x,s),h)
        detinv=inv(frob(sub(mul(a,f),mul(b,c)),d))
        rows=[(mul(frob(f,d),detinv),mul(frob(neg(b),d),detinv)),
              (mul(frob(neg(c),d),detinv),mul(frob(a,d),detinv))]
        best=inf
        for k in range(q+1):
            scale=(comb(q,k)%P,0)
            l=mul(scale,mul(power(a,q-k),power(c,k)))
            m=mul(scale,mul(power(b,q-k),power(f,k)))
            for j in range(2):
                z=plus(mul(l,rows[0][j]),mul(m,rows[1][j]))
                if j==k==0:
                    z=sub(z,one)
                best=min(best,2*v(z)+k-j)
            if k==0:
                initial=best
        return initial,best
    def clipped(x):
        # The smallest weight in the expansion is -1.
        return min(x,2*n-1)
    count=0
    outcomes=set()
    def check(h,ds):
        nonlocal count
        a,b,c,f=h
        if v(sub(mul(a,f),mul(b,c)))!=0:
            return
        x=h if v(a)==0 else (b,a,f,c)
        A=defect(x)
        if v(a)==v(b)==0:
            assert A==defect((b,a,f,c))
        prev=0
        for d in ds:
            D=2*d if v(x[1])==0 else 2*d+1+2*v(x[2])
            predicted=min(A,p**d-1,D)
            assert predicted>=prev
            prev=predicted
            for s in (0,1):
                t,alpha=literal(h,d,s)
                assert clipped(A)==clipped(t) and clipped(alpha)==clipped(predicted)
                outcomes.add((d,clipped(alpha)))
                count+=1
    rnd=Random(5100+p)
    # Vary the lifted digit of a unit pivot, projective slope and column.
    u=rep((1,1))
    for a,b,c,swap in product((0,p,p**2,p**3,p**5),(0,p,p**2,p**3,p**5),(0,1,p,p**2),range(2)):
        x=plus(u,(0,a))
        y=mul(x,(b,0))
        z=(c,0)
        h=(x,y,z,one)
        check((y,x,one,z) if swap else h,(1,3))
    for _ in range(240):
        h=tuple((rnd.randrange(P),rnd.randrange(P)) for j in range(4))
        check(h,(1,3))
    # Exhaust all lifts of two identity-row entries modulo p^3 for a fixed
    # lower row. Test the joint counts directly, via unnormalized errors.
    hits=[0]*5
    for i,j in product(range(p*p),repeat=2):
        a,b=1+p*i,p*j
        # For this triangular matrix B^(-1) the unscaled errors are
        # (a^p/a-1, b^p-a^p*b/a).
        z=pow(a,p-1,P)
        t=min(2*v(((z-1)%P,0)),2*v(((pow(b,p,P)-z*b)%P,0))-1)
        for h in range(1,6):
            hits[h-1]+=int(t>=h)
    assert hits==[p**(5-h) for h in range(1,6)]
    print('p',p,'direct expansions',count,'triangular frames',p**4,'survivors',hits,
          'orders',sorted(outcomes))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run(5,2)
    run(7,3)
