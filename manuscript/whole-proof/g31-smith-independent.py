"""Exact finite tests of the G31 map c -> W_c for integer frames M = B.

Run with Python 3.10+ and no dependencies. The coefficient ring for each
test is Z[w], w^2 = p, at the prime (w). Pairs store a+b*w. No residue
truncation or floating point is used. The expanded matrix is computed
before the prediction, by multiplying linear forms one factor at a time.
"""

from itertools import combinations
from math import comb, inf
from random import Random


ZERO = (0, 0)
ONE = (1, 0)


def mul(x, y, p):
    a, b = x
    c, d = y
    return a*c + p*b*d, a*d + b*c


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def vp(a, p):
    if not a:
        return inf
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def val(x, p):
    # The two summands have different parity of finite valuation.
    return min(2 * vp(x[0], p), 1 + 2 * vp(x[1], p))


def compositions(q, n):
    if n == 1:
        yield (q,)
    else:
        for i in range(q+1):
            for tail in compositions(q-i, n-1):
                yield (i,) + tail


def power(linear, q, p):
    """Repeated multiplication in Z[w][X_0,...,X_m]."""
    terms = {(0,) * len(linear): ONE}
    for _ in range(q):
        nxt = {}
        for alpha, c in terms.items():
            for i, a in enumerate(linear):
                if a == ZERO:
                    continue
                key = alpha[:i] + (alpha[i]+1,) + alpha[i+1:]
                x, y = mul(a, c, p)
                z, t = nxt.get(key, ZERO)
                nxt[key] = (x+z, y+t)
        terms = nxt
    return terms


def coefficients(B, q, p):
    n = len(B)
    forms = [[(x, 0) if i == 0 else (0, x) for i, x in enumerate(col)]
             for col in zip(*B)]
    powers = [power(form, q, p) for form in forms]
    matrix = []
    for alpha in compositions(q, n):
        u = [poly.get(alpha, ZERO) for poly in powers]
        for b in range(n):
            matrix.append([sub(mul(forms[c][b], u[0], p), mul(forms[0][b], u[c], p))
                           for c in range(1, n)])
    if len(matrix) != n * comb(q+n-1, n-1):
        raise ArithmeticError("incomplete monomial basis")
    return matrix


def smith(A, p):
    """Fraction-free DVR pivoting. The active matrix is A / D.

    Choose pi of minimum valuation in A. All ratios A[i,j] / pi
    lie in the DVR, so the row and column eliminations are integral.
    The remaining entries are (pi*A[i,j] - A[i,c]*A[r,j]) / (pi*D).
    Only the valuation of the common denominator is needed.
    """
    ans, shift = [], 0
    while A and A[0]:
        v, r, c = min((val(x, p), i, j) for i, row in enumerate(A)
                      for j, x in enumerate(row))
        if v == inf:
            return ans + [inf] * len(A[0])
        if v - shift < (ans[-1] if ans else 0):
            raise ArithmeticError("nonintegral or unordered pivot")
        ans.append(v - shift)
        if len(A[0]) == 1:
            break
        pivot = A[r][c]
        keep = [j for j in range(len(A[0])) if j != c]
        A = [[sub(mul(pivot, row[j], p), mul(row[c], A[r][j], p))
              for j in keep] for i, row in enumerate(A) if i != r]
        shift += v
    return ans


def minor_check(A, p, result):
    """Independent enumeration of every 1- and 2-minor for two columns."""
    lo = min(val(x, p) for row in A for x in row)
    hi = min(val(sub(mul(a, d, p), mul(b, c, p)), p)
             for (a, b), (c, d) in combinations(A, 2))
    if [lo, hi] != [result[0], sum(result)]:
        raise ArithmeticError(("determinantal ideals", lo, hi, result))
    return 2 * len(A) + comb(len(A), 2)


def det(B):
    if len(B) == 1:
        return B[0][0]
    return sum((-1)**j * a * det([r[:j] + r[j+1:] for r in B[1:]])
               for j, a in enumerate(B[0]))


def dense_frame(p, top, rng):
    entries = [i for i in range(-2*p, 2*p+1) if i]
    while True:
        B = [top] + [[rng.choice(entries) for _ in top] for _ in top[1:]]
        if det(B) % p:
            return B


def cases():
    rng = Random(3101)
    for p, d, m in [(5, 1, 1), (5, 1, 2), (5, 1, 3), (5, 1, 4),
                    (5, 2, 2), (5, 2, 3), (7, 1, 3), (11, 1, 2)]:
        for t in range(m+1):
            # Nonzero multiples of p exercise lifts beyond residue calculations.
            tail = [i+1 if i < t else (-1)**i * p for i in range(m)]
            rng.shuffle(tail)
            yield p, d, dense_frame(p, [p if t else -2] + tail, rng)
        yield p, d, dense_frame(p, [-1] + list(range(1, m+1)), rng)
    # Zero top-left entry with a mixture of zero, nonunit and unit entries.
    yield 5, 1, dense_frame(5, [0, 2, 0, -3, 25], rng)
    yield 5, 2, dense_frame(5, [0, -1, 2, 0], rng)
    yield 5, 2, [[0, 1, 0], [1, 0, 0], [0, 0, 1]]
    yield 5, 2, [[1, 0, 0], [0, 1, 0], [0, 0, 1]]


def run():
    count = minors = rows = 0
    for p, d, B in cases():
        m, q = len(B)-1, p**d
        if not det(B) % p or any((pow(x, q, p)-x) % p for row in B for x in row):
            raise ValueError("inadmissible input")
        A = coefficients(B, q, p)
        result = smith(A, p)
        if m == 2:
            minors += minor_check(A, p, result)
        unit = bool(B[0][0] % p)
        t = sum(x % p != 0 for x in B[0][1:])
        expected = [1] * m if unit else [1] + [2*d+2]*(t-1) + [q+1]*(m-t)
        if result != expected:
            raise ArithmeticError((p, d, B, expected, result))
        mode = "odd" if d%2 else "algebra only"
        print(f"{mode} p={p} d={d} m={m} B00={B[0][0]} t={t} rows={len(A)} orders={result}")
        count += 1
        rows += len(A)
    print(f"PASS {count} frames, {rows} rows, {minors} individual minors for m=2")


if __name__ == "__main__":
    run()
