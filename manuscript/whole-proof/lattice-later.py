"""Run with Python 3. Finite checks of the frame and determinant comparisons."""
from fractions import Fraction as F
from math import log1p, sqrt
from random import Random

rng = Random(3120)
tol = 1e-11


def mean(xs):
    return sum(xs) / F(len(xs))


def root(a, e, eta):
    b = min(1, a + sqrt(e * a * (1-a)/(1-e)))
    return (2*b + eta + sqrt(eta**2 + 4*eta*b*(1-b))) / (2*(1+eta))


def bound(v, H, e, eta, k, deficit=0):
    if v + H == 0:
        return 0
    a = deficit + (1-deficit) * v/(H+v)
    return min(H, (v+H)*root(a, e, eta)/k - v)


def layers(xs, z, L):
    data = sorted(xs, reverse=True)
    ends = sorted({F(0), L, *(z-x for x in xs if z-L < x < z)})
    integral = F(0)
    for t, u in zip(ends, ends[1:]):
        cut = z - (t+u)/2
        keep = sum(x >= cut for x in data)
        assert all(x < cut for x in data[keep:])
        integral += (u-t)*(len(xs)-keep)/len(xs)
    assert integral == mean([min(L, max(z-x, 0)) for x in xs])
    return integral


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def test_frame():
    # Full sources with coordinate isometries selecting the initial columns.
    D = rng.randrange(2, 7)
    d = rng.randrange(1, D+1)
    blocks, keep, xs = [], [], []
    for _ in range(rng.randrange(1, 5)):
        width = rng.randrange(1, D+1)
        n = rng.randrange(1, width+1)
        keep.append(n)
        block = []
        for j in rng.sample(range(D), width):
            col = [F(0)]*D
            col[j] = F(rng.randrange(9, 12), 10)
            if rng.randrange(2):
                col[(j+1) % D] = F(1, 10)
            block.append(col)
        blocks.append(block)
        xs += [F(rng.randrange(-6, 7)) for _ in range(n)]
    active = [b[:n] for b, n in zip(blocks, keep)]
    cols = sum(active, [])
    ys = [max([F(-9)] + [x for x, c in zip(xs, cols) if c[i]]) for i in range(d)]
    z, s = max(xs), mean(xs)
    v, H = z-s, max(s-min(ys), F(0))
    L = v+H
    assert layers(xs, z, L) <= v
    assert layers(xs, s, H)*(H+v) <= v*H
    assert layers(ys, z, L) >= z-mean(ys)
    for matrices in (active, blocks):
        allcols = sum(matrices, [])
        R = len(allcols)
        delta = 1-F(len(xs), R)
        T = sum(dot(c, c) for c in allcols)
        e = sum((dot(c, f)-int(i == j))**2 for b in matrices
                for i, c in enumerate(b) for j, f in enumerate(b))/R
        eta = sum(dot(c, f)**2 for c in allcols for f in allcols)*D/T**2-1
        assert 0 <= e <= F(1,4) and eta >= 0
        assert e-(T/R-1)**2 <= (T/R)**2*e/(1-e)
        for cut in set(xs + ys):
            lost = [i for i in range(d) if ys[i] < cut]
            tr_low = sum(c[i]**2 for i in lost for c in allcols)
            tr_bad = T-sum(dot(c, c) for c, x in zip(cols, xs) if x >= cut)
            q = F(len(lost), D)
            eps = 1-F(sum(x >= cut for x in xs), R)
            assert tr_low <= tr_bad
            assert (tr_low/T-q)**2 <= eta*q*(1-q)
            assert (tr_bad/T-eps)**2 <= e*eps*(1-eps)/(1-e)
            assert q <= root(eps, e, eta)+tol
        assert s-mean(ys) <= bound(v, H, e, eta, F(d,D), delta)+tol


for _ in range(350):
    test_frame()
count = 0
for e in map(F, (0, '1/1000', '1/16', '1/4')):
    for eta in map(F, (0, '1/200', '1/20', '3/2')):
        assert all(root(F(j, 100), e, eta) <= root(F(j+1, 100), e, eta)+tol
                   for j in range(100))
        for k in map(F, ('1/4', '9/10', 1)):
            for v in map(F, (0, '1/100', 1, 10, 500)):
                for H in map(F, (0, '1/10', 1, 20, 900)):
                    loss = bound(v, H, e, eta, k)
                    first = 2*H*v/(H+v) if H+v else 0
                    simple = (first+(eta+sqrt(e/(1-e)))*H)/k
                    old = ((4*v*log1p(H/v) if v else 0)+(eta+4*sqrt(e))*H)/k
                    assert -tol <= loss <= simple+tol and simple <= old+tol
                    if e == eta == 0 and k == 1:
                        assert abs(loss) < tol
                    count += 1
for _ in range(500):
    n, j, M, U, b, X, index, pi = (rng.randrange(1, 100) for _ in range(8))
    d = n+j
    C = 2*X**2*b**2 + b
    lhs = n*(M-pi+U) + 2*index + j*C + d*(b+U-M)
    assert lhs == (n+d)*U + 2*index + d*b + j*(C-M) - n*pi

# Two lattices in dimension two require one factor p on opposite axes.
# Each separately costs one, but the intersection needs determinant divisible by p^2.
for p in (2, 3, 5, 7):
    assert all((a*d-b*c) % (p*p) == 0 for a in (0, p) for b in (0, p)
               for c in (0, p) for d in (0, p))
    assert 1*p < p*p
# Independently minimizing the two factors can break product cancellation.
pairs = [(3, -3), (-3, 3)]
assert sum(map(min, zip(*pairs))) < min(map(sum, pairs)) == 0
# A uniform word mean would fail even for a coordinate identity frame.
assert mean([F(1), F(0)]) > mean([F(1), F(0), F(0)])
print(f"350 double frame checks, {count} scalar comparisons, 500 determinant identities and negative controls passed.")
