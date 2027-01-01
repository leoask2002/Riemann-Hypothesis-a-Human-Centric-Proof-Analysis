"""Finite controls for the Selmer counting step and the historical comparisons."""
from itertools import combinations, permutations, product
from math import gcd
from random import Random


def det(a):
    d=len(a)
    return sum((-1)**sum(u>v for u,v in combinations(perm,2))*mul(a[i][j] for i,j in enumerate(perm))
               for perm in permutations(range(d)))


def mul(xs):
    n=1
    for x in xs:
        n*=x
    return n


def length(a,p,h):
    # v of the gcd of minors gives the sum of the least Smith exponents.
    s=last=0
    for d in range(1,1+min(len(a),len(a[0]))):
        g=gcd(*(det([[row[j] for j in cols] for row in rows])
                for rows in combinations(a,d) for cols in combinations(range(len(a[0])),d)))
        if not g:
            break
        n=0
        while g%p==0:
            g//=p
            n+=1
        s+=max(h-(n-last),0)
        last=n
    return s


def span(vectors,m,width):
    vals={(0,)*width}
    for v in vectors:
        vals={tuple((x+i*y)%m for x,y in zip(u,v)) for u in vals for i in range(m)}
    return vals


def test(a,p,h):
    m=p**h
    d=[r[:2] for r in a]
    b=length(a,p,h)-length(d,p,h)
    col=list(zip(*a))
    zero=span(col[:2],m,len(a))
    y=span(col[2:],m,len(a))
    # Enumerate translates, no Smith reduction or rank evaluation here.
    reps=set()
    remaining=y.copy()
    while remaining:
        v=remaining.pop()
        reps.add(v)
        remaining.difference_update(tuple((x+t)%m for x,t in zip(v,u)) for u in zero)
    assert p**b==len(reps)
    # Inclusion-minimal row generators over the finite local ring.
    s=list(a)
    for r in a:
        w=s.copy()
        w.remove(r)
        if r in span(w,m,len(r)):
            s=w
    assert len(s)<=len(a[0])
    assert all(v in span(s,m,len(a[0])) for v in a)
    assert (length(s,p,h)-length([r[:2] for r in s],p,h) if s else 0)==b
    return b


def counts():
    rng=Random(927)
    n=0
    for p,h in [(2,1),(2,2),(3,1),(3,2),(5,1)]:
        for k in range(3):
            for i in range(8):
                rows=[tuple(rng.randrange(p**h) for j in range(k+2)) for s in range(4)]
                rows=[*rows,rows[i%4]]
                test(rows,p,h)
                n+=1
    assert test([(0,0,(3*i)%9) for i in range(9)]+[(0,0,0)],3,2)==1
    # A principal cocycle under diag(-1,1) with generator value (-2,0).
    assert test([(0,0,0),(0,0,0),(7,0,7),(0,0,0)],3,2)==0
    print(n,"finite matrices plus two cohomological controls")


def old_labels():
    assert pow(2,6,27)==10 and pow(2,2,9)==4 and 10%9==1
    assert [next(i for i in range(1,m) if pow(2,i,m)==1) for m in [27,9,3]]==[18,6,2]
    even={pow(2,i,27) for i in range(18) if i*9%18==0}
    assert 53%27==26==pow(2,9,27) and 10 in even and len(even)==9
    for i in range(18):
        assert (6*i)%18==3*((2*i)%6)
    assert {pow(2,i,11) for i in range(10) if i%5==0}=={1,10}
    assert 13%11==2 and gcd(13,44)==1
    assert [x for x in range(24) if x%8 in [5,7] and x%3==1]==[7,13]
    assert 17%8==1 and 17%3==2
    print("historical character-label and CRT controls passed")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    counts()
    old_labels()
