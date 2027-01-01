"""Exact finite controls for the low-level comparison. No Lean or number field computation."""
from itertools import product, combinations
from math import gcd


def length(p, n):
    d = 0
    while n > 1:
        assert n % p == 0
        n //= p
        d += 1
    assert n == 1
    return d


def boundaries():
    count = 0
    for p in (2, 3):
        for r, c, e in product(range(1, 6), range(6), range(6)):
            for a in range(min(c, e) + 1):
                # In local coordinates, inclusion A[p^a] -> A[p^c] multiplies by p^(c-a).
                rows = {(x * p**(c-a) % p**min(c,r), x * p**(e-a) % p**min(e,r))
                        for x in range(p**min(r,a))}
                image = max(0, a-max(0, min(c, e)-r))
                assert length(p, len(rows)) == image
                assert 0 <= image <= min(r, a)
                count += 1
    return count


def pairing():
    count = 0
    for p, r in [(2, 1), (2, 2), (3, 1)]:
        m = p**r
        for c, e in product(range(r+1), repeat=2):
            U = list(product(range(p**c), range(p**e)))
            tests = [(a*p**(r-c), b*p**(r-e)) for a,b in U]
            def apply(x, t):
                return (x[0]*t[0] + x[1]*t[1]) % m
            # Lists of three tests including all dependent and zero triples.
            for triple in product(tests, repeat=3):
                ker = [x for x in U if all(apply(x,t)==0 for t in triple)]
                image = {tuple(apply(x,t) for t in triple) for x in U}
                assert len(ker)*len(image) == len(U)
                assert any(all(any(apply(x,t) for t in sub) for x in U if x not in ker)
                           for sub in combinations(triple,2))
                # Model X as a split product with a nonzero strict finite kernel.
                # Quotient by a global boundary of order p: it may map to zero in U.
                for g in [(0,0)] + [x for x in ker if x!=(0,0)
                                    and p*x[0]%p**c==p*x[1]%p**e==0][:1]:
                    b = int(g!=(0,0))
                    # Enumerate cosets reduced by their first coordinate.
                    cosets = {((x[0]-j*g[0])%p**c, (x[1]-j*g[1])%p**e)
                              for j in range(p) for x in ker}
                    strict = {((-j*g[0])%p**c,(-j*g[1])%p**e) for j in range(p)}
                    assert length(p,len(cosets)) == 1+c+e-length(p,len(image))-1
                    assert length(p,p//len(strict)) == 1-b
                    assert length(p,len(cosets)//len(strict)) == c+e-length(p,len(image))-b
                    count += 1
    return count


def dyadic():
    count = 0
    for m, h in product(range(4,10), range(1,12,2)):
        n = 2**(m+2)  # additive coordinates in A[n]
        u = pow(1+2**m, -h, n)
        z = (0,n//2)
        def cob(x):
            return (-2*x % n, (u-1)*x % n)
        # Cocycle on -1 and the procyclic generator. The latter has no finite-order relation.
        assert gcd(u-1,n) == 2**m and (u-1)*z[0] % n == -2*z[1] % n
        assert cob(2)[1] == z[1] and z not in {cob(x) for x in range(n)}
        for r in range(1,m+1):
            step = n//2**r
            loc = {cob(x)[1] for x in range(0,n,step)}
            assert loc == {0}
            extras = {cob(x) for x in range(n) if all(v%step==0 for v in cob(x))
                      and cob(x)[1] in loc}
            normal = {cob(x) for x in range(0,n,step)}
            assert normal <= extras and len(extras)//len(normal) == (2 if r<m else 1)
            # All possible differences b have order at most 2^(r+1).
            lifts = {(a,b) for x in range(n) for a,b in [(cob(x)[0],(z[1]+cob(x)[1])%n)]
                     if a%step==0 and b in loc}
            assert bool(lifts) == (r==m)
            if r<m:
                assert cob(step//2) in extras-normal
            else:
                assert (cob(-2)[0],0) in lifts
            count += 1
    return count


def exterior():
    count = 0
    for p, t, r in product((3,5,7,11,13,17,19), range(2,86), range(1,6)):
        # Directly test invariance under every unit, using generators found by enumeration.
        n = p**r
        a = next(b for b in range(2,p*p) if b%p and
                 len({pow(b,j,p*p) for j in range(p*(p-1))}) == p*(p-1))
        k = (t-1)//(p-1)
        exact = sum(length(p,gcd(n,pow(a,h,n)-1)) for h in range(1,t))
        assert exact == k + sum(k//p**j for j in range(1,r))
        count += 1
    return count


def trace():
    values = []
    for q in (2,3):
        points = 1+sum((y*y+y-x**3+x*x+10*x+20)%q==0 for x,y in product(range(q),repeat=2))
        t = q+1-points
        a,b = 2,t
        for _ in range(2,13):
            a,b = b,t*b-q*a
        values.append((points,t,b,1+q**12-b))
    assert values == [(5,-2,-128,4225),(5,-1,-1358,532800)]
    assert gcd(*(v[-1] for v in values)) == 25
    assert 3**2-2 == 7 and gcd(6,7)==1
    return values


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("inclusions",boundaries(),"pairing models",pairing(),"strict tests",dyadic(),
          "exterior sums",exterior())
    print("G13 traces",trace())
