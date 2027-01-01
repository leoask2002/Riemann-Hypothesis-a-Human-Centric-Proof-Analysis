"""Arithmetic checks for volume41.md. Polynomial examples test the analytic step only."""
from fractions import Fraction
from itertools import product
from math import ceil, e, exp, factorial, lgamma, log, sqrt
from random import Random


def determinant(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    d = Fraction(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[pivot], a[j] = a[j], a[pivot]
            d = -d
        d *= a[j][j]
        for i in range(j+1, len(a)):
            z = a[i][j]/a[j][j]
            if z:
                for k in range(j+1, len(a)):
                    a[i][k] -= z*a[j][k]
    return d


def check_jets(rng, t, lam):
    # Integer Taylor coefficients. A redundant first column forces a choice of minor.
    n, s = 3*t, t*(t+1)//2
    while True:
        co = [[0]+[rng.randint(-2, 2) for j in range(t+1)] for i in range(t+1)]
        deriv = [[factorial(i)*x for x in row] for i, row in enumerate(co)]
        delta = determinant([row[1:] for row in deriv])
        if delta:
            break
    jets = [deriv[0]] + [
        [x + Fraction(y, 7) for x, y in zip(deriv[i], deriv[i-1])]
        for i in range(1,t+1)]
    assert any(Fraction(x).denominator > 1 for row in jets for x in row)
    assert determinant([row[1:] for row in jets]) == delta and abs(delta) >= 1
    if t == 3:
        for c in product(range(-1, 2), repeat=t+2):
            for row, d in zip(jets, deriv):
                x = sum(a*b for a,b in zip(c, row))
                assert x == sum(a*b for a,b in zip(c, d))
                if x:
                    break
    # Each z^i exp(-a |z|^2/2) has supremum (i/(a e))^(i/2) for i>0.
    a = n*lam**2
    R = sqrt(t/(2*a))
    M = max(sum(abs(z)*((i/(a*e))**(i/2) if i else 1)
                for i, z in enumerate(col)) for col in zip(*co))
    for col in zip(*co):
        energy = sum((z*R**i)**2 for i,z in enumerate(col))
        assert energy <= M*M*exp(a*R*R)*(1+1e-12)
    logfac = sum(lgamma(i+1) for i in range(t+1))
    rhs = (t+1)*(log(M)+a*R*R/2)-s*log(R)+logfac
    assert log(abs(delta.numerator)) <= rhs + 1e-9 and delta.denominator == 1
    line = 2*log(M)/t+0.5*log(6*e)+logfac/s
    assert -log(lam) <= line + 1e-10
    assert 2*t*t > (t+1)**2
    assert logfac/s <= log((t+1)/2)
    assert line < 2*log(M)/t+log(t)+log(3*e)/2
    assert abs(rhs/s-(line+log(lam))) <= 1e-10
    # Compare with a common radius above or below the minimizer.
    for factor in (0.5, 0.9, 1.01, 2):
        assert (t+1)*a*R**2*(factor**2-1)/2 > s*log(factor)


def check_levels():
    count = 0
    for g, h, c1, c3 in product(range(1,61), (0, 0.2, 1, 30, 1e5), (0, 0.01, 1, 25), (0, 0.3, 30)):
        Y = 2+g+h
        phi = h/2+c1*g
        U = phi+c3*g*log(2+g+phi)
        A = 0.5+c1+c3*(1+log(1+c1))
        K = ceil(sqrt((1+2*U)/3))
        t = 3*K*K
        assert K >= 1 and 1+2*U <= t <= 8*(1+2*U)
        assert 0 <= U <= A*Y*log(Y)
        bound = 2*U/t + 0.5*log(6*e)+log(t)
        constant = 1 + 0.5*log(6*e) + log(8*(1+2*A))
        assert bound <= log(Y)+log(log(Y))+constant
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    rng = Random(4189)
    count = 0
    for k, lam in product((1,2,3), (0.125, 0.5, 1, 3, 10)):
        check_jets(rng, 3*k*k, lam)
        count += 1
    assert determinant([[1,0],[Fraction(1,2),Fraction(1,2)]]) == Fraction(1,2)
    print(count, "jet examples,", check_levels(), "level choices passed")
