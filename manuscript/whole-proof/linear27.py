"""Check the higher-precision local example and Bernoulli congruences."""
if not __debug__:
    raise RuntimeError("Run with assertions")
from arithmetic27 import coef, pol, units, vp, val_ge, gcd, product

checks = 0
for p,f,k,R in product((3,5,7), (1,3,4,5,7), range(2,14), (1,2)):
    M = f*p**R
    a = next(a for a in (3,5,7,11,13) if gcd(a,M)==1)
    c = coef(M,k)
    for b in units(M):
        y = pow(a,-1,M)*b%M
        e = (a-1)//2-(a*y-b)//M
        assert val_ge(pol(c,b)-a**k*pol(c,y)-b**(k-1)*e,p,vp(M,p))
        checks += 1
assert checks == 15360 and vp(pow(6,-4,25)-1,5) == 1
print("Odd precision comparisons", checks)

# Check the weighted inertia reindexing on nontrivial characters with p dividing f
# as well as conductors prime to p. Use quadratic characters of prime conductor.
from sympy import legendre_symbol
reindexed = 0
for p, f, R in product((3,5,7), (3,5,7), (1,2)):
    M = f * p**R
    a = next(a for a in (3,5,7,11) if gcd(a,M)==1)
    for h in range(1,7):
        if (-1)**(h+1) != int(legendre_symbol(-1,f)):
            continue
        weight = lambda b: pow(b,h,p**R)*int(legendre_symbol(b,f))
        s = lambda b: a*b//M - a*(M-b)//M
        F = sum(weight(b)*s(b) for b in units(M))
        for c in (a, a+M, M-1):
            kappa = sum(weight(b)*(c*s(b)-s(c*b%M)) for b in units(M))
            assert (weight(c)*kappa-(c*weight(c)-1)*F) % (p**R) == 0
            reindexed += 1
assert reindexed==162
print("Weighted inertia identities", reindexed)
