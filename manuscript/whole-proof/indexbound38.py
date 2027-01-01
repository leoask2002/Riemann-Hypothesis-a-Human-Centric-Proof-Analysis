"""Finite checks of the index, norm threshold and discrete spectral cutoff."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled.")


def index(q, rank):
    assert q > 1 and rank >= 1
    return (q**rank - 1) // (q - 1)


def line(p, v):
    pivot = next(a for a in v if a % p)
    return tuple(a * pow(pivot, -1, p) % p for a in v)


def check_lines():
    lines = 0
    pairs = 0
    for p in (2, 3, 5, 7):
        for m in range(1, 7):
            counts = Counter(line(p, v) for v in product(range(p), repeat=m) if any(v))
            assert len(counts) == index(p, m)
            assert set(counts.values()) == {p - 1}
            lines += len(counts)
        # For a=[[a,b],[c,d]] the inverse first column is proportional to (d,-c).
        # a' a^{-1} fixes [1,0] iff c' d - d' c vanishes.
        if p <= 5:
            group = [(a,b,c,d) for a,b,c,d in product(range(p), repeat=4)
                     if (a*d - b*c) % p]
            images = [line(p, (d,-c)) for a,b,c,d in group]
            assert len(set(images)) == index(p, 2)
            for i, (_,_,c,d) in enumerate(group):
                for j, (_,_,e,f) in enumerate(group):
                    assert (images[i] == images[j]) == ((e*d - f*c) % p == 0)
                    pairs += 1
    return lines, pairs


def ratio(q, n, m):
    return F(index(q, m), index(q, n))


def ceil_log(q, x):
    exponent = 0
    while q**exponent < x:
        exponent += 1
    return exponent


def check_norm(q, n):
    bounds = [F(0), F(1, 100), F(1), F(17, 4), F(10**8)]
    for j in range(1, 6):
        for target in (q**j, ratio(q, n, n+j)):
            k = F(2, 5)*target - 1
            if k >= 0:
                bounds.append(k)
    for k in bounds:
        c = F(5, 2)*(1+k)
        m = n + ceil_log(q, c)
        assert ratio(q, n, m) > q**(m-n) >= c
        exact = n + 1
        while q**exact <= 1 + (q**n - 1)*c:
            exact += 1
        assert exact <= m
        assert ratio(q, n, exact-1) <= c < ratio(q, n, exact)
        if c == ratio(q, n, exact-1):
            assert 1 - (1+k)/c == F(3, 5)
    return len(bounds)


def last_bad(q, n, x, y):
    """Return n as sentinel if no rank > n hits the closed interval."""
    a = F(16, 25)
    b = 1-x
    d = b*b - a*(b*b+y*y)
    if d < 0:
        return n
    m = n
    while True:
        v = a*ratio(q, n, m+1) - b
        if v > 0 and v*v > d:  # past the upper root
            break
        m += 1
    if m == n:
        return n
    t = ratio(q, n, m)
    return m if a*t*t - 2*b*t + b*b+y*y <= 0 else n


def fails(t, x, y):
    return (1+(x-1)/t)**2 + (y/t)**2 <= F(9, 25)


def check_spectrum(q, n):
    cases = [(F(i, 3), F(j, 3)) for i in range(-50, 9) for j in range(-6, 7)]
    for j in range(1, 6):
        t = ratio(q, n, n+j)
        cases += [(1-t, F(0)), (1-t, F(3, 5)*t)]
        for slope in (F(2, 5), F(8, 5)):
            x = 1 - slope*t
            assert fails(t, x, F(0)) and (1+(x-1)/t)**2 == F(9, 25)
            cases += [(x+e, F(0)) for e in (0, F(1, 100), -F(1, 100))]
        # Tangency at this exact level, discriminant zero.
        tangent = (1-F(16, 25)*t, F(12, 25)*t)
        assert last_bad(q, n, *tangent) == n+j
        cases.append(tangent)
    for x, y in cases:
        # Independent direct test through the first t exceeding 5(1+|x|+|y|).
        m = n
        brute = n
        while True:
            m += 1
            t = ratio(q, n, m)
            if fails(t, x, y):
                brute = m
            if t > 5*(1+abs(x)+abs(y)):
                break
        assert last_bad(q, n, x, y) == brute < m
    if q >= 3:
        x = 1-ratio(q, n, n+2)
        assert [fails(ratio(q, n, n+j), x, F(0)) for j in (1,2,3)] == [False, True, False]
    return len(cases)


if __name__ == "__main__":
    lines, pairs = check_lines()
    settings = list(product((2, 3, 4, 5, 7, 9, 25, 81), (6, 8, 10, 12)))
    print(lines, "lines and", pairs, "ordered matrix pairs")
    print(sum(check_norm(q, n) for q, n in settings), "norm bounds")
    print(sum(check_spectrum(q, n) for q, n in settings), "spectral cases")
