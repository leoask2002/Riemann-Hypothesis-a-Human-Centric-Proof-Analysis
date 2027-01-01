"""Enumerate finite dyadic extensions, cocycles, and local primitives for dual43.md."""
from itertools import product
from collections import Counter

bits = (0, 1)
G = list(product(bits, repeat=3))


def check(h, u, v, mode, a=0, b=0):
    # Normal form x^i r^j t^k, r^2=x^u, tr=x^v rt. e=4 and precision 1.
    def mul(g, w):
        i, j, k = g
        l, n, q = w
        return ((i+l+u*j*n+v*k*n) % 2, j ^ n, k ^ q)

    assert all(mul(mul(g,w),z)==mul(g,mul(w,z)) for g,w,z in product(G, repeat=3))
    M = 32*(h & -h)
    R, T = (-1)**h, pow(17, -h, M)
    scalar = {(i,j,k): R**j * T**k % M for i,j,k in G}
    assert all(scalar[mul(g,w)] == scalar[g]*scalar[w] % M for g,w in product(G, repeat=2))
    if mode == "full":
        assert u == v == 0
        marks = [[(0,j,k) for j,k in product(bits, repeat=2)],
                 [((a*j+b*k)%2,j,k) for j,k in product(bits, repeat=2)]]
    elif mode == "principal":
        marks = [[(0,0,0), (0,0,1)], [(0,0,0), (b,0,1)]]
    else:
        assert mode == "no-sign"
        G0 = [g for g in G if g[1] == 0]
        marks = [[(0,0,0), (0,0,1)], [(0,0,0), (b,0,1)]]
    group = G0 if mode == "no-sign" else G
    assert all(mul(g,w) in D for D in marks for g,w in product(D, repeat=2))

    def boundaries(D):
        return Counter(tuple((scalar[g]-1)*y % M for g in D) for y in range(M))
    loc = [boundaries(D) for D in marks]
    cob = boundaries(group)
    witnesses, classes, kernel = 0, set(), set()
    # The relations x^2=t^2=1 force the following ranges.
    for zx, zr, zt in product((0, M//2), range(M) if group is G else [0],
                              [y for y in range(M) if (1+T)*y%M == 0]):
        z = {(i,j,k): (i*zx+j*zr+R**j*k*zt)%M for i,j,k in group}
        if any((z[mul(g,w)] - z[g] - scalar[g]*z[w])%M for g,w in product(group, repeat=2)):
            continue
        n = cob[tuple(2*z[g] % M for g in group)]
        for D, counts in zip(marks, loc):
            n *= counts[tuple(z[g] for g in D)]
        if not n:
            continue
        witnesses += n
        rep = min(tuple((z[g]+d)%M for g,d in zip(group, c)) for c in cob)
        classes.add(rep)
        if zx == 0:
            kernel.add(rep)
    factor = M
    for D, counts in zip(marks, loc):
        factor *= counts[(0,)*len(D)]
    assert witnesses == len(classes)*factor
    assert len(kernel) == (2 if mode == "principal" else 1)
    assert len(classes) in {"no-sign": {2}, "principal": {2,4}, "full": {1,2}}[mode]
    return len(classes)


if __name__ == "__main__":
    report = Counter()
    for h in (1,2,3,4):
        for a,b in product(bits, repeat=2):
            report["full",check(h,0,0,"full",a,b)] += 1
        for u,v,b in product(bits, repeat=3):
            report["principal",check(h,u,v,"principal",0,b)] += 1
        for b in bits:
            report["no-sign",check(h,0,0,"no-sign",0,b)] += 1
    assert (check(2,0,0,"full"), check(2,0,0,"full",1,0)) == (2,1)
    print("Dyadic finite models by local case and strict order", sorted(report.items()))
