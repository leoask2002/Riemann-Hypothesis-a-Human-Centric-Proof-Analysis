"""Check the numerical comparisons and the information retained in two release tables."""
from collections import Counter
import csv
from fractions import Fraction
import hashlib
from io import BytesIO
from itertools import combinations, product
from math import prod
from pathlib import Path
import runpy
from zipfile import ZipFile

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
C = HERE.parents[1] / "analysis/clustering"
S = C / "statistical"


def comparisons():
    cases = 0
    for n in range(2, 41):
        for m in range(1, 21):
            for d in range(1, n):
                N = m*n*n
                assert n*(N+1) > n*N and n*N - d*(N+m*n) >= m*n
                cases += 1
    # Linear maps on two dimensions, encoded as images of two basis vectors.
    maps = [(0, i, j, i ^ j) for i, j in product(range(4), repeat=2)]
    def mono(f):
        return len(set(f)) == len(f)
    def onto(f, n):
        return len(set(f)) == n
    diagrams = 0
    # Top global F2, top local F2^2. Bottom fixed groups F2 and F2^2.
    for top, beta, gamma, down in product([(0,i) for i in range(1,4)], [(0,0),(0,1)],
                                           maps, [(0,i) for i in range(4)]):
        if not mono(gamma) or not onto(beta, 2):
            continue
        if all(gamma[top[x]] == down[beta[x]] for x in range(2)):
            assert not onto(top, 4) and mono(down)
            diagrams += 1
    # Injection alone fails for beta from a line to a plane.
    top, beta, gamma, down = (0,1),(0,1),(0,1),(0,1,0,1)
    assert all(map(mono,[top,beta,gamma])) and not mono(down)
    assert all(gamma[top[x]] == down[beta[x]] for x in range(2))
    a,b,q,g = sp.symbols('a b q g')
    M = sp.Matrix([[1,0,0,0,0],[0,1,0,1,0],[0,-q*g,a-q*b,g,0],
                   [0,0,0,0,b-q*a],[0,a*(1-q),0,0,g]])
    assert sp.expand(M.det() - a*(1-q)*(a-q*b)*(b-q*a)) == 0
    y,n,t = sp.symbols("y n t", positive=True)
    s = t + 1
    assert sp.simplify(sp.integrate((y-n)*y**(-s-1), (y,n,sp.oo)) - n**(1-s)/(s*(s-1))) == 0
    print("Degree gaps", cases, "commuting diagrams", diagrams, "determinant and real Mellin integral OK")


def faces():
    inputs = [set(map(int, s)) for s in ("1245","13","1235","235","1235")]
    joint = {1,2,5}
    containing = [t for t in inputs if joint <= t]
    assert len(containing)==3 and set.intersection(*containing)==joint
    assert set.intersection(*(t for t in inputs if {1,2}<=t))==joint
    assert [sum(joint-{i} <= t for t in inputs) for i in sorted(joint)]==[4,3,3]
    sets = [frozenset(c) for i in range(4) for c in combinations(range(3), i)]
    tests = closed = 0
    for multiplicities in product(range(3), repeat=len(sets)):
        weights = {k:v for k,v in zip(sets,multiplicities) if v}
        def count(items):
            return sum(v for k,v in weights.items() if items <= k)
        for union in sets:
            c = count(union)
            if len(union) < 2 or not c:
                continue
            is_closed = frozenset.intersection(*(k for k in weights if k >= union)) == union
            assert is_closed == all(count(union | {x}) < c for x in sets[-1]-union)
            f = {x: Fraction(c, count(union-{x})) for x in union}
            pb = sorted(union)
            got = {}
            for i in range(len(pb)):
                pb[0], pb[i] = pb[i], pb[0]
                got[pb[0]] = Fraction(c, count(frozenset(pb[1:])))
            assert f == got
            tests += 1
            closed += is_closed
    print("Positive family checks", tests, "closed", closed)


def read(name):
    with (S/"output"/name).open() as f:
        return list(csv.DictReader(f))


