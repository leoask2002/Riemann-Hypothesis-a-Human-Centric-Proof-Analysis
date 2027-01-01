"""Finite stress tests for the separate elementary deductions in arithmetic41.md."""
from itertools import product, combinations


def residue_indices(rows):
    """Successively split an equal pair of projections."""
    chosen = []
    while True:
        seen = {}
        for row in rows:
            x = tuple(row[i] for i in chosen)
            if x in seen:
                other = seen[x]
                chosen.append(next(i for i, t in enumerate(row) if t != other[i]))
                break
            seen[x] = row
        else:
            assert len(seen) == len(rows)
            assert len(chosen) <= max(0, len(rows) - 1)
            return chosen


def projection_test():
    cube = tuple(product(range(2), repeat=4))
    count = 0
    for n in range(len(cube)+1):
        for sub in combinations(cube,n):
            residue_indices(sub)
            count += 1
    for n in range(1,13):
        star = [(0,)*n] + [tuple(int(i == j) for i in range(n)) for j in range(n)]
        assert len(residue_indices(star)) == n
    return count


def module_test():
    # Compare projection on a finite set with projection on its additive span.
    total = 0
    for p,q,n in ((2,2,4),(2,4,3),(3,3,3)):
        vec = tuple(product(range(q),repeat=n))
        for a,b in combinations(vec,2):
            span = {tuple((i*x+j*y)%q for x,y in zip(a,b)) for i,j in product(range(q),repeat=2)}
            chosen = residue_indices(sorted(span))
            old = 1
            for k in range(1,len(chosen)+1):
                new = len({tuple(v[t] for t in chosen[:k]) for v in span})
                assert new%old == 0 and new >= p*old
                old = new
            assert old == len(span)
            total += 1
        # The p-torsion coordinate subgroup attains the logarithmic bound.
        torsion = [tuple((q//p)*i for i in v) for v in product(range(p),repeat=n)]
        assert len(residue_indices(torsion)) == n
    return total


def menu_test(q):
    vecs = list(product(range(q), repeat=2))[1:]
    i = next(x for x in range(q) if x*x % q == q-1)
    A = (i,0,0,-i % q)
    B = (0,1,q-1,0)
    I = (1,0,0,1)

    def mul(M,N):
        a,b,c,d = M
        e,f,g,h = N
        return ((a*e+b*g)%q,(a*f+b*h)%q,(c*e+d*g)%q,(c*f+d*h)%q)

    def det(M):
        a,b,c,d = M
        return (a*d-b*c)%q

    def act(M,x):
        a,b,c,d = M
        return ((a*x[0]+b*x[1])%q,(c*x[0]+d*x[1])%q)

    def lam(M,a,b):
        return (det(act(M,a)+b) - det(a+act(M,b)))%q

    matrices = [A,B,mul(A,B)]
    for M,N in combinations(matrices,2):
        assert det(M)==det(N)==1
        assert mul(M,M)==mul(N,N)==(q-1,0,0,q-1)
        assert mul(mul(M,N),mul(M,N))==(q-1,0,0,q-1)
        assert det(tuple(u-v for u,v in zip(mul(M,N),mul(N,M)))) == 4%q
    omissions = [0,0,0]
    for a,b in product(vecs,repeat=2):
        u,v = a
        x,y = b
        answers = []
        for M in matrices:
            r,s,t,w = M
            value = lam(M,a,b)
            assert value == (-2*t*u*x + (r-w)*(u*y+v*x) + 2*s*v*y)%q
            answers.append(value!=0)
        assert any(answers)
        if sum(answers)==1:
            omissions[answers.index(True)] += 1
        assert lam(I,a,b)==0
    assert all(omissions)
    return len(vecs)**2, omissions


def loss_test():
    # v_3(d)=1, v_3(lambda)=0. Taking n=2 shows that dividing by d
    # without loss would be unsound even for the three exact congruences.
    d,lam,h0,h1,n = 3,1,0,3,2
    assert all(x%3**n==0 for x in [h1-h0-d*lam,d*h0,d*h1,d*d*lam])
    assert d*lam%3**n!=0
    # The twisted trace of the diagonal operator against itself is 2.
    t=(1,-1)
    assert sum(t)==0 and sum(x*x for x in t)==2


if __name__=='__main__':
    print('binary families',projection_test())
    print('pairs of module generators',module_test())
    for q in (5,13):
        print('quaternion matrices over F',q,menu_test(q))
    loss_test()
