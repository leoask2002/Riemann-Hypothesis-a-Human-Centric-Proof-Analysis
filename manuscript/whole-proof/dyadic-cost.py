"""Finite controls for the strict dyadic restriction calculation."""
from math import isqrt, gcd


def v(x):
    assert x
    return (x & -x).bit_length()-1


def cyclic(n,u,d):
    # Values at one generator for cocycles and for coboundaries.
    assert pow(u,d,n)==1
    norm=sum(pow(u,i,n) for i in range(d))%n
    return ({x for x in range(n) if x*norm%n==0},
            {x*(u-1)%n for x in range(n)})


def check():
    count=0
    for m in range(5,10):
        for r in range(4,m):
            D=2**(m-r)
            for k in (1,3,5):
                for sign in (-1,1):
                    z=sign*(1+k*2**r)
                    assert pow(z,D,2**m)==1 and pow(z,D//2,2**m) not in (1,2**m-1)
                    for h in range(1,11):
                        mod=2**(m+v(h))
                        u=pow(z,-h,mod*2)
                        assert pow(u,D,2*mod)==1+mod
                        ker,im=cyclic(mod,u,D)
                        assert ker==im
                        if h%2:
                            # Upper invariants drop to order two without i.
                            assert cyclic(2,u,D)==({0,1},{0})
                            assert mod//2 in im
                            # A proper decomposition subgroup sees only even powers.
                            assert all(j%2==0 for j in range(D) if gcd(j,D)>1)
                        count+=1
    for q,d in [(3,23),(11,263)]:
        assert all(n>1 and all(n%p for p in range(2,isqrt(n)+1)) for n in (q,d))
        assert q%8==3 and d%16==7 and (d+1)%q==0 and gcd(q*d,68)==1
        assert -q%8==5 and -d%8==1 and 17%8==1
    for k in range(3,16):
        assert set(x*x%(2**k) for x in range(1,2**k,2))==set(range(1,2**k,8))
    for h in range(1,16,2):
        for g in (1,17):
            assert (pow(g,-h,32)-1)%32==(0 if g==1 else 16)
    print(count,"cyclic tests, two residue pairs, both signs and a local primitive checked")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
