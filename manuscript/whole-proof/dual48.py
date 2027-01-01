"""Finite checks for dual48.md, separate from the geometric deductions."""
from itertools import combinations, product
from math import gcd, prod

P = 29
LABELS = range(1,7)


def mul(x,y,m):
    return tuple(u*v % m for u,v in zip(x,y,strict=True))


def seven_root(r):
    """Unique lift of 16 modulo P to a seventh root modulo P**r."""
    x, m = 16, P
    for _ in range(1,r):
        lifts = [y for y in range(x,m*P,m) if pow(y,7,m*P)==1]
        x, = lifts
        m *= P
    assert pow(x,7,m)==1 and x%P!=1
    return x


def val(x):
    assert x != 0
    n = 0
    while x % P == 0:
        x //= P
        n += 1
    return n


def check(n):
    # Work one level beyond the subgroup giving the base field.
    m, q = P**n, P**(n+1)
    root = seven_root(n+1)
    assert len({pow(root,i,P) for i in range(7)})==7
    assert sum(pow(root,i,q) for i in range(7))%q==0
    # Evaluate the projectors at all six eigenvalues. Over Z/q, the
    # Vandermonde determinant is a unit, so evaluation is injective.
    assert gcd(q,prod(pow(root,j,q)-pow(root,i,q)
                       for i,j in combinations(LABELS,2)))==1
    for i,j in product(LABELS,repeat=2):
        v = sum(pow(root,k*(j-i),q) for k in range(7))*pow(7,-1,q)
        assert v%q == int(i==j)
    S = {a:{a*j%7 for j in (1,2,3)} for a in LABELS}
    pairs = [{i,7-i} for i in (1,2,3)]
    assert all(len(s & t)==1 for s in S.values() for t in pairs)
    assert [S[1]^S[3], S[5]^S[1], S[2]^S[3]] == pairs

    def D(a,u):
        return tuple(u%q if i in S[a] else 1 for i in LABELS)
    unit = (1,)*6
    flips = [mul(D(a,-1),D(b,-1),q) for a,b in [(1,3),(5,1),(2,3)]]
    H = {unit} | {mul(x,y,q) for x,y in combinations(flips,2)}
    assert len(H)==4 and {mul(x,y,q) for x,y in product(H,repeat=2)}==H
    assert all(x[i]*x[5-i]%q==1 for x in H for i in range(3))
    assert sorted(x.count(1) for x in H)==[2,2,2,6]
    assert all(sum(x[i] for x in H)%q==0 for i in range(6))
    assert all({x[i] % P for x in H}=={1,P-1} for i in range(6))

    for h in H:
        for t in range(1,P):
            u = 1+t*m
            scalar = mul(D(1,u),D(6,u),q)
            assert scalar == (u,)*6
            x = mul(h,scalar,q)
            assert all((a-b)%m==0 for a,b in zip(h,x,strict=True))
            # Integer lifts, no truncation of the full determinant at q.
            dets = [(1-x[i])*(1-x[5-i]) for i in range(3)]
            assert val(prod(dets))==sum(map(val,dets))==n*h.count(1)
            if h!=unit:
                assert sorted(map(val,dets)) == [0,0,2*n]


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    # Smoothness at finite branch points. At infinity, setting t=1/x
    # and z=y/x**4 gives z**2=t-t**8 with derivative 1 at zero.
    roots = [x for x in range(P) if pow(x,7,P)==1]
    assert len(roots)==7 and all(7*pow(x,6,P)%P for x in roots)
    for n in range(1,13):
        check(n)
    print("12 levels, 432 projector evaluations and 1344 scalar lifts passed")
