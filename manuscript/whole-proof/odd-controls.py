"""Small exact controls for the comparison in odd-transfer.md."""
from fractions import Fraction as Q
from itertools import product


def cocycle_tests():
    # G = C_m x C_m. c fixes the first factor and inverts the second.
    # The first generator acts by a, the second trivially, on Z/m.
    # The two cocycle values u and v obey the norm and commutation equations.
    count=0
    for p,n in product([3,5,7],[1,2]):
        m=p**n
        for h in [1,2,p]:
            a=pow(1+p,-h,m)
            assert pow(a,m,m)==1
            norm=sum(pow(a,i,m) for i in range(m))%m
            boundaries={((a-1)*b%m,0) for b in range(m)}
            classes=set()
            odd=set()
            for u,v in product(range(m),repeat=2):
                if norm*u%m or (a-1)*v%m:
                    continue
                j=(u,(-v)%m)
                if ((u+j[0])%m,(v+j[1])%m) not in boundaries:
                    continue
                proj=((u-j[0])*pow(2,-1,m)%m,(v-j[1])*pow(2,-1,m)%m)
                assert proj==(0,v) and ((u-proj[0])%m,0) in boundaries
                orbit=frozenset(((u+r)%m,v) for r,_ in boundaries)
                assert [x for x in orbit if (2*x[0])%m==0]==[proj]
                classes.add(orbit)
                odd.add(proj)
                count+=1
            assert len(classes)==len(odd)
    # p=2, C2 acts via -1 on Z/4.  Both 0 and 2 are odd coboundaries
    # for the commuting involution J=id. The odd representative need not be unique.
    assert {(-2*b)%4 for b in range(4)}=={0,2}=={b for b in range(4) if 2*b%4==0}
    return count


def local_tests():
    count=0
    for p,s in product([3,5,7,11,13],range(1,7)):
        g=1+p
        # Solve the inverse-twist equation in Q/Z, on p-power torsion.
        a=Q(1,g)
        target=Q(1,p**s)
        primitive=Q(-g,p**(s+1))
        assert (a-1)*primitive==target
        assert (pow(g,-1,p)-1)%p==0
        assert primitive.denominator>target.denominator
        count+=1
    return count


def envelope():
    count=0
    for N,t in product(range(2,151),range(2,151)):
        u=N*t
        assert N+t+3<=2*u
        assert 4*(N+t+3)**27<=u**43
        for c in [0,1,42,43,44,99]:
            assert u**43+u**c<=u**(max(43,c)+1)
        count+=1
    # A single common integer paying for two weights separately need not
    # cover the sum of their valuations.
    def v(x,p):
        n=0
        while x%p==0:
            n+=1
            x//=p
        return n
    for a,b,c in product(range(1,19),repeat=3):
        for p in [3,5,7]:
            assert sum(v(x,p) for x in (a,b,c))==v(a*b*c,p)
    lengths=[v(45,3),v(9,3)]
    common=45
    assert max(lengths)<=v(common,3)<sum(lengths)
    return count


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    print("Finite signed cocycles",cocycle_tests())
    print("Divisible primitive controls",local_tests())
    print("Envelopes",envelope())
