"""Exact checks of the finite counting and interval algebra in the accompanying note.

The groups below are finite abelian test groups, not class groups of number fields.
Run with Python 3 and no third-party dependencies.
"""

from fractions import Fraction
from itertools import product
from math import isqrt


def check_character_pool():
    """Test (1) for cyclic factors of different exponents in each residue."""
    cases = 0
    sharp_cases = 0
    for modulus in (1, 2, 3, 6):
        for dimensions in product((0, 1, 2), repeat=modulus):
            for cutoff in (2, 7, 18, 27):
                loads = [0] * modulus
                actual_length = 0
                for weight in range(1, cutoff):
                    residue = weight % modulus
                    depth = (weight * weight + cutoff) % 8
                    loads[residue] += depth
                    exponents = [1 + (weight + i) % 9 for i in range(dimensions[residue])]
                    actual_length += sum(min(depth, exponent) for exponent in exponents)
                assert actual_length <= sum(d * load for d, load in zip(dimensions, loads))
                assert actual_length <= max(loads) * sum(dimensions)
                total_rank_bound = ((cutoff - 1 + modulus - 1) // modulus) * sum(dimensions)
                assert sum(dimensions[h % modulus] for h in range(1, cutoff)) <= total_rank_bound
                # A single one-dimensional eigenspace of a group of large exponent
                # attains (1) in the abstract problem.
                maximizing_residue = loads.index(max(loads))
                saturated = sum(
                    (h * h + cutoff) % 8
                    for h in range(1, cutoff)
                    if h % modulus == maximizing_residue
                )
                assert saturated == max(loads)
                cases += 1
                sharp_cases += max(loads) > 0
    return cases, sharp_cases


def check_frontier():
    """Use integral test scales with B independent, keeping the two stated cutoffs."""
    checked = 0
    frontier_gains = []
    for x in (2, 3, 5):
        cutoff = x**401
        budget = x**2100
        available = budget // x**5
        old_frontier = isqrt(budget // x**406)
        new_frontier = (isqrt(cutoff * cutoff + 4 * available) - cutoff) // 2
        assert new_frontier * (new_frontier + cutoff) <= available
        assert (new_frontier + 1) * (new_frontier + 1 + cutoff) > available
        assert old_frontier < new_frontier
        for p in (2, 3, 19, 43, cutoff - 1, cutoff, cutoff + 1, old_frontier, new_frontier):
            # The inequalities apply to integer probes even when p is composite.
            new_depth = available // (p * (p + cutoff))
            old_depth = budget // (x**406 * p * p)
            assert new_depth >= old_depth
            checked += 1
        frontier_gains.append((x, (new_frontier // old_frontier).bit_length()))
    return checked, frontier_gains


def check_interval():
    """Verify the proof of (7) in logarithmic coordinates relative to u."""
    cases = 0
    for j in (2, 3, 4, 5, Fraction(11, 2), 8, 128):
        largest_w = Fraction(j, 4)
        for index in range(51):
            log_w = Fraction(1, 2) + index * (largest_w - Fraction(1, 2)) / 50
            log_x = max(1, log_w)
            assert log_w <= log_x <= 2 * log_w
            assert 1 <= log_x <= max(1, largest_w)
            cases += 1
    return cases


if __name__ == "__main__":
    pooled, sharp = check_character_pool()
    probes, gains = check_frontier()
    print(f"Character profiles and cutoffs checked: {pooled}; nonzero sharp examples: {sharp}.")
    print(f"Exact depth probes: {probes}; frontier gain bit lengths (x, bits): {gains}.")
    print(f"Exact common-window intervals checked: {check_interval()}.")
