"""Finite algebra and arithmetic checks for G08. No claims of Galois realization."""
from itertools import product
from math import isqrt


def valuation(n, p):
    assert n > 0
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def check_kernels():
    # V=Zp + Z/p^b, L=(Zp if free else 0) + Z/p^a.
    # lambda(x,y)=(p*x if free, c*x+u*y).  J=ker(lambda).
    # Reduce x modulo p^(a+r) when free=0, as p^(a+r) Zp is in p^r J.
    total = 0
    for p, a, b, r, free in product((2, 3), range(3), range(4), range(1, 4), (False, True)):
        P, Q, N = p**a, p**b, p**r
        for c, u in product(range(P), repeat=2):
            if u * Q % P:
                continue
            mod = 1 if free else P*N
            Jbar = [(x,y) for x in range(mod) for y in range(Q) if (c*x+u*y) % P == 0]
            NJbar = {(N*x % mod, N*y % Q) for x,y in Jbar}
            image = {u*y % P for y in range(Q) if N*y % Q == 0}
            # |V/NV| = |J/NJ| * |lambda(V[N])| * N^rank(image lambda).
            assert (N*min(Q,N))*len(NJbar) == len(Jbar)*len(image)*N**free
            total += 1
    return total


def check_indices():
    # Test the odd-prime local sum with all tame indices and small wild exponents.
    total = 0
    for p in range(3, 100, 2):
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        for m, a in product(range(1, p), range(3)):
            if (p-1) % m:
                continue
            index = m*p**a
            f = (p-1)//m
            s = 0
            for H in range(1, 501):
                if H % f == 0:
                    s += 1+a+valuation(H, p)
                assert s*(p-1)**2 <= H*index*p
                assert not s or p <= 1+H*index
                total += 1
    # 5^degree is a local cyclotomic value at 2. Verify its valuation bound.
    for degree, H in product(range(1, 25), range(1, 101)):
        assert valuation(5**(degree*H)-1, 2) == 2+valuation(degree, 2)+valuation(H, 2)
        assert sum(2+valuation(degree,2)+valuation(h,2) for h in range(1,H+1)) <= 3*degree*H
        total += 1
    return total


if __name__ == '__main__':
    print(check_kernels(), "kernel tests")
    print(check_indices(), "local cost tests")
