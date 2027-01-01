"""Exact finite tests for the signed scalar comparison. Standard library only."""
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(261031)


def scalar_checks():
    tested = 0
    for g, t, w, z in product([F(1), F(7, 6)], [F(0), F(1, 16), F(1, 4)],
                               [F(1), F(9, 8), F(13, 10)], [F(i, 16) for i in range(65)]):
        # sqrt(2h) = t, sqrt(A+2h) = w, sqrt(m+2h) = z
        A, m = w*w - t*t, z*z - t*t
        phiA, phim = g*(w+t)**2, g*(z+t)**2
        slope = g*(1+t/w)
        assert phiA + slope*(m-A) - phim == g*t*(w-z)**2/w >= 0
        if m <= A:
            assert phiA - phim >= g*(A-m) >= 0
        tested += 1
    return tested


def mass_checks():
    """Independently form the products and the two normalizations from positive inputs."""
    def pos():
        return F(rng.randrange(1, 12), rng.randrange(1, 12))

    for case in range(256):
        Ko, So, Sop, U0, Vg, Vha, Vhap, Vn, Vnp, deg, coo, zz, pp = [pos() for _ in range(13)]
        H, Hp, dim, dimp = [pos() for _ in range(4)]
        G, K, Kpp, S, Sp, Spp, Sppp = F(1), Ko, Ko, So, Sop, So, Sop
        U, MM = U0, U0 * Ko**2 / (So*Sop)
        for _ in range(case % 5):
            gl, uk, nn, gg, kpp, spp, sppp, vol = [pos() for _ in range(8)]
            ga = gl / uk
            k = gg / (nn*uk) * kpp
            knat = k * gl * nn / gg
            sp, spp0 = ga*spp, ga*sppp
            G *= ga
            K *= k
            Kpp *= kpp
            S *= sp
            Sp *= spp0
            Spp *= spp
            Sppp *= sppp
            U *= vol
            MM *= vol * k * knat / (sp*spp0)
        assert MM / U / K == Kpp / (G*Spp*Sppp)
        Vb = Vha * Vhap / Vg
        Dstar = deg * Vg / Kpp
        rho = Vha / (H*S*Vn)
        d, dp = dim*Vha / (H*Spp*Vn), dimp*Vhap / (Hp*Sppp*Vnp)
        assert d == dim*G*rho
        n0c = Vb * coo * MM / zz / K / rho
        c0, c0p = Vn*H/dim, Vnp*Hp/dimp
        alpha = deg*coo*U/zz
        intOO = F(case % 13, 12) / deg
        intC = intOO/coo
        intN = zz / (U*pp) * (pp*intC)
        assert alpha * intN == deg * intOO
        rows = [F(j, 28)*intN for j in range(case % 8)]
        KV = n0c * sum(rows) / (c0*c0p)
        sig = rho * KV
        m = G * sig * Dstar / (d*dp)
        assert m == alpha * sum(rows) <= deg * intOO <= 1
    return 256


def phase_checks():
    # Count the number of times each exponent occurs in the squared Gauss sum.
    # Equal contributions at all exponents cancel at a primitive root.
    tested = 0
    for d in (3, 5, 7, 11, 13, 17):
        for a, b in product(range(d), repeat=2):
            counts = [0]*d
            for t, u in product(range(d), repeat=2):
                counts[(a*(t*t-u*u)+b*(t-u)) % d] += 1
            expected = d if a else (0 if b else d*d)
            assert counts[0]-expected == counts[1] and len(set(counts[1:])) == 1
            tested += 1
    return tested


def frame_checks():
    tested = 0
    for d in (3, 5, 7):
        for n in range(1, d+2):
            N = d*n
            # Singleton words in n mutually unbiased bases.
            def k(i, j):
                return int(i//d != j//d) if i != j else d
            at = range(N)
            Z = [[int(i != j)-int(i != j)*k(i, j) for j in at] for i in at]
            # Distinct copies of the same coordinate vector in repeated bases.
            rep = sum(d*int(i % d == j % d) for i in at for j in at if i != j)
            assert F(rep, N*N) == F(n-1, n) <= 1-F(1, N)
            assert all(F(sum(row), N) == F(1, n)-F(1, N) for row in Z)
            for r in range(d+1):
                q = F(r, d)
                ranks = [int(i < r or (i >= d and r != 0)) for i in at]
                lhs = sum(max(0, q-rank)**2 for rank in ranks)/N
                assert lhs == q*q*(1-q)/n <= q*(1-q)/n
                vs = [[1]*N, [int(i < d) for i in at], [1-rank for rank in ranks]]
                vs += [[rng.randrange(5) for i in at] for _ in range(3)]
                for v in vs:
                    zz = sum(v[i]*Z[i][j]*v[j] for i in at for j in at)
                    diag = sum(u*u for u in v)
                    # Compute tr(H_v^2) independently from the pair inner products.
                    trace2 = F(sum(v[i]*k(i,j)*v[j] for i in at for j in at), d)
                    tr0sq = trace2 - F(sum(v)**2, d)
                    T = F(diag, N*n)-F(zz+diag, N*N)
                    assert T == d*tr0sq/(N*N) >= 0
                    deficiency = sum(v[i]*(q-ranks[i]) for i in at)/N
                    assert max(0, deficiency)**2 <= q*(1-q)*T
                    tested += 1
    return tested


def directed_checks():
    # Directed deficit dominated by the graph, including overlapping S,T.
    d, n = 3, 2
    N = d*n
    words = range(N)
    sets = [[i for i in words if mask >> i & 1] for mask in range(1 << N)]
    M = [[F(int(i != j and i//d == j//d)*(1+(2*i+j) % 5), 5)
          for j in words] for i in words]
    assert M[0][1] != M[1][0]
    for S, T in product(sets, repeat=2):
        mass = sum((M[i][j] for i in S for j in T),F(0))/(N*N)
        assert mass**2 <= F(len(S)*len(T), N*N*n*n)
    return len(sets)**2


def budget_checks():
    tested = 0
    for a in [F(1), F(1, 3)]:
        for gap in [F(1), F(1, 10), F(1, 100)]:
            c = 6-a-gap
            for r in [1000, 10000, 100000]:
                # Exact sample envelopes for the little-oh terms.
                s = F(1, r)
                E, theta, slope, s0 = s**3, s**4, 1+s**3, a*s*(1+s**2)
                trace = (1+E)*(1+theta+slope*c*s+(1+E)**2*s0)/(1-E-E**2)**2
                eta, eB = (6-gap/2)*s, 2*E**2
                assert trace <= 1+eta and eB <= F(1,4)
                assert 16*eB <= (6*s-eta)**2 and eta <= 6*s
                tested += 1
    return tested


if __name__ == "__main__":
    for check in scalar_checks, mass_checks, phase_checks, frame_checks, directed_checks, budget_checks:
        print(check.__name__, check())
