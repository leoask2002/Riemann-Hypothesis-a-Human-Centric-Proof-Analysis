"""Finite character checks. Exponents are exact in the dual of a product of cyclic groups."""
from itertools import product
from math import gcd,lcm,prod
from collections import Counter
from functools import lru_cache


def factors(n):
    p=2
    while n>1:
        if n%p==0:
            m=1
            while n%p==0:
                m*=p
                n//=p
            yield p,m
        p+=1


def part(n,p):
    z=1
    while n%p==0:
        n//=p
        z*=p
    return z


def elements(d):
    return product(*(range(t) for t in d))


def phi(n):
    return prod(m-m//p for p,m in factors(n))


def ords(d,x):
    return tuple(t//gcd(t,a) for t,a in zip(d,x,strict=True))


# At 2 write the unit as (-1)^i 5^j. At each odd power use a generator.
# Quotient out the square subgroups at q1 and d. Each gives C2 with -1 nontrivial.
def profile(q,a):
    parts=dict(factors(q))
    b=parts.pop(2,1)
    if b==2:
        return
    L=max(2**a,b//4)
    ps=(2,2,*parts)
    d=(2,L,*(phi(m) for m in parts.values()))
    sign=range(1) if b==1 else ([1] if b==4 else range(2))
    cyclic=([0] if b<=4 else range(L//(b//4),L,2*L//(b//4)))
    prim=([k for k in range(1,phi(m)) if m==p or k%p] for p,m in parts.items())
    for x in product(sign,cyclic,*prim):
        yield d,ps,x


@lru_cache(maxsize=16)
def table(d):
    L=lcm(*d)
    return tuple((x,tuple(a*(L//n) for a,n in zip(x,d,strict=True)),ords(d,x))
                 for x in elements(d))


def retained(d,x,a):
    # Evaluate all characters directly on H. Auxiliary bits vanish on H.
    L=lcm(*d)
    f=tuple(z*(L//n) for z,n in zip(x,d,strict=True))
    kernel=[y for y in product(range(2),range(0,d[1],2**a),*map(range,d[2:]))
            if sum(u*v for u,v in zip(f,y))%L==0]
    for z,g,o in table(d):
        if all(sum(u*v for u,v in zip(g,y))%L==0 for y in kernel):
            yield z,o


def host_counts():
    tally=Counter()
    observed=set()
    for q in (*range(1,42),48,51,60,63,64,65,85,96,105):
        for a in (2,3):
            for d,ps,x in profile(q,a):
                tally['primitive page']+=1
                o=ords(d,x)
                r=lcm(*o)//part(lcm(*o),2)
                R={p:part(v,2) for p,v in zip(ps[2:],o[2:])}
                R[2]=lcm(o[0],o[1]//gcd(o[1],2**a))
                n=2**(a+2)*r*max(R.values())
                chars=list(retained(d,x,a))
                assert len(chars)*4==n
                tally['retained']+=n
                exceptional=0
                for ell in sorted({3,5,7,11,13,*ps}-{2}):
                    U=R.get(ell,1)
                    V=max(v for p,v in R.items() if p!=ell)
                    D=U//gcd(U,V)
                    exceptional+=int(D>1)
                    parity=Counter()
                    for z,orders in chars:
                        # Delete the ell component, take the order and remove its ell part.
                        order=lcm(*(v for p,v in zip(ps,orders) if p!=ell))
                        reduced=order//part(order,ell)
                        if reduced%2:
                            # Each nonzero auxiliary bit leaves an order-two component.
                            parity[(z[0]+sum(z[2:]))%2]+=1
                    odd=r*D//2 if D==part(ell-1,2) else 0
                    assert parity[1]==odd and parity[0]==r*D-odd
                    assert r*D<=phi(q)
                    observed.add((D,odd>0))
                    tally['prime']+=1
                    for t in (2,3,4,5,8):
                        end=sum(n//2-parity[h%2] for h in range(1,t))
                        assert end==(t-1)*n//2-(t//2)*odd-((t-1)//2)*(r*D-odd)
                        tally['cutoff']+=1
                assert exceptional<=1
                tally['unique']+=int(exceptional==1)
    print(tally, sorted(observed))


def unit_group(n):
    d=[]
    for p,m in factors(n):
        if p==2 and m>=4:
            d.extend([2,m//4])
        else:
            d.append(phi(m))
    return tuple(d)


def kernels():
    counts=Counter()
    for n in range(1,61):
        d=unit_group(n)
        L=lcm(*d)
        xs=tuple(elements(d))
        def subgroup(f):
            H=frozenset(y for y in xs if sum(u*v for u,v in zip(f,y))%L==0)
            for z in (k for k in range(1,2*L+1) if gcd(k,L)==1):
                # Embedding to the roots of unity of order 2L by exponent 2z.
                assert all(((2*z*sum(u*v for u,v in zip(f,y)))%(2*L)==0)==(y in H) for y in xs)
                counts['embeddings']+=1
            return H
        fibers=Counter(subgroup(f) for _,f,_ in table(d))
        for H,m in fibers.items():
            assert m==phi(len(xs)//len(H))
            counts['realized']+=1
        if lcm(*d)<len(xs):
            assert frozenset([tuple(0 for _ in d)]) not in fibers
            counts['empty']+=1
        # Descend exactly by inspecting primitive local conductors.
        def conductor(x):
            i=0
            c=1
            for p,b in factors(n):
                if p==2 and b>=4:
                    s,j=x[i:i+2]
                    i+=2
                    c*=b//gcd(j,b//4) if j else (4 if s else 1)
                else:
                    z=x[i]
                    i+=1
                    c*=b//gcd(z,part(b,p)) if z else 1
            return c
        vals=Counter(map(conductor,xs))
        for M in range(1,61):
            assert sum(k for c,k in vals.items() if M%c==0)==phi(gcd(M,n))
            counts['level pairs']+=1
    print(counts)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    kernels()
    host_counts()
