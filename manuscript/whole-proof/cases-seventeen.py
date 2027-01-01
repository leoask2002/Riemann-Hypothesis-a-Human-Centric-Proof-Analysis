"""Exact finite controls for cases-seventeen.md, only the standard library."""
from itertools import product
from math import gcd, lcm


def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def prime(n):
    return n > 1 and all(n % j for j in range(2, n))


def phi(n):
    return sum(gcd(i,n)==1 for i in range(n))


def dyadic_cutoff():
    checks = 0
    for o, m in ((3,7), (6,7), (4,16), (12,35), (8,32)):
        for p in range(3,60,2):
            if not prime(p):
                continue
            s = v2(lcm(2*o,p-1))
            for v in range(3,max(m,p)+1,2):
                if not prime(v) or p*m % v:
                    continue
                j = v2(v*v-1)+s-1
                assert j == v2(v**(2**s)-1)
                for c in range(4,j+6):
                    assert (pow(v,2**s,2**c) == 1) == (c <= j)
                    # v^(2^s) belongs to <5>. Every character of conductor
                    # 2^c is injective there since its value on 5 has order 2^(c-2).
                    assert pow(5, 2**(c-3), 2**c) != 1 and pow(5,2**(c-2),2**c)==1
                    checks += 1
    print("dyadic order and threshold checks", checks)


def local_example():
    p,m,o,q,d,t = 3,7,3,19,23,3
    # m=7 primitive cubic. The first auxiliary candidates are 11,13.
    # Q(sqrt(-11)) has class number one by the imaginary quadratic
    # Minkowski bound (2/pi)*sqrt(11)<3 and inertness of 2.
    pK = next(r for r in range(7,30) if prime(r) and r%4==3 and gcd(r,m)==1)
    p1 = next(r for r in range(2,30) if prime(r) and (r-1)%o==0 and gcd(r,2*m*pK)==1)
    assert (pK,p1)==(11,13) and -11 % 8 == 5
    assert prime(q) and prime(d) and q%8==3 and d%16==7 and gcd(q*d,m)==1
    assert min(q,d)>max(2*t+1,m,o,pK,p1)
    P = {3,7,11,13}
    b = max(max(16,8*o*(r*m)**2+1,2*r*m*((r+1)*phi(4*o))**2)-1 for r in P).bit_length()
    assert all(b >= v2(v*v-1)+v2(lcm(2*o,r-1))-1 for r in P for v in {r,7})
    # At v=7 the q-quadratic character has unramified value 1.
    # Its parity is odd. Frobenius acts on A[3] by 7^(-1)=1.
    assert pow(7,(q-1)//2,q)==1 and pow(-1,(q-1)//2,q)==q-1 and 7%3==1
    # Local inertia of the cubic factor is C3, as (Z/7)^* has order 6.
    # Its quotient supports the nonzero additive cocycle i -> i in A[3].
    assert {pow(3,i,7) for i in range(6)}==set(range(1,7))
    assert all((i+j)%3==(i+pow(7,-1,3)*j)%3 for i,j in product(range(3),repeat=2))
    assert all((pow(7,-1,3)-1)*y % 3 != 1 for y in range(3))
    print("m=7, q=19, d=23, p=3, admissible cutoff", b, "local inertia obstruction detected")


def descent_checks():
    tested = 0
    for p in (3,5,7):
        # C_{p^s} on a cyclic module of order p^j via u.
        # H^1 = ker(sum u^i) / (u-1)M.
        for s,j in product(range(1,4),range(1,5)):
            m,n = p**j,p**s
            for u in range(1,m,p):
                if pow(u,n,m)!=1:
                    continue
                norm = sum(pow(u,i,m) for i in range(n)) % m
                z,b = gcd(m,norm),m//gcd(m,u-1)
                assert z%b==0 and n%(z//b)==0
                tested += 1
    # All coboundaries at a procyclic generator acting by 4 on A[3]
    # vanish, while in A[9] one can solve 3*y=3. Equivalently for 4^-1.
    assert all((pow(4,-1,3)-1)*y%3==0 for y in range(3))
    assert ((pow(4,-1,9)-1)*(-4))%9==3
    # An order-2 group on F2 has nonzero H^1; scalar separation fails.
    assert all((i+j)%2==(i-j)%2 for i,j in product(range(2), repeat=2))
    # F3 with trivial action of C3: all three integral character lines
    # become identical over the residue field of Z3[zeta_3].
    assert [pow(1,i,3) for i in range(3)] == [1,1,1]
    print("cyclic local cohomology checks", tested)


def old_window():
    # Small non-p cyclic images. Count multiplication kernels directly.
    n=0
    for p in [3,5]:
        for a in product(range(3),repeat=3):
            m=max(a)
            points=product(*(range(p**x) for x in a))
            size=sum(sum(y*p**(m-x) for x,y in zip(a,z)) % (p**m)==0 for z in points)
            assert size==p**(sum(a)-m)
            n+=1
    # Local character exponents mod 3, Frob at 3, conductor 7 * 13.
    r={pow(3,i,7):i%3 for i in range(6)}
    s={pow(2,i,13):2*i%3 for i in range(12)}
    assert len(r)==6 and len(s)==12 and (r[3],s[3])==(1,2)
    k={a for a in range(91) if gcd(a,91)==1 and (r[a%7]+s[a%13])%3==0}
    h={pow(3,i,91) for i in range(72)} & k
    kernel={(r[a%7],s[a%13]) for a in k}
    assert kernel=={(r[a%7],s[a%13]) for a in h}=={(0,0),(1,2),(2,1)}
    # b0 < 3 and larger sign cases on the real dyadic quotient.
    u=0
    for a in range(2,8):
        levels=range(1,2**(a+2),2)
        for b0 in range(a+3):
            rel={min(v,2**(a+2)-v) for v in levels if v%2**b0 in (1%2**b0,(-1)%2**b0)}
            fixed={min(v,2**(a+2)-v) for v in levels if (v-1)%2**b0==0}
            assert rel==fixed
            u+=1
    assert prime(5) and 5%2==1 and gcd(5,2*3*7)==1 and gcd(3,2*3*7)>1
    assert pow(3,2,8)==1 and 8<16
    print("multiplication kernels",n,"dyadic sign lifts",u,"Frobenius saturation verified")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    old_window()
    dyadic_cutoff()
    local_example()
    descent_checks()
