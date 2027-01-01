"""Exact checks for the primitive correction in analysis32.md. Python 3.9+."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm, prod


def polynomial():
    # (3.3) at five points suffices for a polynomial of degree at most four.
    a = list(map(Q, ("11.1859355312082048", "19.073344004352",
                     "11.67618784", "4.7568", "1")))
    assert min(a) > 0
    for x in map(Q, ("0", "1/2", "-1/2", "1", "-1")):
        s, t, u = 0, Q(1), x
        for value in a:
            s += value * t
            t, u = u, 2*x*u - t
        assert s == 8 * (x + Q(".9126"))**2 * (x + Q(".2766"))**2


def powers(y, q):
    count, term = 0, 1
    while term*q <= y:
        count, term = count+1, term*q
    return count + y/(term*(q-1))


def separate(y, p, coeff):
    # Linear term from L'/L minus the finite ramp, per log p.
    r = len(coeff)
    linear = y * sum(c * p**(r-i) for i, c in enumerate(coeff, 1))/(p**r - 1)
    v, pk, ramp = 1, p, Q(0)
    while pk <= y:
        ramp += coeff[(v-1) % r] * (y/pk - 1)
        v, pk = v+1, pk*p
    return linear - ramp


def run():
    polynomial()
    logs = {p: {pow(g,i,p): i for i in range(p-1)}
            for p, g in ((3, 2), (5, 2), (7, 3))}
    assert all(len(row) == p-1 for p, row in logs.items())
    # Cosines of the rational turns occurring at primes dividing the modulus.
    cosine = dict(zip(map(Q, ("0","1/2","1/3","2/3","1/4","3/4","1/6","5/6")),
                      map(Q, ("1","-1","-1/2","-1/2","0","0","1/2","1/2"))))
    families = places = checks = 0
    seen = set()
    for size in range(1, len(logs)+1):
        for ps in combinations(logs, size):
            for exps in product(*(range(1,p-1) for p in ps)):
                # Nontrivial on each factor, hence primitive for this squarefree N.
                turns = {p: Q(e,p-1) for p,e in zip(ps,exps)}
                order = lcm(*(a.denominator for a in turns.values()))
                w = Q(1,3*order+1)
                families += 1
                for p in ps:
                    places += 1
                    chars = []
                    for j in range(order):
                        if (j*turns[p]) % 1 == 0:
                            value = sum(j*turns[q]*logs[q][p % q] for q in ps if q != p)
                            chars.append((value % 1, w if j else Q(1)))
                    h = len(chars)
                    d = lcm(*(v.denominator for v, _ in chars))
                    assert h * turns[p].denominator == order and h % d == 0
                    seen.add((h,d))
                    coeff = [sum(a*cosine[(v*j) % 1] for v,a in chars)
                             for j in range(1,d+1)]
                    assert min(coeff) >= 1-w and max(coeff) < Q(4,3)
                    for y in [Q(1), Q(29,3)] + [p**i + Q(e,3)
                            for i in range(1,8) for e in (-1,0,1)]:
                        direct = separate(y, p, coeff)
                        closed = (1-w)*powers(y,p) + w*h*powers(y,p**d)
                        assert direct == closed and direct > 0
                        a = Q(5, 3)
                        # Difference at two scales must restore the positive local sum.
                        restored = Q(0)
                        v, pk = 1, p
                        while pk <= a*y:
                            t = y/pk
                            kernel = max(t-1/a, 0) - max(t-1, 0)
                            assert 0 <= kernel <= 1 - 1/a
                            restored += coeff[(v-1) % d] * kernel
                            v, pk = v+1, pk*p
                        assert direct - separate(a*y, p, coeff)/a == restored
                        checks += 1
    assert families == prod(p-1 for p in logs)-1
    assert (2,2) in seen and (3,3) in seen
    # The induced nonprincipal quadratic character modulo 5 alone at p=3.
    assert separate(Q(3),3,[-1,1]) == -Q(3,4)
    assert separate(Q(9),3,[-1,1]) == -Q(1,4)
    print(f"{families} primitive targets, {places} local comparisons, {checks} scales")
    print("Distinct (subgroup size, image order)", sorted(seen))
    print("Polynomial and signed controls passed")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    run()
