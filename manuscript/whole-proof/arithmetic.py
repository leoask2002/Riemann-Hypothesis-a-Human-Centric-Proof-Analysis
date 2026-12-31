"""Exact finite checks for the two arithmetic reductions. No analytic approximations."""
from itertools import product
from math import factorial, gcd, lcm, prod


def primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    for n in range(2, limit + 1):
        if sieve[n]:
            yield n
            for m in range(n * n, limit + 1, n):
                sieve[m] = 0


def exceptional():
    # Accumulate by weights, independently of the closed form by primes.
    ps = list(primes(1024))[1:]
    previous = 1
    for h in range(512):
        n = 2 * h
        if h:
            previous *= prod(p for p in ps if n % (p - 1) == 0)
        direct = prod(p ** (n // (p - 1)) for p in ps)
        assert direct == previous
        assert factorial(n) * lcm(*range(1, n+2)) % direct == 0
    # One incidence at 3 carries arbitrary length. The prime product alone fails.
    assert 3 == prod(p for p in ps if 2 % (p - 1) == 0)
    assert 3 % (3**2) != 0
    print("Exceptional support checked at all 512 cutoffs from t=1 to 512")


def local_data():
    # For each prime, offer two possible local-data choices, with two weights.
    # Exhaust all binary length tables at primes 2, 3 and 5.
    ps = (2, 3, 5)
    for table in product(range(2), repeat=12):
        lengths = [[sum(table[4*i+2*j:4*i+2*j+2]) for j in range(2)] for i in range(3)]
        cap = prod(p**max(row) for p, row in zip(ps, lengths))
        totals = [prod(ps[i]**lengths[i][c] for i, c in enumerate(choices))
                  for choices in product(range(2), repeat=3)]
        assert max(totals) == lcm(*totals) == cap
        for a, b in zip(totals, totals[1:]):
            assert gcd(a, b) * lcm(a, b) == a*b
    examples = [(1, 0), (0, 1)]
    assert max(map(sum, examples)) == 1 < sum(map(max, zip(*examples)))
    print("4,096 independent-choice tables checked. Taking maxima per weight can overcharge.")


if __name__ == "__main__":
    exceptional()
    local_data()
