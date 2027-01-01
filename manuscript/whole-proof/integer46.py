"""Run with python -B integer46.py. No third-party dependencies."""
from itertools import product
from math import comb, prod


def factors(n):
    assert n > 0
    r = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            r[i] = r.get(i, 0) + 1
            n //= i
        i = i+1 if i == 2 else i+2
    if n > 1:
        r[n] = 1
    return r


def historical():
    # X^24 - 4 as a + b X modulo X^2 + t X + 4.
    # The determinant on the quadratic algebra is the resultant.
    entries = []
    for t in range(-4, 5):
        a, b = 1, 0
        for _ in range(24):
            a, b = -4*b, a-t*b
        a -= 4
        r = a*(a-t*b)+4*b*b
        # Second evaluation by Newton sums of the two roots.
        s, u = 2, -t
        for _ in range(2, 25):
            s, u = u, -t*u-4*s
        assert r == 4**24 - 4*u + 16 and r != 0
        entries.append((t, max(factors(abs(r)))))
    assert max(q for t,q in entries) == 8394593
    print("Quadratic coefficient and largest prime", entries)
    # Euler products at N = d = 1 with k = 4 and M = 5*11.
    J = prod(p**4 - 1 for p in (5,11))
    assert factors(J)[13] == factors(J)[61] == 1
    print("Fixed Euler numerator", J, factors(J))


def quotient():
    # U = C7 x C7, A = C3 x C2. Coordinates are truncated logarithms
    # X,Y of generators and a right-hand character projector for A.
    q = 7
    basis = {(i, j, a, b) for i, j, a, b in product(range(4), range(4), range(3), range(2))
             if i+j < 4}
    assert len(basis) == 60

    def mul(r,s):
        i,j,a,b = r
        k,l,c,d = s
        if i+j+k+l>=4 or (a,b) != ((c+k)%3,(d+l)%2):
            return None
        return i+k, j+l, c, d

    # Saturate the span of the excluded projectors on both sides.
    killed = {(0,0,a,1) for a in range(3)}
    while True:
        extra = {v for x in killed for y in basis for v in (mul(x,y),mul(y,x))
                 if v is not None}
        if extra <= killed:
            break
        killed |= extra
    keep = basis - killed
    assert keep == {(i,0,a,0) for i in range(4) for a in range(3)}
    assert (0,2,0,0) in killed  # trivial weight at each end is insufficient
    assert mul((0,1,0,1), (0,1,0,0)) == (0,2,0,0)

    def expand(s,t):
        # exp(sX+tY) times the identity in the quotient
        inv = [1,1,4,6]  # inverse factorials in F7
        return {(i,j,a,b): pow(s,i,q)*pow(t,j,q)*inv[i]*inv[j] % q
                for i,j,a,b in keep}

    U = list(product(range(q),repeat=2))
    images = {tuple(sorted(expand(*u).items())) for u in U}
    assert len(images) == q
    products = 0
    for s,t in U:
        for v,w in U:
            r = dict.fromkeys(keep,0)
            for x,c in expand(s,t).items():
                for y,d in expand(v,w).items():
                    z = mul(x,y)
                    if z is not None:
                        r[z] = (r[z] + c*d) % q
            assert r == expand(s+v,t+w)
            products += 1
    print("Algebra dimensions, image size, products", len(basis),len(keep),len(images),products)


def jacobi():
    # Free degree-three brackets [i,[j,k]], skew in j,k. Verify the
    # dimension directly by expanding in associative degree-three words.
    for r in range(1, 8):
        pivots = {}
        for i,j,k in product(range(r), repeat=3):
            if j >= k:
                continue
            row = {}
            for w,c in [((i,j,k),1),((i,k,j),-1),((j,k,i),-1),((k,j,i),1)]:
                row[w] = (row.get(w,0)+c)%7
            row = {w:c for w,c in row.items() if c}
            while row:
                p = min(row)
                if p not in pivots:
                    pivots[p] = {w:(c * pow(row[p],-1,7))%7 for w,c in row.items()}
                    break
                a = row[p]
                for w,c in pivots[p].items():
                    row[w] = (row.get(w,0)-a*c)%7
                    if not row[w]:
                        del row[w]
        assert len(pivots) == r*comb(r,2)-comb(r,3) == (r**3-r)//3
    print("Triple bracket ranks verified for generator counts 1 to 7")


if __name__ == "__main__":
    historical()
    quotient()
    jacobi()
