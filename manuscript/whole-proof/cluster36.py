"""Direct tests of the finite trace contractor, inflation, and valuation controls."""
from functools import lru_cache,reduce
from itertools import product
from operator import xor


@lru_cache(None)
def mul(a,b):
    # F16 = F2[X]/(X^4+X+1)
    x=0
    while b:
        if b&1:
            x ^= a
        b >>= 1
        a <<= 1
        if a&16:
            a ^= 19
    return x


@lru_cache(None)
def action(i,x):
    for _ in range(i%4):
        x=mul(x,x)
    return x


def add(values):
    return reduce(xor,values,0)


def trace(d,x):
    return add(action(i,x) for i in range(d))


def diff(f,v):
    return add(f(v[:i]+v[i+1:]) for i in range(len(v)))


def contract(d,a,f,v):
    return add(mul(action(i,a),f((i,)+v)) for i in range(d))


def run():
    assert all({mul(x,y) for y in range(16)}==set(range(16)) for x in range(1,16))
    small=[x for x in range(16) if action(2,x)==x]
    assert len(small)==4 and trace(2,1)==trace(4,1)==0
    cases=nat=0
    for a in range(16):
        if trace(4,a)!=1:
            continue
        b=a^action(2,a)
        assert b in small and trace(2,b)==1
        for d,w,coeffs in [(4,a,(1,2,4,8)),(2,b,(1,small[2]))]:
            for n in (1,2):
                # Basis for equivariant homogeneous n-cochains over F2.
                for v,c in product(product(range(d),repeat=n),coeffs):
                    def f(t):
                        return action(t[0],c) if tuple((i-t[0])%d for i in t[1:])==v else 0
                    def h(t):
                        return contract(d,w,f,t)
                    def df(t):
                        return diff(f,t)
                    for t in product(range(d),repeat=n+1):
                        assert (diff(h,t)^contract(d,w,df,t))==f(t)
                        cases+=1
                    for t in product(range(d),repeat=n):
                        assert h(tuple((i+1)%d for i in t))==action(1,h(t))
                    if d==2:
                        for t in product(range(4),repeat=n):
                            assert h(t)==contract(4,a,f,t)
                            nat+=1
    # H^1 of C2 in characteristic 2. Ker(1+s) / im(1-s).
    def size(A,s):
        return sum(x==s(x) for x in A)//len({x^s(x) for x in A})
    assert size(range(4),lambda x: ((x&1)<<1)|(x>>1))==1
    assert size([0,3],lambda x:x)==2
    # C06. An exact p-adic test, including cancellation and the empty sum.
    count=0
    for p in (2,3,5):
        def val(x):
            if x==0:
                return float('inf')
            v=0
            while x%p==0:
                v+=1
                x//=p
            return v
        for m in range(5):
            for terms in product(range(-5,6),repeat=m):
                assert val(sum(terms))>=min(map(val,terms),default=float('inf'))
                count+=1
    print('contraction checks',cases,'inflations',nat,'finite sums',count)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
