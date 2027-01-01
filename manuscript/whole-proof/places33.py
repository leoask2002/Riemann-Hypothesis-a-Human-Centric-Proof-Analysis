"""Exhaustive small cases for the historical and component comparisons."""
from math import gcd,lcm
from itertools import product,combinations


def combine(a,b,m,n):
    g=gcd(m,n)
    if (b-a)%g:
        return None
    z=a+m*((b-a)//g)*pow(m//g,-1,n//g)
    return z%lcm(m,n)


def run():
    assert all((i*i-14)%3 for i in range(3))
    assert combine(32,2,60,90)==92
    assert combine(92,2,180,150)==452 and combine(92,1,180,150) is None
    assert (452-91)%180==1
    assert 16%lcm(15,3)==1 and 16%45!=1
    assert 4*(3-1)%4==0 and (3-1)%4!=0
    assert set(p for p in (2,3) if 9%p==0)=={3} and 3%9
    good=bad=0
    for m,n in product(range(2,23),repeat=2):
        for a,b in product(range(m),range(n)):
            z=combine(a,b,m,n)
            if z is None:
                assert (b-a)%gcd(m,n)
                bad+=1
                continue
            x=z-3*lcm(m,n)
            assert 0<=z<lcm(m,n) and (x%m,x%n)==(a,b)
            assert ((1+m*n)%lcm(m,n))==1
            good+=1
    print(good,'valid and',bad,'inconsistent CRT pairs')
    cases=0
    for d,M,b,k in product(range(3,52,4),range(1,33),range(-3,4),range(-3,4)):
        A=2+M*(b+2*k)
        B=M*b
        v=A*A+d*B*B
        assert v%4==0
        p=v//4
        assert p-1==M*(b+2*k+M*((d//4+1)*b*b+b*k+k*k))
        for s in range(1,M+1):
            if M%s==0:
                assert B%s==0 and (A-2-B)%(2*s)==0 and gcd(s,p)==1
        cases+=1
    print(cases,'quadratic norm cases')
    count=0
    for M,k in product(range(1,65),range(1,9)):
        z=lcm(2**k,M)
        for Q in range(1,z+1):
            if z%Q==0:
                assert M%(Q//(Q&-Q))==0
                for p in range(2,65):
                    if Q%p==0 and all(p%d for d in range(2,p)):
                        assert (2*M)%p==0
                count+=1
    print(count,'dyadic divisors')
    primes=[n for n in range(2,44) if all(n%m for m in range(2,n))]
    total=0
    for size in range(1,len(primes)+1):
        for subset in combinations(primes,size):
            n=max(subset)
            assert len(set(subset))<=n-1
            total+=1
    print(total,'nonempty prime subsets')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
