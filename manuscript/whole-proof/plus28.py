"""Exact finite checks for plus28.md. No arithmetic group is computed here."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2,isqrt(n)+1))

def real_places():

    checks = 0
    for p in range(3,2048,2):
        if not prime(p) or (p%8!=3 and p%16!=7):
            continue
        for a in range(12):
            m = 2**(a+2)
            x,order = p%m,1
            while x not in (1,m-1):
                x,order = x*x%m,order*2
            assert 2**a//order == (1 if a==0 or p%8==3 else 2)
            checks += 1
    return checks

def modules():
    """All 2 by 2 involutions and commuting p-power operators in these rings."""
    I = (1,0,0,1)
    checks,strict = 0,0
    for p,m in ((2,4),(2,8),(3,9)):
        def mul(A,B):
            a,b,c,d = A
            e,f,g,h = B
            return ((a*e+b*g)%m,(a*f+b*h)%m,(c*e+d*g)%m,(c*f+d*h)%m)
        def act(A,v):
            a,b,c,d = A
            x,y = v
            return ((a*x+b*y)%m,(c*x+d*y)%m)
        def image(A,X):
            return {act(A,v) for v in X}
        def shift(A,z):
            a,b,c,d = A
            return ((a+z)%m,b,c,(d+z)%m)
        C,U = [],[]
        X = list(product(range(m),repeat=2))
        for A in product(range(m),repeat=4):
            a,b,c,d = A
            if mul(A,A)==I:
                C.append(A)
            if (a+d-2)%p==0 and (a*d-b*c-1)%p==0:
                U.append(A)
        DX = {u:image(shift(u,-1),X) for u in U}
        for c in C:
            Y = image(shift(c,1),X)
            for u in U:
                if mul(c,u)!=mul(u,c):
                    continue
                D = shift(u,-1)
                W = DX[u]
                intersection = Y & W
                DY = image(D,Y)
                assert DY <= intersection
                full = len(X)//len(W)
                critical = len(X)*len(intersection)//(len(Y)*len(W))
                comparison = len(Y)//len(DY)
                assert comparison <= full <= critical*comparison
                assert full % comparison == 0 and full % critical == 0
                checks += 1
                strict += int(full < critical*comparison)
    assert strict > 0
    return checks,strict

def weighted_step():
    assert gcd(9 * pow(5,-2,256) - 1,256)==16 > 4*gcd(-2,256)
    """Cyclic modules at and well beyond the comparison layer, including torsion."""

    checks = 0
    for p in (2,3,5,7):
        s = 2 if p==2 else 1
        m = p**36
        u = 1+p**s
        for h,k in product(range(1,20),repeat=2):
            for depth in (7,9,18):
                a = (1+p**depth)*pow(u,h-k,m)%m
                def size(b):
                    return gcd(pow(a,p**b,m)-1,m)
                prev = size(0)
                for b in range(1,12):
                    cur = size(b)
                    assert cur%prev==0 and cur<=p*prev
                    if h!=k:
                        assert cur<=p**(s+b)*gcd(h-k,m)
                    checks += 1
                    prev = cur
        # One exceptional weight can evade every bound from the other weights.
        assert gcd(pow(1+p**28,p**3,m)-1,m)==p**31
    return checks

def windows():

    checks = 0
    for T in (1,2,401,10000):
        for eps in map(F,("1/53","1/100","1/10000")):
            for R in range(81):
                rho = eps/4
                sigma = 4*eps/5*(1-F(1,4*(R+1)))
                J = 4*(5*T/eps)**R
                v = F(1)
                for _ in range(R):
                    last = 2*T*v
                    v = (4*T*v+rho)/sigma
                    assert (sigma*v-rho)/2 == last
                assert 2*v<=J and 0<sigma<4*eps/5
                checks += 1
    return checks

def characters():
    """The three C3 characters over Z[zeta_3]/3^j, zeta_3^2+zeta_3+1=0."""

    checks = 0
    for j in (1,2,3,4):
        m = 3**j
        X = list(product(range(m),repeat=2))
        def zeta(v):
            x,y=v
            return (-y%m,(x-y)%m)
        def norm(v):
            return tuple((x+y+z)%m for x,y,z in zip(v,zeta(v),zeta(zeta(v))))
        for v in X:
            assert norm(v)==(0,0) and zeta(zeta(zeta(v)))==v
            checks+=1
        fixed = [v for v in X if zeta(v)==v]
        assert len(fixed)==3
        # On the trivial module the summed eigenline kernel has nine elements.
        relations = [((-(x+u))%m,(-(y+v))%m) for (x,y),(u,v) in product(fixed,repeat=2)]
        assert len(relations)==9 and all(3*x%m==3*y%m==0 for x,y in relations)
    return checks

if __name__=="__main__":
    print("dyadic splitting",real_places())
    print("coinvariants (all, strict)",modules())
    print("cyclic growth",weighted_step())
    print("intervals",windows())
    print("character vectors",characters())
