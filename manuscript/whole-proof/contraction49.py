"""Check the contraction expansion in ramified rings and powers in two actual frames."""
from math import comb
from random import Random


def ring_checks():
    # A = (Z/p²)[w]/(w²-p), stored as (constant, w coefficient).
    rng = Random(203027)
    checked = 0
    for p in (2, 3, 5, 7):
        n = p*p
        zero, one, w = (0, 0), (1, 0), (0, 1)

        def plus(x, y):
            return ((x[0]+y[0]) % n, (x[1]+y[1]) % n)

        def neg(x):
            return (-x[0] % n, -x[1] % n)

        def mul(x, y):
            a, b = x
            c, d = y
            return ((a*c+p*b*d) % n, (a*d+b*c) % n)

        def power(x, q):
            result = one
            for _ in range(q):
                result = mul(result, x)
            return result

        def inverse(x):
            a, b = x
            norm_inv = pow(a*a-p*b*b, -1, n)
            return (a*norm_inv % n, -b*norm_inv % n)

        def dot(x, y):
            return plus(mul(x[0], y[0]), mul(x[1], y[1]))

        def draw():
            return rng.randrange(n), rng.randrange(n)

        # Verify ideal membership by enumerating multiples, including zero divisors.
        elts = {(a, b) for a in range(n) for b in range(n)}
        ideals = [{mul(power(w, k), x) for x in elts} for k in range(5)]
        assert [len(s) for s in ideals] == [p**(4-k) for k in range(5)]
        pp = mul(w, w)
        assert pp == (p, 0)

        for q in (1, p, p*p):
            for case in range(128):
                # M has invertible reduction, alternating between two pivot positions.
                # Cases 0 and 1 test the sharp orders when v0 = 0 and v0 = w.
                if case < 2:
                    M = ((one, zero), (zero, one))
                    T = ((zero, neg(one)), (zero, zero))
                    u, v = (one, zero), (zero if case == 0 else w, one)
                else:
                    a, b = draw(), draw()
                    d = plus(one, mul(w, draw()))
                    M = ((plus(one, mul(a, b)), a), (mul(b, d), d))
                    if case % 2:
                        M = M[::-1]
                    T = ((draw(), draw()), (draw(), draw()))
                    u, v = (draw(), mul(w, draw())), (mul(w, draw()), draw())
                B = [[plus(power(x, q), neg(mul(pp, t))) for x, t in zip(row, ts)]
                     for row, ts in zip(M, T)]
                (a, b), (c, d) = B
                inv = inverse(plus(mul(a, d), neg(mul(b, c))))
                N = [[mul(inv, x) for x in row] for row in ((d, neg(b)), (neg(c), a))]
                assert [[dot(row, col) for col in zip(*N)] for row in B] == [[one, zero], [zero, one]]
                assert u[1] in ideals[1] and v[0] in ideals[1]
                Nv = [dot(row, v) for row in N]
                H = dot([power(dot(u, col), q) for col in zip(*M)], Nv)
                diagonal = dot([power(x, q) for x in u], v)
                correction = mul(pp, mul(power(u[0], q), dot(T[0], Nv)))
                assert H in ideals[1]
                assert plus(H, neg(plus(diagonal, correction))) in ideals[3]
                if case == 0:
                    assert H == neg(pp) and H not in ideals[3]
                if case == 1:
                    assert H == plus(w, neg(pp)) and H not in ideals[2]
                checked += 1
    return checked


def order(a, p):
    """w-order of a nonzero integer in Z[w], w²=p."""
    assert a
    v = 0
    while a % p == 0:
        v += 2
        a //= p
    return v


def frame_checks():
    # Direct integral expansion of ((wH)+F Z₁)^r-(wH)^r in dimension two.
    # F=(cX₀+wX₁)^q-cX₀^q. The index identifies the X₁ exponent, hence
    # the parity of w. In F^j the coefficient of X₁^k has w^k factored out.
    checked = 0
    for p, q in [(5, 5), (5, 25), (7, 7)]:
        for c in (0, p):
            F = {k: comb(q, k)*c**(q-k)-(c if k == 0 else 0) for k in range(q+1)}
            F = {k: a for k, a in F.items() if a}
            powers = {0: 1}
            terms = []
            for j in range(1, p*p+1):
                row = {}
                for i, x in powers.items():
                    for k, y in F.items():
                        row[i+k] = row.get(i+k, 0) + x*y
                powers = row
                terms.append([(k, a) for k, a in row.items() if a])
            for r in range(1, p*p+1):
                # Z₁ exponent j separates the rows. Z₀ contributes w^(r-j).
                actual = min(r-j+k+order(comb(r, j)*a, p)
                             for j in range(1, r+1) for k, a in terms[j-1])
                assert actual == r+(1 if c else q-1)+order(r, p)
                checked += 1
    return checked


def boundaries():
    # Small-prime failures of the strict-minimum step with H=1.
    # p=2, w²=2. First E=w, then E=w² (a tie).
    assert min(order(2, 2), 1+order(2, 2)) == 2 < 3
    assert order((1+2)**2-1, 2) == 6 > 4
    # p=3 and i²=-1. E=iw, w²=3 gives E²=-3. In the cube
    # the coefficient of E cancels and the constant term is -9.
    assert comb(3, 1)+comb(3, 3)*(-3) == 0
    assert order(comb(3, 2)*(-3), 3) == 4 > 3


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    print("Contractions modulo w³:", ring_checks())
    print("Powered differences, all coefficients:", frame_checks())
    boundaries()
    print("Small-prime boundary checks: 3")
