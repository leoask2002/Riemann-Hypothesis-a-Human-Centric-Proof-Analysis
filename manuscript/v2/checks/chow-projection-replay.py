"""Exact examples for the Chow weight and the low-height product-rank criterion."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, prod
from random import Random


def multiply_polynomials(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j * entry * determinant(
        [row[:j] + row[j+1:] for row in rows[1:]]
    ) for j, entry in enumerate(rows[0]))


def order_from_samples(values):
    # Newton interpolation on 0,1,... . Keep all coefficients in Q.
    coefficients = [Q(0)] * len(values)
    basis = [Q(1)]
    for k in range(len(values)):
        for j, term in enumerate(basis):
            coefficients[j] += Q(values[0], factorial(k)) * term
        basis = multiply_polynomials(basis, [-k, 1])
        values = [b-a for a, b in zip(values, values[1:])]
    return next((i for i, a in enumerate(coefficients) if a), None)


def hypersurface_test(dim, degree, cheap, multiplicity, rng):
    # The generic test hypersurface is x0^mu * x_k^(d-mu) + x1^d.
    n = dim + 2
    for attempt in range(12):
        base = [[rng.randint(-3, 3) if j < cheap else 0 for j in range(n)]
                for i in range(n-1)]
        moving = [[rng.randint(-3, 3) for j in range(n)] for i in range(n-1)]
        values = []
        for t in range((dim+1)*degree+1):
            matrix = [[a+t*b for a, b in zip(r, s)] for r, s in zip(base, moving)]
            point = [(-1)**j * determinant([r[:j]+r[j+1:] for r in matrix]) for j in range(n)]
            values.append(point[0]**multiplicity * point[cheap]**(degree-multiplicity) + point[1]**degree)
        order = order_from_samples(values)
        expected = (n-cheap-1)*degree + multiplicity
        if order == expected:
            gs = [degree if j < cheap-1 else (degree-multiplicity if j == cheap-1 else 0)
                  for j in range(dim+1)]
            assert order == (dim+1)*degree - sum(gs)
            return
        assert order is None or order > expected, (order, expected)
    raise AssertionError("Twelve specializations failed to attain the generic order")


def flag_data(gaps, cut, k):
    n = len(gaps)+1
    d = n*(n-1)//2
    roots = [(sum(gaps[a:b]), b-a, int(a <= cut < b)) for a in range(n) for b in range(a+1, n)]
    delta = factorial(d) * prod(Q(h, length) for h, length, across in roots)
    relative = [Q(1)]
    for h, length, across in roots:
        if across:
            relative = multiply_polynomials(relative, [1, -Q(k, h)])
    charge = 1-sum(c / (j+1) for j, c in enumerate(relative))
    # Independent mixed finite differences of the exact dimension polynomial.
    def dimension(x, y):
        return prod(Q(length+x*h+y*(h-k*across), length) for h, length, across in roots)
    dimensions = {(x,y): dimension(x,y) for x in range(d+1) for y in range(d+1-x)}
    mixed = [sum((-1)**(d-x-y)*comb(d-j,x)*comb(j,y)*dimensions[x,y]
                 for x in range(d-j+1) for y in range(j+1)) for j in range(d+1)]
    assert mixed[0] == delta and all(g.denominator == 1 for g in mixed)
    assert charge == 1 - sum(mixed)/((d+1)*delta)
    assert 0 <= charge <= min(1, Q(k,2)*sum(Q(across,h) for h,length,across in roots))
    return delta, mixed, charge


def rank_and_horizontal_tests():
    cases = 0
    for dim, q, degree in product(range(1,7), (1,3,9,27), (1,2,5)):
        cap = comb(q+dim, dim)
        alpha = Q(dim, q+dim)
        # Linear systems on the degree-d Veronese of P^D cutting off a
        # fixed hyperplane k times: the residual system is O(d-k).
        for k in range(degree+1):
            residual = degree-k
            top_ratio = Q(residual**dim, degree**dim)
            section_rank = comb(q*residual+dim, dim)
            R = Q(section_rank, cap*degree**dim)
            assert 1-top_ratio <= (1-R)/(1-alpha)
            cases += 1
        # Projection to the first m+1 coordinates, followed by a Veronese.
        for m in range(dim):
            R = Q(comb(q*degree+m, m), cap*degree**dim)
            assert R <= alpha and 1 <= (1-R)/(1-alpha)
            cases += 1
    # Product with P^1: general fibre sees the full system, but a divisor
    # pulled back from the base has positive charge even on the total image.
    for fdim, a, k in product(range(1,8), range(1,8), range(8)):
        if k > a:
            continue
        D = fdim + 1
        mixed = [(D-j)*a + j*(a-k) for j in range(D+1)]
        assert 1-Q(sum(mixed), (D+1)*mixed[0]) == Q(k,2*a)
    return cases


if __name__ == "__main__":
    rng = Random(19772000)
    surface_cases = 0
    for dim, degree in product((1,2,3), (2,3,5)):
        for cheap in range(2,dim+2):
            for mu in range(degree+1):
                hypersurface_test(dim, degree, cheap, mu, rng)
                surface_cases += 1
    flag_cases = 0
    for gaps in ((1,), (2,3), (1,3,2), (3,2,1,4), (2,4,2,1)):
        for cut, gap in enumerate(gaps):
            for k in range(gap+1):
                flag_data(gaps,cut,k)
                flag_cases += 1
    delta, degrees, charge = flag_data((2,3),0,1)
    assert (delta,degrees,charge) == (90,[90,69,51,36],Q(19,60))
    print("Hypersurface pencil orders:", surface_cases)
    print("Flag systems checked by Weyl dimensions:", flag_cases)
    print("Three-dimensional flag: degree", int(delta), "mixed degrees", [int(v) for v in degrees], "charge", charge)
    print("Finite-rank tests:", rank_and_horizontal_tests())
    for q in range(126, 1025):
        a = q
        z = Q(63, q+4)
        rank = (q*(a-1)+1)*(q*a+1)*(q*(2*a-1)+2)//2
        ratio = Q(rank, 6*a**3*comb(q+3,3))
        assert ratio >= 1-Q(3,2*a)-Q(6,q) >= 1-z
    print("Positive-dimensional flag base: finite product-rank test passed at 899 lengths.")
    # Scaling the third coordinate column of the full plane's Chow determinant.
    plane_orders = []
    for t in range(4):
        plane_orders.append(determinant([[1,0,t],[0,1,t],[1,1,3*t]]))
    assert order_from_samples(plane_orders) == 1
    print("Projection counterexample: degrees [1, 1, 0], charge 1/3.")
