"""Check the two quartic local factorizations and enumerate all 3,780 coordinates."""

from collections import Counter
from fractions import Fraction


SEEDS = ((2, 5, 0), (3, 5, 35), (4, 0, 21), (5, 5, 7))
PURE = (25, 6, -9, -1, 1)
MIXED = (1611, 84, 143, -1, 1)


def value(polynomial, x):
    return sum(a * x**i for i, a in enumerate(polynomial))


def local_check(polynomial, prime, factors):
    product = [1]
    for root, multiplicity in factors:
        for _ in range(multiplicity):
            updated = [0] * (len(product) + 1)
            for i, coefficient in enumerate(product):
                updated[i] -= root * coefficient
                updated[i + 1] += coefficient
            product = updated
        if multiplicity > 1:
            assert value(polynomial, root) % (prime**2) != 0
    assert [x % prime for x in product] == [x % prime for x in polynomial]


def count():
    zero_misses = Counter()
    three_misses = Counter()
    adjoint_counts = Counter()
    for u in range(6):
        for v in range(0, 10, 2):
            for w in range(42):
                for k in range(3):
                    nonzero_cubic = (k + u + w) % 3 != 0
                    target = 0 if nonzero_cubic else 3
                    possible = {70, 140} if target == 0 else {0}
                    matched = any(
                        (140*k + 175*a*u + 21*b*v + 85*c*w) % 210 in possible
                        for a, b, c in SEEDS
                    )
                    adjoint_counts[target, matched] += 1
                    if matched:
                        continue
                    sign = u % 2 == 1 or w % 2 == 1
                    pure = k != 0
                    mixed = (k - w) % 3 != 0
                    if target == 0:
                        zero_misses[sign, pure, mixed] += 1
                    else:
                        three_misses[sign, not pure, not mixed] += 1
    return adjoint_counts, zero_misses, three_misses


if __name__ == "__main__":
    local_check(PURE, 11, ((1, 2), (5, 2)))
    local_check(PURE, 19, ((6, 1), (11, 3)))
    local_check(MIXED, 11, ((7, 2), (10, 2)))
    local_check(MIXED, 19, ((4, 1), (18, 3)))
    local_check(MIXED, 43, ((5, 1), (13, 3)))
    assert all(value(MIXED, i) % 5 != 0 for i in range(5))
    assert pow(5, 6, 19) == 7 and pow(3, 25, 43) == 5

    adj, zero, three = count()
    assert adj == {(0, True): 2240, (0, False): 280,
                   (3, True): 700, (3, False): 560}
    assert zero == {(True, False, True): 140, (True, True, False): 70,
                    (True, True, True): 70}
    assert three == {(True, False, False): 140, (True, False, True): 140,
                     (True, True, False): 210, (False, True, False): 70}
    all_b = sum(adj.values())
    full = adj[0, True] + adj[0, False] + adj[3, True]
    density = (full + Fraction(350, 4)) / all_b
    assert Fraction(full, all_b) == Fraction(23, 27)
    assert density == Fraction(7, 8)
    print("Prior adjoint counts:", adj)
    print("New zero classes (negative sign, pure nontrivial, mixed nontrivial):", zero)
    print("Three misses (negative sign, pure trivial, mixed trivial):", three)
    print("Whole coordinates:", full, "/", all_b, "=", Fraction(full, all_b))
    print("Two-packet lower density, using only available sign flips:", density)
