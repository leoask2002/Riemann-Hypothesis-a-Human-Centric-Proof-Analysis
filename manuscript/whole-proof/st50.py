"""Enumerate exact primitive characters and minimum numbers of distinguishing values."""
from itertools import product
from math import gcd, isqrt, lcm, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def logs(p):
    # Multiplicative coordinates on the small residue rings used below.
    g=next(t for t in range(2,p) if len({pow(t,j,p) for j in range(p-1)})==p-1)
    return {pow(g,j,p):j for j in range(p-1)}


def check(a,odd):
    # Primitive characters at the exact conductor c. Record exponents of roots
    # of unity, comparing their values by divisibility in a common denominator.
    c=2**a * prod(odd)
    order=[p-1 for p in odd]
    coords=[logs(p) for p in odd]
    options=[range(1,p-1) for p in odd]
    targets=[[(p-1)//2] for p in odd]
    two={}
    if a>=2:
        n=2**(a-2)
        two={((-1)**j*pow(5,k,2**a))%2**a:(j,k) for j in range(2) for k in range(n)}
        assert len(two)==2*n
        order.extend((2,n))
        choices=([1],[0]) if a==2 else (range(2),range(1,n,2))
        options.extend(choices)
        targets.extend(choices)
    scale=lcm(*order)
    values=set()
    for u in range(1,c+1):
        if gcd(u,c)!=1:
            continue
        vec=[z[u%p] for p,z in zip(odd,coords)]
        if two:
            vec.extend(two[u%(2**a)])
        values.add(tuple(y*(scale//m) for y,m in zip(vec,order)))
    assert len(values)==prod(order)
    odd_rank=(2 if len(odd)==2 and gcd(odd[0]//2,odd[1]//2)>1
              else int(any(p>3 for p in odd)))
    expected=max(odd_rank,min(2,max(0,a-2)))
    full=list(product(*options))
    count=0
    for target in product(*targets):
        assert target in full
        ds=[tuple(y-x for x,y in zip(target,alt)) for alt in full if alt!=target]
        masks=set()
        for v in values:
            same=sum(1<<i for i,d in enumerate(ds)
                     if sum(r*s for r,s in zip(d,v))%scale==0)
            masks.add(same)
        if not ds:
            found=0
        elif 0 in masks:
            found=1
        else:
            assert any(not (i&j) for i in masks for j in masks)
            found=2
        assert found==expected,(c,target,found,expected)
        count+=1
    return count


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    tests=set()
    for q,d in [(3,23),(11,7),(43,7)]:
        assert prime(q) and prime(d) and q%8==3 and d%16==7
        assert pow(-d,(q-1)//2,q)==1
        for odd in [(),(q,),(d,),(q,d)]:
            for a in [0,2,3,4,5]:
                if 2**a * prod(odd)<=320:
                    tests.add((a,odd))
    total=sum(check(a,odd) for a,odd in sorted(tests))
    # A fresh quadratic twist invisible at every n through six.
    assert prime(241) and 241%(8*3*5)==1
    assert all(pow(n,120,241)==1 for n in range(1,7))
    assert pow(241,120,241)==0 and 241%7
    print(len(tests),'local parameter choices,',total,'primitive targets, fresh-prime test passed')
