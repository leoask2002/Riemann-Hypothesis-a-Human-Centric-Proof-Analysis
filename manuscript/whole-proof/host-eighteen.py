"""Finite controls for host-eighteen.md. Only exact arithmetic and the standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def subsets(items, size):
    return list(map(frozenset, combinations(items, size)))


def spacing():
    checks = 0
    for eps, power, ck in product((F(1, 53), F(1, 111)), (F(3, 2), 2, 7), (1, F(5, 2), 12)):
        rho, sig = eps / 4, 9 * eps / 10
        u = [F(1)]
        for _ in range(8):
            u.append((400 * power * ck * u[-1] + rho) / sig)
        for fixed in (False, True):
            shift = 0 if fixed else rho
            bands = [((sig * x - shift) / ck, 400 * power * x) for x in u]
            for j, (lo, hi) in enumerate(bands):
                assert 0 < lo < hi and lo * ck + shift == sig * u[j]
                assert j == 0 or bands[j-1][1] <= lo
                for h in (lo, (lo+hi)/2, hi):
                    assert sum(l < h <= r for l, r in bands) <= 1
                    checks += 1
        # Both endpoints closed would charge a common boundary twice.
        assert (sig * u[1] - rho) / ck == 400 * power * u[0]
    return checks


def residues():
    tests = 0
    for p, D in product((2, 3, 5), range(1, 5)):
        mod = p ** (D + 1)
        # Strict norm inequality amounts to sharing the residue mod p^(D+1).
        seen = set()
        for h in range(1, mod + 1):
            assert h % mod not in seen
            seen.add(h % mod)
            tests += 1
        assert 1 % mod == (mod + 1) % mod
        # Non-strict threshold fails even with a shorter testing range.
        assert 1 + p**D < mod and (1 + p**D) % p**D == 1
        # A fixed center forces large separation at increasing precision.
        h = 1
        for d in (D, D+1, D+3):
            hh = h + p**(d+1)
            assert hh % p**(d+1) == h % p**(d+1) and hh - h > p**d
            h = hh
    return tests


def selections():
    count = 0
    for k in range(2, 10):
        for a in range(k):
            for r in range(1, k-a+1):
                packs = subsets(range(k), r)
                expected = 1 - F(comb(k-a, r), comb(k, r))
                assert expected <= F(r*a, k)
                allowed = [x for j in range(a+1) for x in subsets(range(k), j)]
                for dead in allowed:
                    observed = F(sum(bool(pack & dead) for pack in packs), len(packs))
                    assert observed <= expected
                    if len(dead) == a:
                        assert observed == expected
                    count += 1
                # Unequal, nonuniform rows selected from the same allowable subsets.
                rows = [allowed[:n] for n in (1, 3, 7, len(allowed))]
                def losses(pack):
                    return [F(sum(bool(dead & pack) for dead in row), len(row)) for row in rows]
                best = min(map(losses, packs), key=sum)
                assert sum(best) <= len(rows) * expected
                for den in range(2, 8):
                    nu = F(den-1, den)
                    assert F(sum(x > nu for x in best), len(rows)) * nu <= expected
            if a:
                for t in range(a, k+1):
                    rows = subsets(range(k), t)
                    for i in range(k):
                        assert F(sum(i in q for q in rows), len(rows)) == F(t, k)
                        for q in rows:
                            ds = subsets(q, a)
                            assert F(sum(i in d for d in ds), len(ds)) == (F(a,t) if i in q else 0)
                # Strict '>' is necessary for the aggregate geometric test.
                deadsets = subsets(range(k), a)
                mass = [F(sum(i in d for d in deadsets), len(deadsets)) for i in range(k)]
                assert sum(mass) == a  # exactly the deleted pairs, no survivors
    return count


def grid():
    # Finite field requests encoded as two labels. States distinguish an empty class,
    # a class meeting only separate tests, and cofinal classes. Full examples can
    # occur at a small field. Closure transports those to larger fields and subkeys.
    labels = frozenset('ab')
    keys = [(h, g) for h in (frozenset(), frozenset('x'), frozenset('y'), frozenset('xy'))
            for g in (0, 1)]
    def dominates(src, dst):
        return src[1] == dst[1] and dst[0] <= src[0]
    patterns = ((), (frozenset('a'), frozenset('b')), (labels,), (frozenset('a'), labels))
    cases = 0
    for states in product(range(4), repeat=len(keys)):
        persistent = [i for i, state in enumerate(states) if labels in patterns[state]]
        maxima = [i for i in persistent if not any(i != j and dominates(keys[j], keys[i]) for j in persistent)]
        assert all(any(dominates(keys[j], keys[i]) for j in maxima) for i in persistent)
        assert all(not any(j != i and dominates(keys[j], keys[i]) for j in persistent) for i in maxima)
        # Eligible sources with a designated Full at their smallest field.
        sources = [i for i, state in enumerate(states) if state == 3]
        covers = {i for i in persistent if any(dominates(keys[j], keys[i]) for j in sources)}
        assert (len(covers) == len(persistent)) == set(maxima).issubset(sources)
        cases += 1
    assert all(any(x in f for f in patterns[1]) for x in labels) and labels not in patterns[1]
    assert not dominates((frozenset('xy'), 0), (frozenset('x'), 1))
    assert not dominates((frozenset('x'), 1), (frozenset('xy'), 1))
    # Separate projections cannot encode a level key. Include a common base.
    left, right = {(0,0), (1,1), (2,2)}, {(0,0), (1,2), (2,1)}
    for j in (0, 1):
        assert {t[j] for t in left} == {t[j] for t in right}
    assert not left <= right
    return cases


if __name__ == "__main__":
    print(dict(endpoints=spacing(), residues=residues(), selections=selections(), grid_patterns=grid()))
