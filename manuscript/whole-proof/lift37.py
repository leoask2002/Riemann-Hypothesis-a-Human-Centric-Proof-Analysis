"""Independent finite checks for lift37.md. Run python -B lift37.py."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import gcd

@lru_cache(None)
def div(n):
    return tuple(i for i in range(1,n+1) if n % i == 0)

@lru_cache(None)
def units(n):
    return tuple(i for i in range(n) if gcd(i,n)==1)

@lru_cache(None)
def mu(n):
    return 1 if n==1 else -sum(mu(i) for i in div(n) if i<n)

def maps(n,t):
    # Extend a partial homomorphism U_n -> Z/t one generator at a time.
    fs=[{1%n:0}]
    for x in units(n):
        if x in fs[0]:
            continue
        powers=[1%n]
        while (y:=powers[-1]*x%n) not in fs[0]:
            powers.append(y)
        fs=[{a*b%n:(u+i*v)%t for a,u in f.items() for i,b in enumerate(powers)}
            for f in fs for v in range(t) if len(powers)*v%t==f[y]]
    return fs

def subgroups(n):
    seen={frozenset([1%n])}
    todo=list(seen)
    while todo:
        h=todo.pop()
        for x in units(n):
            if x in h:
                continue
            a=set(h)
            y=x
            while y not in h:
                a.update(y*b%n for b in h)
                y=y*x%n
            j=frozenset(a)
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return seen

@lru_cache(None)
def exact(c,m):
    # Conductor c and image order m in splitting coefficients.
    return sum(mu(c//d)*mu(m//e)*sum(pow(a,e,d)==1%d for a in units(d))
               for d in div(c) for e in div(m))

def check_levels():
    levels=empty=allh=characters=tests=0
    for n in range(1,61):
        order=len(units(n))
        hs=subgroups(n)
        allh+=len(hs)
        for t in sorted({1,2,3,4,6,order}):
            fs=maps(n,t)
            levels+=1
            characters+=len(fs)
            if t==order:
                assert len(fs)==order
            fibers=Counter()
            counts=Counter()
            for f in fs:
                assert all((f[x]+f[y])%t==f[x*y%n] for x in units(n) for y in units(n))
                h=frozenset(x for x in f if f[x]==0)
                assert h in hs
                fibers[h]+=1
                c=next(c for c in div(n) if all(a%c!=b%c or f[a]==f[b] for a in f for b in f))
                counts[c,len(set(f.values()))]+=1
            for h in hs:
                m=order//len(h)
                cyclic=any(len({b*pow(x,i,n)%n for i in range(m) for b in h})==order
                           for x in units(n))
                assert fibers[h]==(len(units(m)) if cyclic and t%m==0 else 0)
                empty+=int(t==order and not cyclic)
            for c,m in product(div(n),div(order)):
                tests+=1
                assert exact(c,m)%len(units(m))==0
                assert counts[c,m]==(exact(c,m) if t%m==0 else 0)
            for M in range(1,31):
                assert sum(v for (c,m),v in counts.items() if M%c==0)==len(maps(gcd(n,M),t))
    assert (exact(5,4), exact(15,4),exact(8,4))==(2,2,0)
    print("levels/targets, maps, subgroups, noncyclic quotients, count tests",
          levels,characters,allh,empty,tests)

def check_linear():
    for p,d in product((2,3,5),range(1,5)):
        v=list(product(range(p),repeat=d))
        groups=defaultdict(list)
        for a in v[1:]:
            ker=tuple(x for x in v if sum(i*j for i,j in zip(a,x))%p==0)
            groups[ker].append(a)
        assert len(groups)*(p-1)==p**d-1
        good=uniform=0
        for forms in groups.values():
            a=forms[0]
            assert set(forms)=={tuple(i*j%p for j in a) for i in range(1,p)}
            if all(a):
                good+=1
                uniform+=int(len({min(i,p-i) for i in a})==1)
        if p==5:
            assert (good,uniform)==(4**(d-1),2**(d-1))
    masks=[x for x in range(32) if x & (((x<<1)&31)|(x>>4)) ==0]
    total=sum(all(a&b==0 for a,b in zip(g,g[1:]+g[:1])) for g in product(masks,repeat=5))
    assert len(masks)==11 and total%25==6
    print("5-cycle and 5 by 5 torus",len(masks),total)

def check_counterexamples():
    # Stable image of multiplication by p on a cyclic target.
    for p,n in product((2,3,5,7),range(1,61)):
        S=set(range(n))
        while S!=(nxt:={p*x%n for x in S}):
            S=nxt
        assert S=={x for x in range(n) if gcd(p,n//gcd(n,x))==1}
        assert len({p*x%n for x in S})==len(S)
    def f(a,i,x):
        return a*pow(2,-i,9)*x%9
    for x in (1,3):
        for a,i in product(range(-30,31),range(8)):
            assert f(a,i,x)==f(2*a,i+1,x)
            assert (f(a,i,x)==0)==(a%(9//x)==0)
    assert f(3,0,1)==3 and f(3,0,3)==0
    # Two nonsurjective C2 -> C4 x C2 have equal kernels. Doubling is characteristic.
    group=list(product(range(4),range(2)))
    doubles={(2*x%4,2*y%2) for x,y in group}
    assert (2,0) in doubles and (0,1) not in doubles
    assert all((2*x%4,2*y%2)==(0,0) for x,y in [(2,0),(0,1)])
    # Count epimorphisms freely specified on three generators of a free group.
    for m in range(2,11):
        blocks=defaultdict(set)
        for a in product(range(m),repeat=3):
            if gcd(*a,m)==1:
                kernel=tuple(b for b in product(range(m),repeat=3)
                             if sum(x*y for x,y in zip(a,b))%m==0)
                blocks[kernel].add(a)
        for v in blocks.values():
            a=min(v)
            assert v=={tuple(u*x%m for x in a) for u in units(m)}
            assert len(v)==len(units(m))
        # Fixing the first generator to 1 makes the constructed subfamily injective.
        assert len({k for k,v in blocks.items() if any(a[0]==1 for a in v)})==m*m
    print("cyclic stable images, two failed generalizations and cyclic epimorphisms verified")

if __name__=='__main__':
    check_levels()
    check_linear()
    check_counterexamples()
