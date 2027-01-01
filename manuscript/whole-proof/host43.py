"""Exact controls for host43.md. No arithmetic supply is assumed in these finite tests."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def tower():
    # Primitive odd-modulus characters at a prime m, and all dyadic characters
    # through conductor 16. Work with their values in Q/Z, using primitive lifts.
    q, d = 11, 263
    assert q % 8 == 3 and d % 16 == 7 and (d+1) % q == 0
    assert all(n % j for n in (q,d) for j in range(2,n))
    q2, d2 = (pow(2,(n-1)//2,n) for n in (q,d))
    assert (q2,d2) == (q-1,1)
    count = losses = 0
    for m in (3,5,7,13,17,19):
        g = next(i for i in range(2,m) if len({pow(i,j,m) for j in range(m-1)}) == m-1)
        # Indices stand for powers of g in the cyclic group, with no field arithmetic needed.
        step = next(j for j in range(m-1) if pow(g,j,m)==2)
        period = lcm(2,(m-1)//gcd(step,m-1))
        dyadic = {(pow(5,j,16)*(-1)**u)%16:(u,j) for j in range(4) for u in range(2)}
        for i,sign,even in product(range(1,m-1),range(2),range(4)):
            w = F(i,m-1).denominator
            v = F(step*i,m-1).denominator
            # On the odd modulus allow all units globally, but only Frobenius powers
            # fixing both quadratic factors locally.
            glob = {F(i*j,m-1)%1 for j in range(m-1)}
            loc = {F(i*step*j,m-1)%1 for j in range(period)
                   if pow(q2,j,q)==1 and pow(d2,j,d)==1}
            def value(t):
                u,j = dyadic[t%16]
                return (F(sign*u,2)+F(even*j,4))%1
            assert len({(value(t)+a)%1 for t in (1,-1) for a in glob})==lcm(w,1+sign)
            for a,b in ((2,3),(2,5),(3,5)):
                lost=[]
                for image in (glob,loc):
                    # Project the stabilizer at each page to the top dyadic units.
                    def stabilizer(page):
                        N=2**(page+2)
                        return {t for t in range(1,2**(b+3),2)
                                if t%N in (1,N-1) and (-value(t))%1 in image}
                    A,B,C=stabilizer(a),stabilizer(b),stabilizer(b+1)
                    assert C<=B<=A and len(A)==len(B)*2**(b-a)
                    assert len(B)==2*len(C)
                    assert any(t%4==3 for t in B)==any(t%4==3 for t in C)
                    lost.append(any(t%4==3 for t in B))
                loss=lost==[True,False]
                assert loss==(sign==1 and w%2==0 and v%4!=0)
                losses+=loss
                count+=1
    return count,losses


def blocks():
    # In coordinates x^nu, compare the earliest possible test to each host interval.
    total=0
    for c in range(1,65):
        for loss in (False,True):
            h=c.bit_length()-1
            for first in (5000,5317):
                b=first+h
                y=2**(b-1)
                left=c*2**(first-1)
                right=c*2**b
                assert y<=left
                # Since nu < 3, it suffices for the ratio of the scales to the
                # powers 401 and 400 to be at least 2^3 after raising to nu.
                assert y>=8*(2*c)**400
                if loss:
                    for t in range(1,100):
                        assert sum(i%2 for i in range(t,2*t))>=t//2
                assert right==(2*c)*y
                earlier=c*2**(first-2)
                assert y>earlier
                total+=1
    return total


def greedy():
    # Binary k x r matrices, r=2, k=4. For each row basis compute the
    # two valuation sums with strictly and weakly decreasing inputs.
    total=0
    for rows in product(range(4),repeat=4):
        bases=[(i,j) for i,j in combinations(range(4),2) if rows[i] and rows[j] and rows[i]!=rows[j]]
        if not bases:
            continue
        chosen=[]
        for t in reversed(range(4)):
            if rows[t] and rows[t] not in [rows[i] for i in chosen]:
                chosen.append(t)
            if len(chosen)==2:
                break
        I=tuple(reversed(chosen))
        assert I in bases
        def score(i,j):
            return -i-j-j//2
        assert all(I==J or (I[0]>=J[0] and I[1]>=J[1] and score(*I)<score(*J)) for J in bases)
        total+=1
    return total


def gaps():
    # R=eps=1/4. The required interval for a tower power is [n/32,n/16].
    p=2**38
    assert p>=1+32*(1+2**32)
    for m in range(1,13):
        n=64*p**m
        assert n%4==0 and p**m<n//32<=n//16<p**(m+1)
        assert (n//4)*2-1+n//4<=n
        assert 16*p**m<=24*p**m<=32*p**m
    return 12


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    print("tower cases and losses",tower(),"blocks",blocks(),"row tests",greedy(),"length gaps",gaps())
