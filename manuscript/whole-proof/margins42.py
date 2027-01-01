"""Exact two-budget tests for G31. Input is counts by increasing distinct label."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def groups(x,y):
    assert len(x)==len(y) and sum(x)>0 and sum(y)>0 and min(x+y)>=0
    return [(F(a,sum(x)),F(b,sum(y))) for a,b in zip(x,y) if a+b]


def pool(rows):
    hull=[]
    for a,b in rows:
        while hull and hull[-1][1]*a<=b*hull[-1][0]:
            c,d=hull.pop()
            a,b=a+c,b+d
        hull.append((a,b))
    return hull


def weighted(rows,t):
    assert 0<t<1
    h=sum(a*b/(t*b+(1-t)*a) for a,b in pool(rows))
    return 1/h if h else None


def by_faces(rows,t):
    # Allow equality at any subset of the cuts. On the face containing
    # a minimizer in its relative interior, masses are proportional to
    # the reference counts on each side in each block.
    best=None
    for mask in range(1<<(len(rows)-1)):
        cuts=[0]+[j for j in range(1,len(rows)) if mask>>(j-1)&1]+[len(rows)]
        h=0
        for i,j in zip(cuts,cuts[1:]):
            a,b=map(sum,zip(*rows[i:j]))
            if not a*b:
                continue
            p=r=0
            for u,v in rows[i:j]:
                p+=u
                r+=v
                if p*b<r*a:
                    break
            else:
                h+=a*b/(t*b+(1-t)*a)
                continue
            break
        else:
            if h and (best is None or 1/h<best):
                best=1/h
    return best


def simultaneous(rows,alpha,eta):
    """All real mixing weights by exact isolation of polynomial roots."""
    from sympy import Poly, symbols, Rational
    t=symbols('t')
    vals=[(Rational(a),Rational(b)) for a,b in pool(rows) if a*b]
    if not vals:
        return False
    h=[t*b+(1-t)*a for a,b in vals]
    from math import prod
    p=Poly((1+t*alpha+(1-t)*eta)*sum(a*b*prod(h[:i]+h[i+1:])
                    for i,(a,b) in enumerate(vals))-prod(h),t)
    if p.is_zero:
        return True
    # For a nonzero polynomial nonnegative on both endpoints, it suffices
    # to check one interior sign and exclude odd interior roots.
    if p.eval(0)<0 or p.eval(1)<0:
        return False
    if any(m%2 and r!=0 and l!=1 for (l,r),m in p.intervals(inf=0,sup=1)):
        # An interior isolating interval touching an endpoint needs care
        # only when the root itself is at that endpoint.
        return False
    return any(p.eval(Rational(1,i))>0 for i in range(2,p.degree()+3))


def sequence(n):
    for i in range(n+1):
        for j in range(n-i+1):
            yield (i,j,n-i-j)


def test():
    checks=0
    for n in range(1,6):
        for m in range(1,6):
            for x,y in product(sequence(n),sequence(m)):
                rows=groups(x,y)
                for t in (F(1,5),F(1,2),F(4,5)):
                    assert weighted(rows,t)==by_faces(rows,t),(x,y,t)
                    checks+=1
    print(checks,"weighted comparisons with exhaustive cut choices")
    x=(2,2,4)
    a=F(2,25)
    y=(2,1,1)
    rows=groups(x,y)
    assert weighted(rows,F(1,2))==F(12,11)
    assert not simultaneous(rows,a,a)
    assert simultaneous(rows,F(1,11),F(1,11))
    # For a two-bin problem the admissible marginal intervals intersect
    # exactly when b-a <= sqrt(alpha a(1-a))+sqrt(eta b(1-b)).
    c=0
    for i,j in product(range(6),repeat=2):
        for l,r in product((F(0),F(2,25),F(1,11),F(1,3)),repeat=2):
            s,t=F(i,5),F(j,5)
            p,q=l*s*(1-s),r*t*(1-t)
            d=(t-s)**2-p-q
            ok=t<=s or d<=0 or d*d<=4*p*q
            assert simultaneous(groups((i,5-i),(j,5-j)),l,r)==ok
            c+=1
    print(c,"independent two-bin tests including zero masses")
    joint=[]
    separate=[]
    for y in sequence(4):
        cost=y[1]+2*y[2]
        if simultaneous(groups(x,y),a,a):
            joint.append((cost,y))
        if all(simultaneous(groups((sum(x[:k]),sum(x[k:])),(sum(y[:k]),sum(y[k:]))),a,a)
               for k in (1,2)):
            separate.append((cost,y))
    assert len(joint)<=len(separate)<=comb(6,2)
    assert min(joint)[0]==4 and min(separate)[0]==3
    print("minimum sums in units of Z",min(joint),min(separate))
    # Frame energy and squared column errors from actual coordinate maps.
    for axes,mass,T,e,eta in [([0,1,2,2,3,3,3,3],[F(2,11)]*2+[F(3,22)]*2+[F(1,11)]*4,
                              F(22,3),F(1,12),F(1,11)),
                             ([0,1,2,3,2,3,2,3],[F(9,50)]*2+[F(8,75)]*6,
                              F(200,27),F(2,27),a)]:
        weights=[T*u for u in mass]
        assert sum(weights)==T
        diag=sum((w-1)**2 for w in weights)/8
        tr2=sum(w*v for w,i in zip(weights,axes) for v,j in zip(weights,axes) if i==j)
        err=4*tr2/T**2-1
        assert diag<=e and err<=eta
        print("axis examples",diag,err)


if __name__=='__main__':
    if not __debug__:
        raise ValueError("Enable assertions")
    test()
