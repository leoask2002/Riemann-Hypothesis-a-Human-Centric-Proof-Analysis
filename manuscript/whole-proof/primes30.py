"""Recompute the published splitting table and all six elliptic traces from scratch."""
from math import isqrt
from itertools import product


def residue(a,b):
    p=a*a+b*b
    assert p>2 and all(p%j for j in range(2,isqrt(p)+1))
    i=-a*pow(b,-1,p)%p
    assert (1+i*i)%p==0 and (1+i)%p and (4+5*i)%p
    return p,i


def test():
    listed=[(-2,-1),(1,2),(-2,-3),(4,1),(-4,1),(5,-2),(5,4),(-7,-8)]
    expected=['100','110','101','010','011','111','000','001']
    for (a,b),bits in zip(listed,expected):
        p,i=residue(a,b)
        squares={j*j%p for j in range(p)}
        computed=''.join(str(int(v%p not in squares)) for v in (i,1+i,4+5*i))
        assert computed==bits,(a,b,computed,bits)
    assert len(set(expected))==8
    six=[(1,2,-2),(-2,-3,6),(4,1,2),(-4,1,6),(5,2,10),(-7,-8,-14)]
    counts=[]
    for a,b,t in six:
        p,i=residue(a,b)
        n=1+sum((y*y+(i+1)*(x+1)*y-x**3-(i-1)*x*x+5*i*x-2*i)%p==0
                for x,y in product(range(p),repeat=2))
        assert p+1-n==t and n%4==0
        counts.append(n)
    assert counts==[8,8,16,12,20,128]
    assert len({residue(a,b)[0] for a,b,t in six})==5
    # A cubic vanishes throughout the size-one and size-two masks.
    assert all(x*y*z==0 for x,y,z in product(range(2),repeat=3) if 1<=x+y+z<=2)
    print('Eight splitting patterns and six point counts',counts)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    test()
