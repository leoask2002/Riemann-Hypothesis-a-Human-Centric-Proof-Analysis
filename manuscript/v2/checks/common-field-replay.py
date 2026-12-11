"""Finite checks for the auxiliary-prime and local-condition lemmas.

Python 3.8+, standard library. No zero-free box or global cohomology group is
tested numerically. The sample primes certify the algebraic congruences only.
"""
from math import gcd, isqrt, prod
from fractions import Fraction


def prime(n):
    return n >= 2 and (n == 2 or n % 2 == 1 and all(
        n % d for d in range(3, isqrt(n) + 1, 2)))


def valuation(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def crt(residues):
    residue, period = 0, 1
    for a, m in residues:
        assert gcd(period, m) == 1
        residue += period * ((a-residue) * pow(period, -1, m) % m)
        period *= m
    return residue, period


def multiplicative_order(a, m):
    assert gcd(a, m) == 1
    power, order = a % m, 1
    while power != 1:
        power = power * a % m
        order += 1
    return order


def first_prime(residues):
    start, step = crt(residues)
    assert gcd(start, step) == 1
    while not prime(start):
        start += step
    return start


def real_degree(r, e):
    k = max(valuation(r-1, 2), valuation(r+1, 2))
    return 2**max(0, e+2-k)


def direct_degree(r, e):
    mod = 2**(e+2)
    a, order = r % mod, 1
    while a not in (1, mod-1):
        a = a*r % mod
        order += 1
    return order


def sign(a, p):
    value = pow(a, (p-1)//2, p)
    return -1 if value == p-1 else value


def project_sign(vector, character, modulus):
    # The four signs of the Klein group on its regular representation.
    def character_value(g):
        return -1 if bin(character & g).count("1") % 2 else 1
    quarter = pow(4, -1, modulus)
    return tuple(quarter * sum(character_value(g)*vector[i^g] for g in range(4))
                 % modulus for i in range(4))


def make_pair(small):
    roots = [(next(a for a in range(2, p*p)
                   if gcd(a, p) == 1 and multiplicative_order(a,p*p) == p*(p-1)),
              p*p) for p in small]
    q = first_prime([(3,8), *roots])
    assert q > max(small)
    d = first_prime([(7,16), (q-1,q*q), *((p-1,p*p) for p in small)])
    assert d != q and d > max(small)
    return q, d


def check():
    small = (3,5,7)
    q,d = make_pair(small)
    print(f"CRT example: q={q}, d={d}; v_q(d+1)={valuation(d+1,q)}")
    assert valuation(d+1,q) == 1
    cases = 0
    for p in small:
        for k in range(1, 181):
            assert valuation(q**k-1,p) == (1+valuation(k,p) if k%(p-1)==0 else 0)
            assert valuation(d**k-1,p) == (1+valuation(k,p) if k%2==0 else 0)
            cases += 2
    print(f"{cases} exact valuations")
    count = 0
    for r in range(3,2000,2):
        if not prime(r):
            continue
        for e in range(9):
            f = real_degree(r,e)
            assert direct_degree(r,e) == f
            assert (f == 1) == (r % (2**(e+2)) in (1,2**(e+2)-1))
            if r < 2**(e+2)-1:
                assert f % 2 == 0
            count += 1
    print(f"{count} Frobenius orders in the real cyclotomic quotient")
    # Enumerate CRT sign patterns, separately from the primitive-root choice.
    for mask in range(2**len(small)):
        signs = [1 if mask >> j & 1 else -1 for j in range(len(small))]
        residues = [(next(a for a in range(1,p) if sign(-a,p)==wanted),p)
                    for p,wanted in zip(small,signs)]
        a,_ = crt([(3,8),*residues])
        assert [sign(-a,p) for p in small] == signs
    # At p=7 one quadratic nonsquare becomes a square over the degree-two
    # residue extension. At 17 both nonsquares remain over the base field.
    assert real_degree(7,2)==2 and sign(-23,7)==-1 and pow(-23,(7**2-1)//2,7)==1
    assert real_degree(17,2)==1 and sign(-3,17)==sign(-23,17)==-1
    # Exact product over all coefficient primes, checked by trial division.
    for norm in (3,5,7,9):
        for h in range(1,6):
            n = norm**(h+1)-1
            remaining, parts, divisor = n, [], 2
            while divisor*divisor <= remaining:
                order = valuation(remaining, divisor)
                if order:
                    assert prime(divisor)
                    parts.append(divisor**order)
                    remaining //= divisor**order
                divisor += 1
            assert prod(parts)*remaining == n and (remaining==1 or prime(remaining))
            assert gcd(n,norm) == 1
    print("8 CRT sign patterns, two distinct local behaviors, 20 Euler products verified")
    zero = (0,0,0,0)
    checks = 0
    for p in small:
        for depth in range(1,4):
            modulus = p**depth
            for column in range(4):
                unit = tuple(int(i==column) for i in range(4))
                parts = [project_sign(unit, eta, modulus) for eta in range(4)]
                assert tuple(sum(row)%modulus for row in zip(*parts)) == unit
                for eta,part in enumerate(parts):
                    for other in range(4):
                        assert project_sign(part, other, modulus) == (part if other==eta else zero)
                        checks += 1
    print(f"{checks} signed projector compositions at nine odd prime-power levels")
    # First select one of three first primes uniformly; then select one of
    # 1, 3 or 2 second candidates. These weights differ from uniform on pairs.
    weights = [Fraction(1,3*n) for n in (1,3,2) for _ in range(n)]
    masses = [sum(w for i,w in enumerate(weights) if event & (1<<i))
              for event in range(1<<len(weights))]
    assert masses[-1] == 1 and masses[1] != Fraction(1,len(weights))
    for good_arithmetic, arithmetic_mass in enumerate(masses):
        for failed_analytic, failed_mass in enumerate(masses):
            if arithmetic_mass > failed_mass:
                assert good_arithmetic & ~failed_analytic
    # At the size thresholds, compare the logarithms exactly.
    for log_k in (0,1,2,5):
        for extra in (0,1,10):
            log_w = max(3*log_k,400*log_k) + extra
            lo, hi = log_w+log_k, Fraction(3,2)*(log_w+log_k)
            assert hi <= 2*log_w
            for log_x in (lo,(lo+hi)/2,hi):
                log_t = log_x-log_k
                assert log_w <= log_t <= 2*log_w and 400*log_x <= 401*log_t
    print("4,096 event pairs with unequal fibre sizes; 36 window rescalings")


if __name__ == "__main__":
    check()
