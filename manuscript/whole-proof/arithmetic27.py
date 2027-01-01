"""Exact finite tests for the signed Bernoulli ideal. No class group computation."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, lcm, prod


def primes(n):
    return [p for p in range(2, n + 1) if all(p % r for r in range(2, int(p**0.5) + 1))]


def units(n):
    return [b for b in range(1, n) if gcd(b, n) == 1]


def vp(m, p):
    assert m != 0
    if isinstance(m, F):
        return vp(m.numerator, p) - vp(m.denominator, p)
    d = 0
    while m % p == 0:
        d += 1
        m //= p
    return d


def val_ge(x, p, d):
    return not x or vp(x, p) >= d


def bernoulli(k):
    b = [F(1)]
    for i in range(1, k + 1):
        b.append(-sum(comb(i + 1, j) * b[j] for j in range(i)) / (i + 1))
    return b


def coef(n, k):
    # N^(k-1) B_k(x/N) / k by powers of x
    return [comb(k, j) * a * F(n**j, n * k) for j, a in enumerate(bernoulli(k))]


def pol(c, x):
    v = c[0]
    for a in c[1:]:
        v = v*x + a
    return v


def congruence():
    checks = bad = 0
    for p, n, k in product((2, 3, 5, 7), (3, 4, 5), range(2, 8)):
        m = 4 if p == 2 else 2
        M = n*p**m
        c = coef(M, k)
        D = vp(M, p) - vp(2*k*factorial(k+1), p)
        a = next(a for a in (3, 5, 7, 11) if gcd(a, M) == 1)
        inv = pow(a, -1, M)
        sums = {i: 0 for i in units(n)}
        target = {i: pol(coef(n, k), i) for i in units(n)}
        for b in units(M):
            y = (inv*b) % M
            e = (a - 1)//2 - (a*y - b)//M
            v = pol(c, b)
            sums[b % n] += v
            z = v - a**k * pol(c, y)
            assert val_ge(z - e * b**(k-1), p, D)
            bad += not val_ge(z - e * b**k, p, D)
            checks += 1
        for i in sums:
            expected = target[i]
            if n % p:
                expected -= p**(k-1) * target[(pow(p, -1, n)*i) % n]
            assert sums[i] == expected
    assert bad > 0
    print("Bernoulli comparisons", checks, "wrong-twist failures", bad)


def gauss():
    checks = 0
    for m in range(3, 22):
        r = next(r for r in primes(256) if r % m == 1)
        a = next(a for a in (3, 5, 7, 11) if m % a)
        for b in units(m):
            d = (r-1)*b//m
            weight = [(x, pow(x, -d, r)) for x in range(1, r)]
            coeff = [sum(w * comb(x, j) for x, w in weight) % r for j in range(d+1)]
            assert coeff == [0]*d + [(-pow(factorial(d), -1, r)) % r]
            y = b*pow(a, -1, m) % m
            assert ((r-1)*y//m)*a - d == (r-1)*((a*y-b)//m)
            checks += 1
    print("Gauss expansions", checks)


def det_exp(A):
    """Return absolute determinant and common denominator of the inverse."""
    n = len(A)
    rows = [list(map(F, row)) + [F(i == j) for j in range(n)] for i, row in enumerate(A)]
    det = F(1)
    for j in range(n):
        pivot = next(i for i in range(j,n) if rows[i][j])
        rows[j],rows[pivot] = rows[pivot],rows[j]
        f = rows[j][j]
        det *= f
        rows[j] = [x/f for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                rows[i] = [x-rows[i][j]*y for x,y in zip(rows[i], rows[j])]
    exp = lcm(*(x.denominator for row in rows for x in row[n:]))
    return abs(det),exp


def delta(n,k,rho,p):
    # First compute the exponent via powers of all kernel lifts modulo n*p^j.
    # For p|n, varying one lift modulo p^(v_p(n)+1) suffices for the minimum
    # except at 2 where we include residues mod 8. Use all units mod p^2 otherwise.
    w = 1 if n % p else (p**vp(n,p))
    mod = lcm(n, 8 if p == 2 and w <= 4 else max(p*p,w*p))
    one = rho(1)
    return min(vp(a**k-1,p) for a in units(mod) if a > 1 and rho(a)==one)


def signed(n,k,rho):
    G = {}
    for b in units(n):
        G.setdefault(rho(b),b)
    one = rho(1)
    assert one != rho(-1)
    sig = (-1)**k
    reps = [b for b in G.values() if b < G[rho(-b)]]
    assert reps[0] == 1 and 2*len(reps) == len(G)
    sign = {rho(s*b): (i,1 if s==1 else sig) for i,b in enumerate(reps) for s in (1,-1)}
    d = len(reps)
    B = [[F(0)]*d for _ in range(d)]
    c = coef(n,k)
    for b in units(n):
        v = pol(c,b)
        for j,x in enumerate(reps):
            i,s = sign[rho(x*b)]
            B[i][j] += s*v
    candidates = sorted(set(primes(k+1)) | {q for q in (2,3,5,7,11,13,17,19,23) if n % q == 0})
    assert prod(q**vp(n,q) for q in candidates if n%q == 0) == n
    w = prod(p**delta(n,k,rho,p) for p in candidates)
    assert (4*n*k*factorial(k+1)) % w == 0
    coords = []
    for b in reps:
        a = b
        while gcd(a,2*w)>1:
            a += n
        coords.append(pow(a,-k,w))
    for a in range(1, 3*n):
        if gcd(a,2*n*w) == 1:
            i,s = sign[rho(a)]
            assert (s*coords[i]*a**k - 1) % w == 0
    B0,_ = det_exp(B)
    J = [[row[0]*w] + [y-row[0]*c for y,c in zip(row[1:], coords[1:])] for row in B]
    assert all(x.denominator == 1 for row in J for x in row)
    D,q = det_exp(J)
    assert D == w*B0 and D.denominator == 1 and D % q == 0
    assert 2*D <= (k*n)**(8*len(G)*k)
    return w,int(D),q


def matrices():
    outputs = []
    for n in (3,4,5,7,8,9,11,12,13,15,16,20,21,24):
        for k in range(2,7):
            row = signed(n,k,lambda a:a%n)
            outputs.append(row)
            if n == 7 and k in (2,3):
                print("cyclotomic N, k, w, index, exponent", n,k,*row)
    # Real cubic character at 7 and negative quadratic characters at 11 and 19.
    n = 4*7*11*19
    for k in (2,3,4):
        row = signed(n,k,lambda a:(pow(a,2,7),pow(a,5,11),pow(a,9,19)))
        print("degree twelve N, k, w, index, exponent", n,k,*row)
        outputs.append(row)
    assert any(d>q for _,d,q in outputs)
    print("signed matrices",len(outputs),"strict exponent improvements",sum(d>q for _,d,q in outputs))


def floor_check():
    comparisons = wrong = 0
    for n in (3,4,5,7,8,9,11):
        for h in (1,2,3,5,7):
            p = next(p for p in primes(43) if p>n+h+4)
            a = next(a for a in range(1+2*n,2*n*p,2*n)
                     if a%p and all(pow(a,b,p)!=1 for b in range(1,p-1)))
            target = {i: pol(coef(n,h+1),i) for i in units(n)}
            for m in (1,2,3):
                M = n*p**m
                sums = {i: 0 for i in target}
                for b in range(1,M):
                    if gcd(b,M)==1:
                        sums[b%n] += ((a*b)//M - (a*(M-b))//M)*b**h
                for i,v in sums.items():
                    z = -F(a**h,2)*v
                    u = 1-a**(h+1)
                    assert val_ge(z-u*(target[i]-p**h*target[i*pow(p,-1,n)%n]),p,m)
                    wrong += not val_ge(z-u*target[i],p,m)
                    comparisons += 1
                if (n,h,p)==(5,7,19):
                    def chi(i):
                        return 1 if i in (1,4) else -1
                    assert sum(chi(i)*v for i,v in target.items())==-722
                    floor_sum = sum(chi(i)*v for i,v in sums.items())
                    assert val_ge(floor_sum,19,m)==(m<=2)
    assert wrong>0
    print("floor comparisons",comparisons,"missing Euler failures",wrong)
    print("quadratic mod 5, h=7, p=19, first nonzero depth 3")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    gauss()
    congruence()
    matrices()
    assert signed(32,2,lambda a:a%32)==(192,1117440,2910)
    floor_check()
