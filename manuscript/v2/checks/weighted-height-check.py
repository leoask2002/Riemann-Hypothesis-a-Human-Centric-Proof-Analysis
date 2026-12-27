"""Finite arithmetic replay for the weighted-height and window manuscript.

Python 3.11+ with its standard library. Run this file without arguments.
Fractions are exact. Green's identity uses 76 decimal digits and compares
independent antiderivatives at absolute tolerance 1e-52. Numerical examples
test formulas and mesh placement; they do not certify geometric heights.
"""

from bisect import bisect_right
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, factorial, isqrt, lcm, prod
from random import Random


def dec(value):
    value = F(value)
    return D(value.numerator) / D(value.denominator)


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p:limit+1:p] = b"\x00" * ((limit-p*p)//p+1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def chi5(n):
    return (0, 1, -1, -1, 1)[n % 5]


def split_primes(low, high):
    return [p for p in primes_through(high) if p >= low and chi5(p) == 1]


def green_test():
    # For the real primitive character mod 5, o=2, w=1/7. Changing c_F
    # adds an affine function reproduced by the chord, so test two choices.
    nodes = list(map(F, [6, 11, 18, 31, 39, 51, 74, 93, 122, 161]))
    with localcontext() as ctx:
        ctx.prec = 76
        weights = {}
        for p in primes_through(int(nodes[-1])):
            n = p
            while n <= nodes[-1]:
                weights[n] = D(p).ln() * dec(F(7 + chi5(n), 7*n))
                n *= p
        assert weights[25] == D(5).ln() / D(25)
        assert all(weight > 0 for weight in weights.values())

        def value(x, c):
            return (sum(weight*dec(x-n) for n, weight in weights.items() if x > n)
                    - dec(x)*dec(x).ln() + c*dec(x))

        def primitive(x, c):
            z = dec(x)
            return (sum(w*dec(x-n)**2/2 for n, w in weights.items() if x > n)
                    - z*z*(z.ln()/2 - D(1)/4) + c*z*z/2)

        def kernel_weight(a, b, left, right, t):
            low_end, high_start = min(right, t), max(left, t)
            val = F(0)
            if low_end > left:
                val += (b-t)*((low_end-a)**2-(left-a)**2)
            if right > high_start:
                val += (t-a)*((b-high_start)**2-(b-right)**2)
            return val / (2*(b-a))

        def background(a, b, left, right):
            # Each branch of W(t) is quadratic. Recover its coefficients
            # exactly, then integrate W(t)/t using just a decimal logarithm.
            cuts = sorted({a, left, right, b})
            total = D(0)
            for x, y in zip(cuts, cuts[1:]):
                step = (y-x)/2
                v0, vm, v1 = [kernel_weight(a, b, left, right, t)
                              for t in (x, x+step, y)]
                c2 = (v1-2*vm+v0)/(2*step**2)
                c1 = (vm-v0)/step-c2*(2*x+step)
                c0 = v0-c1*x-c2*x*x
                total += (dec(c2*(y*y-x*x)/2+c1*(y-x))
                          + dec(c0)*(dec(y)/dec(x)).ln())
            return total

        worst = D(0)
        positive_gaps = negative_gaps = cases = 0
        for c in (D(0), dec(F(11, 7))):
            for u in [F(6), F(9), F(11), F(23, 2), F(31, 2), F(18),
                      F(39, 2), F(31), F(74, 2), F(51), F(71), F(80)]:
                direct = primitive(2*u, c)-primitive(u, c)
                recovered = D(0)
                for a, b in zip(nodes, nodes[1:]):
                    left, right = max(a, u), min(b, 2*u)
                    if right <= left:
                        continue
                    ha, hb = value(a, c), value(b, c)
                    chord = (dec(right-left)*ha + (hb-ha) *
                             dec(((right-a)**2-(left-a)**2)/(2*(b-a))))
                    deficit = background(a, b, left, right)-sum(
                        w*dec(kernel_weight(a, b, left, right, F(n)))
                        for n, w in weights.items() if a < n < b)
                    positive_gaps += deficit > 0
                    negative_gaps += deficit < 0
                    recovered += chord+deficit
                worst = max(worst, abs(recovered-direct))
                cases += 1
        assert positive_gaps and negative_gaps and worst < D("1e-52")
    return cases, worst, positive_gaps, negative_gaps


def bootstrap_exponent(beta, theta, delta):
    return max(theta, beta-delta/2)


def mesh_test():
    cases = 0
    for beta in (F(3, 5), F(4, 5), F(99, 100), F(1)):
        for theta in (F(51, 100), F(59, 100)):
            for k in range(1, 71):
                delta = F(1, 4*k)
                sigma = bootstrap_exponent(beta, theta, delta)
                assert theta <= sigma < beta and beta-delta < sigma
                cases += 1
    for p in primes_through(401):
        roots = sum((t*t-t-1) % p == 0 for t in range(p))
        assert roots == 1 + chi5(p)  # includes the ramified prime 5
    splits = split_primes(2, 4200)
    max_gap = 0
    for y in range(64, 4097):
        p = splits[bisect_right(splits, y)]
        # 0 < p-y <= y^(3/4), tested with integers.
        assert 0 < (p-y)**4 <= y**3
        # p<=2y, so the mean value theorem gives p^4-y^4<=32y^(15/4).
        assert (p**4-y**4)**4 <= 32**4*y**15
        max_gap = max(max_gap, p-y)
    return cases, max_gap


def centered_moment(entries):
    if len(entries) == 1:
        return F(0)
    mu = F(sum(entries), len(entries))
    return sum((value-mu)**2 for value in entries)/(len(entries)**2-1)


def moment_test():
    rng = Random(190610)
    cases = carries = 0
    for ell in range(1, 5):
        for m in range(2, 7):
            dim = 5*(ell+m)*(ell+m-1)//2
            for pp in (F(3, 2), F(5, 3)):
                den = ceil(pp*pp*dim*dim*(ell+1)/m)+dim+1
                big_step, h = 3*den+den//5, den+den//3
                base = [den//3, 2*den-2, 3*den+den//2, 6*den-1, 9*den]
                A, B = (4*big_step+1)//den, (2*h+1)//den
                us = [(b+1)//den for b in base]
                assert len(set(us)) >= 2
                for b in base:
                    for eps in (0, 1, den//2, den-1):
                        diff = (b+eps+1)//den - (b+1)//den
                        assert diff in (0, 1)
                        carries += diff
                for a in range(1, m):
                    p, q = ell+a, m-a
                    s = F((ell-1)*A+(a-1)*B, 2)
                    alpha = F(ell*a, p*(p*p-1))
                    beta = F(ell*(ell**2-1)*A**2+a*(a*a-1)*B**2, 12*(p*p-1))
                    v = F(q*B*B, 12) if q > 1 else F(0)
                    plus, minus = [], []
                    for b, u in zip(base, us):
                        lam = ([4*big_step*(ell-1-j) for j in range(ell)]
                               + [-b-2*h*j for j in range(m)])
                        y = [0]
                        for x0, x1 in zip(lam, lam[1:]):
                            y.append(y[-1]-(x0-x1+1)//den)
                        plus.append(centered_moment(y[:p]))
                        minus.append(centered_moment(y[p:]))
                        assert plus[-1] == beta+alpha*(u+s)**2
                        assert minus[-1] == v
                    xp = [F(rng.randint(-40, 40), 9) for _ in base]
                    xm = [F(rng.randint(-40, 40), 11) for _ in base]
                    moments = [sum(u**j*x for u, x in zip(us, xp))
                               for j in range(3)]
                    direct = sum(t*x for t, x in zip(plus+minus, xp+xm))
                    reconstructed = (v*sum(xp+xm)+(beta+alpha*s*s-v)*moments[0]
                                     + 2*alpha*s*moments[1]+alpha*moments[2])
                    assert direct == reconstructed
                    cases += 1
    assert carries > 0
    return cases, carries


def slope_test():
    rng = Random(20261210)
    for _ in range(360):
        H, P = F(rng.randrange(8), 2), F(rng.randrange(12), 3)
        uppers, lower_examples, ranks, qs, t = [], [], [], [], []
        for _ in range(5):
            sizes = [rng.randint(1, 5) for _ in range(4)]
            slopes = sorted(F(rng.randrange(14), 4) for _ in sizes)
            slack = [F(rng.randrange(12), 3) for _ in sizes]+[F(0)]
            hh = [-P*sz+slack[j]-slack[j+1] for j, sz in enumerate(sizes)]
            for i in range(len(sizes)):
                assert sum(hh[i:]) >= -P*sum(sizes[i:])
            q, r = sum(v*k for v, k in zip(slopes, sizes)), sum(sizes)
            local = sum(-v*h-H*k*v*v/2 for v, h, k in zip(slopes, hh, sizes))
            upper = P*q-H*q*q/(2*r)
            assert local <= upper
            lower_examples.append(local-F(rng.randrange(8), 2))
            uppers.append(upper)
            ranks.append(r)
            qs.append(q)
            t.append(F(rng.randrange(8), 2))
        T, S0 = max(t), -sum(lower_examples)+F(rng.randrange(8), 2)
        assert -sum(a*b for a, b in zip(t, lower_examples)) <= (
            T*S0+sum((T-a)*U for a, U in zip(t, uppers)))
        assert sum(uppers) <= P*sum(qs)-H*sum(qs)**2/(2*sum(ranks))
    return 360


def projective_cut_test():
    # All degree-M supports evaluate as Boolean indicators in each residue
    # field. The multinomial bound is termwise in the squared coordinates.
    moduli = (2, 3, 5)
    M = lcm(2, *(p-1 for p in moduli))
    point_count = 0
    for n in (1, 2, 3):
        degree = (n+1)*M
        terms = {}
        for count in range(1, n+2):
            for indices in combinations(range(n+1), count):
                exp = [M if i in indices else 0 for i in range(n+1)]
                exp[indices[0]] = M*(n+2-count)
                assert sum(exp) == degree and tuple(exp) not in terms
                terms[tuple(exp)] = (-1)**(count-1)
                coeff = factorial(degree//2)//prod(factorial(k//2) for k in exp)
                assert all(k % 2 == 0 for k in exp) and coeff >= 1
        for p in moduli:
            for point in product(range(p), repeat=n+1):
                if next((z for z in point if z), 0) != 1:
                    continue  # unique first-nonzero-normalized representative
                value = sum(c*prod(pow(z, k, p) for z, k in zip(point, exp))
                            for exp, c in terms.items())
                assert value % p == 1
                point_count += 1
    return point_count


if __name__ == "__main__":
    count, error, pos, neg = green_test()
    print(f"Green / direct ramp integral: {count} windows; max error {error:.2E}; "
          f"signed partial/full gap terms {pos} positive, {neg} negative.")
    count, gap = mesh_test()
    samples = split_primes(100, 200)
    print(f"Exponent comparisons: {count}; split-prime tests at y=64..4096; "
          f"maximum forward prime distance {gap}. Plot primes: {samples}")
    count, carries = moment_test()
    print(f"Exact stage moment comparisons: {count} across five places each; "
          f"{carries} observed unit carries.")
    print(f"Exact signed slope / Hodge-index algebra examples: {slope_test()}.")
    print(f"Boolean-support projective cuts: {projective_cut_test()} distinct "
          "projective points over F2, F3, F5; homogeneous multinomial bounds exact.")
