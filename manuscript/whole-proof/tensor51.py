"""Finite model check on ordered one-coordinate updates, including every prefix."""
from itertools import permutations, product
from math import factorial, prod


def check(entries, factors, order):
    # Model the intersection value by a product. No division by entries or values.
    original = prod(entries)
    current = list(entries)
    chosen = set()
    for j in order:
        assert j not in chosen and current[j] == entries[j]
        old = prod(current)
        current[j] *= factors[j]
        chosen.add(j)
        assert prod(current) == factors[j] * old
        assert prod(current) == prod(factors[i] for i in chosen) * original
    assert prod(current) == prod(factors) * original


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    count = 0
    for n in range(5):
        signed = [(-1)**j * (j + 2) for j in range(n)]
        with_zero = [0 if j == 0 else x for j, x in enumerate(signed)]
        for order in permutations(range(n)):
            for factors in product(range(1, 6), repeat=n):
                check(signed, factors, order)
                check(with_zero, factors, order)
                count += 1
    assert count == sum(5**n * factorial(n) for n in range(5)) == 15806
    # The caller rewrites m - 1 + 1 as m in the naturals.
    assert [m for m in range(6) if max(m - 1, 0) + 1 != m] == [0]
    print(count, 'ordered multiplier tests, each on signed and zero-entry models')
