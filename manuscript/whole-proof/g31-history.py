"""Check the six-point interpolation example in g31-history.md using exact arithmetic.

The default run is offline. --check-pins also verifies the cited public source
files in memory, without executing them or modifying anything on disk.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
from math import comb
from urllib.request import urlopen


SAGE = "sagemath/sage/{}/src/sage/coding/guruswami_sudan/interpolation.py"
PINS = (
    (SAGE.format("f76401fc1aecfe54c5a8942a455a49e878c333d4"),
     "615b63e4a115521454936e29efa02374a31aa7780eb5b89be3b8b3609e1f06b0"),
    (SAGE.format("74b03027bc770db3b9a60d181682c08bd41a1f55"),
     "7054e754303462db45a843bcf62bb3d08227720c828d1504ebf4c60a63d17510"),
    (SAGE.format("f0ae571d17e685258c1de89c2a29953f4d8fb302"),
     "b84d46bb9fb3ca08f5050bfaf7b5732b7624527c179f5ce027639c67d6810eb5"),
    ("jrh13/hol-light/305e7a305387926c2e5f4f4e7fe68cda6a456e55/100/e_is_transcendental.ml",
     "518a0e19e7d8af893a389b2c0854d1d67a9fdaab6c7cd0b0d416d3347da8f013"),
)

# SageMath 7.2, interpolation.py lines 255–261. Keys are powers of x and y.
POINTS = ((0, 5), (1, 1), (2, 4), (3, 6), (4, 3), (5, 3))
Q = {
    (5, 0): 4, (4, 1): -4, (2, 3): -2, (1, 4): -1,
    (4, 0): 3, (2, 2): -4, (0, 4): 5, (3, 0): -1,
    (2, 1): 1, (1, 2): 5, (0, 3): -5, (1, 1): 3,
    (0, 2): -2, (1, 0): 1, (0, 1): -4, (0, 0): 1,
}


def require(ok, description):
    if not ok:
        raise ValueError(description)


def certificate():
    n, ell, weight, h = len(POINTS), 4, 1, 3
    require(n == len({x % 11 for x, _ in POINTS}) == 6, "point abscissas")
    expected = {
        1: (6, 6, Fraction(16, 5)),
        2: (20, 18, Fraction(14, 5)),
        3: (35, 36, Fraction(46, 15)),
    }
    for s in (1, 2, 3):
        monomials = {(a, b) for b in range(ell + 1)
                     for a in range(s * h - weight * b)}
        rows = n * s * (s + 1) // 2
        cost = Fraction(n * (s + 1), 2 * (ell + 1)) + Fraction(weight * ell, 2 * s)
        require((len(monomials), rows, cost) == expected[s], f"dimension and cost at {s}")
        require((cost < h) == (len(monomials) > rows) == (s == 2), f"example at {s}")
        print(f"s={s}  monomials={len(monomials)}  constraints={rows}  cost={cost}")
        if s == 2:
            require(Q.keys() <= monomials and Q[5, 0] % 11 != 0, "nonzero admissible Q")
    # Coefficients of 1, X, Y in Q(u+X,v+Y) over F_11.
    checked = 0
    for u, v in POINTS:
        for i, j in ((0, 0), (1, 0), (0, 1)):
            value = sum(c * comb(a, i) * comb(b, j) * u**(a-i) * v**(b-j)
                        for (a, b), c in Q.items() if i <= a and j <= b)
            require(value % 11 == 0, f"at {(u, v)} order {(i, j)}")
            checked += 1
    require(checked == 18, "number of vanishing constraints")
    print("18/18 vanishing constraints satisfied on the supplied polynomial")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-pins", action="store_true")
    if parser.parse_args().check_pins:
        for path, digest in PINS:
            with urlopen("https://raw.githubusercontent.com/" + path, timeout=30) as source:
                require(sha256(source.read()).hexdigest() == digest, path)
            print("SHA-256 verified", path)
    certificate()
