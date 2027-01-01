"""Finite checks for the restriction count and the signed minors. No dependencies."""
from collections import Counter
from itertools import product
from math import gcd, prod


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def mu(n):
    primes=[r for r in divisors(n) if len(divisors(r))==2]
    return (-1)**len(primes) if prod(primes)==n else 0


def extension(c,h,g):
    z=g
    powers=[1%c]
    while z not in h:
        powers.append(z)
        z=z*g%c
    return z,powers


def generate(c,U):
    # Breadth first, starting with the trivial subgroup.
    ranks={frozenset([1%c]):0}
    queue=list(ranks)
    for h in queue:
        for g in U-h:
            _,powers=extension(c,h,g)
            k=frozenset(u*t%c for u in h for t in powers)
            if k not in ranks:
                ranks[k]=ranks[h]+1
                queue.append(k)
    return ranks


def primitive(c,U):
    # Values as exponents of a root of order |U|. Extend across a cyclic quotient.
    n=len(U)
    chars=[{1%c:0}]
    while len(chars[0])<n:
        h=set(chars[0])
        g=min(U-h)
        z,powers=extension(c,h,g)
        chars=[{u*t%c:(a[u]+k*s)%n for u in h for k,t in enumerate(powers)}
               for a in chars for s in range(n) if len(powers)*s%n==a[z]]
    assert len(chars)==n==len({tuple(a[u] for u in sorted(U)) for a in chars})
    assert all((a[u]+a[v])%n==a[u*v%c] for a in chars for u in U for v in U)
    def descends(a,m):
        return all(a[u]==0 for u in U if (u-1)%m==0)
    return [a for a in chars if not any(descends(a,m) for m in divisors(c) if m<c)]


def tests(c):
    U=frozenset(i for i in range(c) if gcd(i,c)==1)
    chars=primitive(c,U)
    ranks=generate(c,U)
    answers=[len(U)]*len(chars)
    for h,r in ranks.items():
        sigs=[tuple(a[u] for u in h) for a in chars]
        counts=Counter(sigs)
        terms=[]
        for m in divisors(c):
            size=sum(gcd(i,m)==1 for i in range(m))
            image=len({i%m for i in h})
            assert size%image==0
            terms.append((mu(c//m)*(size//image),[u for u in h if (u-1)%m==0]))
        for j,a in enumerate(chars):
            number=sum(b for b,k in terms if not any(a[u] for u in k))
            assert number==counts[sigs[j]]>0
            if number==1:
                answers[j]=min(answers[j],r)
    assert all(n<=ranks[U] for n in answers)
    return len(chars)*len(ranks),answers


def descent():
    tests=0
    for m in range(3,20,2):
        def f(x):
            return (x+m//2)%m-m//2
        def D(x,y):
            return x*f(y)-y*f(x)
        for a,b,c,d in product(range(0,13),repeat=4):
            norm=a*a+b*b+c*c+d*d
            if not norm or norm%m:
                continue
            x,y,z,w=f(b),f(a),f(d),-f(c)
            t=(x*a-y*b-z*c-w*d, x*b+y*a+z*d-w*c,
               x*c-y*d+z*a+w*b, x*d+y*c-z*b+w*a)
            assert (t[0],t[2],t[3])==(D(a,b)-D(c,d),D(c,b)+D(a,d),D(d,b)+D(c,a))
            assert t[1]%m==norm%m and all(q%m==0 for q in t)
            assert sum(q*q for q in t)==norm*(x*x+y*y+z*z+w*w)
            if (m,a,b,c,d)==(5,1,3,3,4):
                assert norm==35 and D(a,b)==-5 and sum(q*q for q in (x,y,z,w))==10
            tests+=1
    return tests


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    checks=0
    minima=Counter()
    for c in [*range(1,61),84,105]:
        n,answers=tests(c)
        checks+=n
        minima.update(answers)
    print(checks,'subgroup/primitive character counts. Exact minimum distribution',dict(minima))
    print(descent(),'four-square cancellation checks')
