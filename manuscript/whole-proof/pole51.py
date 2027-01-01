"""Exact tests on the finite geometry of landau_nearest. Coordinates are rational."""
from fractions import Fraction as Q
from itertools import combinations, product

# Write a pole as (horizontal distance to sigma, height relative to Im rho_1).
# sigma = 2, theta = 1/2, Im rho_1 = 2, rho_1.re = 1.
D, eps = Q(3, 2), Q(1, 4)
seed = (Q(1), Q(0))


def sq(p, y):
    return p[0] ** 2 + (y - p[1]) ** 2


def nearest(F, y):
    d = min(sq(p, y) for p in F)
    return [p for p in F if sq(p, y) == d]


def ties(F):
    out = set()
    for p, q in combinations(F, 2):
        if p[1] == q[1]:
            assert sq(p, 0) != sq(q, 0)
            continue
        y = (sq(p, 0) - sq(q, 0)) / (2 * (p[1] - q[1]))
        assert sq(p, y) == sq(q, y)
        if abs(y) < eps and p in nearest(F, y):
            out.add(y)
    return out


def check(Z):
    assert seed in Z and all(x > 0 and x*x + (2+b)**2 >= D**2 for x, b in Z)
    F = [p for p in Z if sq(p, 0) <= (D + eps)**2]
    m = len({b for _, b in F})
    bad = ties(F)
    assert len(bad) <= m - 1
    step = eps / m
    midpoints = [-eps + (2*j + 1)*step for j in range(m)]
    safe = [y for y in midpoints if all(abs(y-t) >= step for t in bad)]
    assert safe
    for y in safe:
        a, = nearest(Z, y)
        assert a in F
        U = sq(a, y)
        assert U <= (D - eps - step)**2
        V = min([D**2] + [sq(b, y) for b in F if b != a])
        assert U < V and [p for p in Z if sq(p, y) < V] == [a]
        gap = eps + step
        for b in F:
            if a == b:
                continue
            lower = (2*step*abs(a[1]-b[1]) if a[1] != b[1]
                     else abs(a[0]**2 - b[0]**2))
            assert sq(b, y) - U >= lower > 0
            gap = min(gap, lower / (2*D))
        # Certify sqrt(V) >= sqrt(U) + gap without floating point operations.
        left = V - U - gap**2
        assert left >= 0 and left**2 >= 4*U*gap**2
    return len(bad), len(safe), len(F)


def main():
    others = [(Q(x, 16), Q(b, 8)) for x, b in product((16, 17, 28), (-2, -1, 0, 1, 2))
              if (x, b) != (16, 0)]
    counts = [0]*5
    for size in range(5):
        for extra in combinations(others, size):
            t, k, n = check([seed, *extra])
            counts[0] += 1
            counts[1] += k
            counts[2] += int(n < size + 1)
            counts[3] += int(t > 0)
            counts[4] += int(t > 1)
    print('Sets, safe midpoints, clipped sets, sets with ties, sets with multiple ties', counts)
    for n in range(1, 33):
        Z = [(Q(1), Q(j, 4*n)) for j in range(n)]
        assert check(Z)[0] == n-1
        assert ties(Z) == {Q(2*j+1, 8*n) for j in range(n-1)}
    # Three minima at one height. The point on the central line wins on neither side.
    triple = [seed, (Q(99, 101), Q(-20, 101)), (Q(99, 101), Q(20, 101))]
    assert ties(triple) == {0} and len(nearest(triple, 0)) == 3
    assert check(triple)[0] == 1
    # A nonminimal pair can tie at the seed height.
    spare = [seed, (Q(1), Q(-1, 8)), (Q(1), Q(1, 8))]
    assert sq(spare[1], 0) == sq(spare[2], 0) and nearest(spare, 0) == [seed]
    print('32 sharp families, a triple tie and a nonminimal tie passed')


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    main()