def real_masses():
    archive = (C/"cluster-reproduction-kit.zip").read_bytes()
    assert hashlib.sha256(archive).hexdigest() == 'de0916a13f8081ba00154153d5d748a692226b634a401a64e45727b340f1f91e'
    with ZipFile(BytesIO(archive)) as z:
        raw = z.read("analysis/clustering/statistical/output/statistical-memberships.zip")
    with ZipFile(BytesIO(raw)) as z, z.open("memberships.tsv") as f:
        members = np.loadtxt(f, dtype=np.int64, skiprows=1, usecols=[0,1,5,6])
    assert np.all(np.diff(members[:,0]) > 0)
    assert len(members) == 818755
    members = members[members[:,3]>0]
    assert len(members) == 798081
    micro = members[:,3]-1
    sizes = np.bincount(micro)
    assert len(sizes) == 96 and min(sizes) > 0
    return sizes, members


def distances(x, m, merges):
    # A second implementation. Compare all minima, not just a list of cost evaluations.
    mass = dict(enumerate(map(int,m)))
    def key(a,b):
        return min(a,b), max(a,b)
    total = sum(mass.values())
    cost = {(i,j):float(np.sum((x[i]-x[j])**2))*a*b/((a+b)*total)
            for (i,a),(j,b) in combinations(mass.items(),2)}
    for i,j,k,size,h in merges:
        assert (i,j) == min(cost, key=cost.get)
        old = cost.pop((i,j))
        assert np.isclose(total*old,h,rtol=1e-10,atol=1e-9)
        a,b = mass.pop(i),mass.pop(j)
        for l,c in mass.items():
            cost[l,k] = ((a+c)*cost.pop(key(i,l))+(b+c)*cost.pop(key(j,l))-c*old)/(a+b+c)
        assert a+b == size
        mass[k] = size
    assert not cost


def replay():
    points = [0,1,3]+list(range(100,800,100))
    weights = [10,10]+[1]*8
    raw = {(i,j):(x-y)**2 for (i,x),(j,y) in combinations(enumerate(points),2)}
    costs = {(i,j):Fraction(weights[i]*weights[j],weights[i]+weights[j])*v for (i,j),v in raw.items()}
    assert min(raw,key=raw.get)==(0,1) and costs[0,1]==5
    assert min(costs,key=costs.get)==(1,2) and costs[1,2]==Fraction(40,11)
    ward = runpy.run_path(str(S/"cluster.py"))["ward"]
    merges = [(*[int(r[k]) for k in ("left","right","merged","size")],float(r["sse_increase"]))
              for r in read("ward-merges.csv")]
    assert len(merges)==95 and np.all(np.diff([r[-1] for r in merges])>0)
    profiles = read("ward-profiles.csv")
    real, members = real_masses()
    free = [s-1 for i,j,k,s,h in merges if j < 96]
    print("Free leaf splits", len(free), "mass vectors for merge table alone", prod(free))
    for mode in ("recorded","left","right"):
        masses = dict(enumerate(map(int,real)))
        blocks = {i:[i] for i in masses}
        x = np.zeros((96,95))
        for l,(i,j,k,s,h) in enumerate(merges):
            assert i < j < k == 96+l
            if mode != "recorded" and i<96:
                if j<96:
                    masses[j] = s-1 if mode=="left" else 1
                masses[i] = s-masses[j]
            a,b = masses[i], masses[j]
            assert min(a,b)>0 and a+b == s
            x[blocks[i],l] = (h*b/(a*s))**.5
            x[blocks[j],l] = -(h*a/(b*s))**.5
            masses[k] = s
            blocks[k] = blocks.pop(i)+blocks.pop(j)
        assert len(blocks)==1
        m = np.array([masses[i] for i in range(96)])
        cut, got = ward(x,m,len(profiles))
        assert len(got) == len(merges)
        for row,(i,j,k,s,h) in zip(got,merges):
            assert [row[c] for c in ("left","right","merged","size")] == [i,j,k,s]
            assert np.isclose(row["sse_increase"],h,rtol=1e-10,atol=1e-9)
        distances(x,m,merges)
        assert Counter({int(r["ward_cluster"]):int(r["size"]) for r in profiles}) == Counter(
            {i:int(m[cut==i].sum()) for i in range(1,17)})
        if mode=="recorded":
            assert np.array_equal(cut[members[:,3]-1],members[:,2])
            assert Counter(members[members[:,1]>0,2]) == Counter(
                {int(r["ward_cluster"]):int(r["in_cone"]) for r in profiles})
        else:
            assert not np.array_equal(m,real)
        print(mode, len(got), "merges, costs, recurrence and 16 sizes agree")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    comparisons()
    faces()
    replay()
