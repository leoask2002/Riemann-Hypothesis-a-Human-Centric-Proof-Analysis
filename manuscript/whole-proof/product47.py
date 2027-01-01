"""Exact checks on the product examples. Run with assertions enabled."""
from fractions import Fraction


def val(p, x):
    assert x
    i = 0
    while x % p == 0:
        i += 1
        x //= p
    return i


def cofactor(n):
    # Delete the last row and column of the multi-cycle Laplacian.
    a = [[0] * n for _ in range(n)]
    for i in range(n):
        j = (i+1) % n
        a[i][i] += 3
        a[j][j] += 3
        a[i][j] -= 3
        a[j][i] -= 3
    d = 1
    for k in range(n-1):
        pivot = a[k][k]
        assert pivot > 0
        for i in range(k+1,n-1):
            for j in range(k+1,n-1):
                a[i][j], r = divmod(a[i][j]*pivot-a[i][k]*a[k][j], d)
                assert r == 0
        d = pivot
    return d


def test():
    for n in range(2,41):
        x = 2**n
        factors = (x-2, 2*x, x, x)
        prod = (x-2)*2*x**3
        chi = 4*(1-x//2)
        assert prod == -2*chi*2**(3*n-1)
        assert sum(val(2,t) for t in factors) == val(2,prod) == 3*n+2
    for n in range(1,41):
        x = 3**(n-1)
        chi = 3*(1-2*x)
        # Unit factors omitted only in the valuation.
        assert val(3,4*x-2) == 0 and val(3,chi) == 1
        assert val(3,(4*x-2)*(15*x)**2)-val(3,-2*chi) == 2*n-1
    for n in range(7):
        m = 2**n
        k = cofactor(m)
        assert k == m*3**(m-1)
        assert val(2,k) == n
        summed = sum(Fraction(2,m//(i & -i)//2) for i in range(1,m))
        assert summed == val(2,k*m) == 2*n
    # At zeta-1 for a primitive p^j-th root, the cyclotomic part
    # vanishes. Check its first unit coefficient after translating by 1.
    from math import comb
    for p in (2,3,5,7):
        for j in range(1,4):
            step = p**(j-1)
            e = (p-1)*step
            c = [sum(comb(i*step,k) for i in range(p)) for k in range(e+1)]
            c[0] += p*p
            assert c[-1] == 1 and all(x%p == 0 for x in c[:-1])
            assert val(p,p*p) == 2 > Fraction(e,e)
    print("79 branched levels, 7 Laplacian cofactors and 12 threshold tests passed")


if __name__ == '__main__':
    if not __debug__:
        raise ValueError("Enable assertions")
    test()
