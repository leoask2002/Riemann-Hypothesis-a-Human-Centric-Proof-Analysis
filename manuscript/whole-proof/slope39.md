# Two uses of the principal slope bound and the tower mean

The [76 remaining direct dependencies](slope39.csv) of four definitions lead to 67 distinct declarations. They include 61 for [SlopeBoundSt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/GlobalGeometry/SlopeBoundSt.lean#L72-L76), five for [ThmB](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/HeckeSectionsIsotropicCommutatorPairingPower.lean#L52-L55), four for [MeanSlope](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/HeckeSectionsIsotropicCommutatorPairingPower.lean#L91-L93) and six for [VolumeTheoremX](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Statements/TowerExistence/GoodTowerExistsX.lean#L28-L36). The previously selected calls remain in [Review 38](receipts/inventory38.csv). A dependency in an elaborated Lean value can be a type argument of a projection. The cited spans locate the projection or destructuring when the dependency is implicit.

## Where the cap matters

In [Top.Given](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/GoodOrigin.lean#L67-L72) the ninth field is the slope bound. Of its supplier's 61 calls, **52** use a different field locally, and [one](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/AutomorphicKernels/MoriwakiBigness/HilbertSamuelApplications/GoodTowerVolumeTheoremBis.lean#L9-L19) explicitly binds and drops the slope proof. For example, [moduli nonemptiness](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/GenericPointsFiniteNonempty.lean#L88-L93) needs N1c, and [the Riemann–Roch count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/ArithmeticDegreePositiveHerm.lean#L17-L28) needs degree information in PB.Inputs. Such a caller may also pass Given intact to a theorem that actually uses the bound. The eight remaining calls consist of this field definition, [an alias](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Statements/GeometryStatements/ZhangDimensionPushDownGrassmannianHeightBounds.lean#L35-L35), [one proof returning the same result twice](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/SlopeBoundOfLargeDegreeLine.lean#L94-L143), [insertion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/FinalTheoremOfInputsLeft.lean#L22-L25), two relays and **two numerical applications**.

* [The Lie metric argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeCptLieMetricBound.lean#L53-L80) bounds a principal fibre after extension. [The quotient argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/HodgeCptLieMetricBound.lean#L102-L116) also needs the kernel and norm comparisons. [The flag calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/RootModelFlagHeight.lean#L78-L89) and [the I5 construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/TowerIntersectionOfSandwichSplit.lean#L33-L46) pass the bound to this argument. I6 uses the reference directly.
* [The global height comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PlurisubharmonicCones/HeightComparisonGlobalModel.lean#L156-L165) applies the cap to the principal quotient fibre and [uses it in the small eigenspace sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PlurisubharmonicCones/HeightComparisonGlobalModel.lean#L211-L232). This join also needs rank, signed degree and integral point estimates.

This is a maximum over submodules of one Hermitian fibre. [G31's flag comparison](extrema38.md) requires actual projected maps, compatible filtrations and separate word deficits. A logarithmic ceiling alone supplies none of those identifications. These applications give no additional G31 whole-use credit.

### A smaller constant on the same hypotheses

Let $C$ be the constant obtained at [the key degree step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/SlopeBoundOfLargeDegreeLine.lean#L94-L101), $r$ the rank of the given bundle and $\ell=\log(2+r+\max(-\widehat{\deg} B,0))$, with the normalized degree of the original statement. Under exactly the two premises of the proof, every nonzero submodule $F$ of rank $i$ satisfies
$$
 \mu(F)\le C\ell+\tfrac12\log i.
$$
In particular **$C+1/2$ suffices in place of $C+2$**.

Indeed [LineOfLargeDegree](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/GroundTheory/HeightsAndTheta/Heights/KernelsLattice.lean#L85-L88) allows any $\epsilon>0$. In the [coordinate lattice construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/AdelicProofs/ShortVectorOfSubmodule.lean#L280-L298) replace the choice 1 at line 296 by $\epsilon$. The slope is unchanged and $1\le i\le r$. [Passing to an integral vector](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/AdelicProofs/ShortVectorOfSubmodule.lean#L234-L247) and [computing its metric](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/AdelicProofs/ShortVectorOfSubmodule.lean#L299-L324) depend on the line and its nonvanishing, independently of the chosen tolerance. Keep $\log i$ before the enlargement at line 315. This gives a vector over a finite extension whose negative mean log length is at least $\mu(F)-\tfrac12\log i-\epsilon$. The [isometric transfer and key estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/SlopeBoundOfLargeDegreeLine.lean#L117-L139) bound the same number by $C\ell$, uniformly over those extensions. The zero-image branch also satisfies that bound under the pinned convention for log zero. Let $\epsilon$ decrease to zero in the resulting scalar inequality. No common extension or limiting vector is required. Take the supremum using $\log i\le\ell$. Rank zero has no nonzero submodule in this torsion-free setting. This improvement uses the original line hypothesis, since the published intermediate short-vector statement itself fixes the loss at one.

## An exact compatibility test for ThmB

At a fixed level $B\ge2$ use the original positive volume $v=T.\mathrm{volT}$ from [proportionality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean#L65-L69) and the [nonempty component set and cut](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean#L10-L28), $1\le j<N$. Put $d=\dim\mathrm{Fl}$ as [defined in the source](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/CompactGapsGE.lean#L15-L25). For each degree-$d+1$ monomial $M$ let $R_M=\mathrm{PPt}_B(M)-v\,hh(M)$. The requested error is the maximum absolute value of
$$
 R_M + v\sum_\tau \big(\alpha_\tau\,\mathrm{Sh}_{j,\tau}(M)
      + \beta_\tau(\mathrm{Tot}_\tau-\mathrm{Sh}_{j,\tau})(M)\big).
$$

**Every obstruction is witnessed by at most three monomials.** To see this, expand [the two derivatives](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/CompactGapsGE.lean#L43-L46) using the signed permutation formula for the degree. Each surviving derivative leaves a permutation of $0,\ldots,N-1$ at every label. Before differentiation exactly one label $\tau$ can have the extra degree. Its exponents arise by raising one entry by one.

* Raising $N-1$ to $N$ gives a unique derivative, with coefficient $\pm N$, in either the first or second block.
* Raising $k-1$ to $k<N$ duplicates $k$. The two derivatives have size $k$ and opposite signs because the resulting permutations differ by a swap. They cancel within one block. Across the cut the correction is $\pm vk(\alpha_\tau-\beta_\tau)$.

Thus a row either has no correction or reads $R_M+w_M x$ where $x$ is one of $\alpha_\tau,\beta_\tau,\alpha_\tau-\beta_\tau$. Set $s_M=-R_M/w_M$ and $h_M=1/|w_M|$ for nonzero rows. The **least possible maximum error** is the largest of zero and the following quantities.

| Rows | Required error |
|---|---|
| One uncorrected row | $\lvert R_M\rvert$ |
| Two rows $M,L$ of the same kind and label | $\lvert s_M-s_L\rvert/(h_M+h_L)$ |
| One row of each kind $A,B',D$ in the order above, at the same label | $\lvert s_A-s_{B'}-s_D\rvert/(h_A+h_{B'}+h_D)$ |

For a candidate error $e\ge0$, every row gives an interval $[s_M-e h_M,s_M+e h_M]$. The pair conditions say each kind has a nonempty intersection. Call the three intersections $I_A,I_B,I_D$. The triple conditions say exactly that $(I_A-I_B)\cap I_D$ is nonempty by comparing endpoints. Choose a difference there and realize it by a pair. All three kinds occur for each label because both blocks are nonempty. An empty label set has no tested monomials. This proves attainment. The two single-variable kinds alone can be misleading. In the abstract row system $v=1,N=2$ with centers $0,0,1$ and radii per unit error $1/2,1/2,1$, every pair is exactly solvable but all three need error $1/2$. This is a test of compatibility, with no claim to realize those residuals in a tower.

Consequently ThmB is equivalent to bounding that maximum by $C\log B/B$ for all sufficiently large $B$, with the **same** constant and with threshold enlarged to at least two. Under [PropA](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/Proportional.lean#L119-L121) and label invariance of $hh$, relabeling bijects the rows at any two labels preserving centers and radii. One common pair works at the optimum. Equivalently the [averaging step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerTheoremBAveraged.lean#L66-L93) preserves the optimal error level by level. Neither the criterion nor transitivity proves the asymptotic estimate. [The pinned supplier](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/FlagImmersions/AntisymmetryTowerTheorem.lean#L191-L218) uses antisymmetry, smallness on walls and perturbation for that purpose.

## What reaches the mean

[The tower chain](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/TowerWeilInputsCombined.lean#L35-L53) returns ThmB and uses its averaged version to prove T2. [The volume theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/DivisibilityProofs/VolumeTheoremOfInputs.lean#L112-L121) stores all three of ThmB, T2 and MeanSlope. [Good-level selection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/FullIntersectionGoodLevel.lean#L47-L50) skips the first two, then [the actual consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/AbelianCmCompLawsBound.lean#L69-L98) uses MeanSlope at a floored threshold. Discarding those fields locally does not eliminate their upstream arithmetic.

Under proportionality and equal volumes, [the positive-denominator identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/FlagImmersions/MeanSlopeOfProportionalVolume.lean#L13-L39) proves **T2 and MeanSlope equivalent** for the same constant and the same eligible weights, by multiplying or dividing by $(d+1)v\,\mathrm{flagDeg}(u)$. Without equal volumes the ratio is a volume-weighted mean. No individual component bound follows.

For nonempty $\Psi$ the [weight quantifier](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/DivisibilityTowers/CompactGapsGE.lean#L68-L81) has an exact alternative. Put $K=4|\Psi|N^2$, $s=\min(j,N-j)$. For strictly decreasing weights in each label let $g_*$ be the smallest adjacent gap touching the small block, over all labels. This includes the cut. Every other required difference is a sum of positive gaps containing such a gap, so $g_*$ is the largest admissible $g$. Testing only $g_*$ is equivalent since the bound itself is independent of $g$ and the cutoff decreases as $g$ increases.

Keep $B\ge128$ and $T.\mathrm{bad.card}\le B$. If $B+1\le K$ there are no tests. Otherwise normalize $\|u\|_\infty=1$ by positive scaling, valid because both sides of T2 scale in degree $d+1$. The designated gaps must be strictly larger than $a=K/(B+1-K)$. They are $s$ consecutive gaps per label, so **eligible weights exist exactly when $sa<2$**. Necessity follows from the range $[-1,1]$. For sufficiency choose the designated gaps slightly larger than $a$, all remaining gaps positive and sufficiently small, starting each list at one.

In the nonempty case one may test T2 on the compact closure with weak ordering and designated gaps at least $a$. Blend any point of that closed set with the strict example just constructed, then renormalize to sup norm one. The norm before rescaling is at most one and tends to one, so the strict inequalities survive and the original point is approached. T2 extends by continuity. Use the polynomial T2 inequality at ties, since the mean denominator can vanish there. Splitting by coordinate signs and the face attaining the norm gives finitely many compact polytopes with polynomial inequalities for each fixed $B$. This leaves the unbounded range of levels and the geometric inputs open.

## Finite verification

The Python replay below checks 7,457 derivative rows directly from permutation coefficients and 2,401 rational interval examples. These are supplementary deductions, with no historical credit or Lean build claimed.

~~~python
from itertools import product, permutations, combinations_with_replacement
from fractions import Fraction as F
from collections import defaultdict

rows = 0
for n, r in [(2,1),(3,1),(4,1),(5,1),(2,2),(3,2)]:
    d = r*n*(n-1)//2
    deg = {}
    for p in product(permutations(range(n)), repeat=r):
        inv = sum(a>b for u in p for i,a in enumerate(u) for b in u[i+1:])
        deg[tuple(n-1-x for u in p for x in u)] = (-1)**(d+inv)
    for j in range(1,n):
        observed = set()
        for m in combinations_with_replacement(range(r*n),d+1):
            a = [m.count(i) for i in range(r*n)]
            c = [0]*(2*r)
            for i,h in enumerate(a):
                a[i] -= 1
                c[2*(i//n)+(i%n>=j)] += h*deg.get(tuple(a),0)
                a[i] += 1
            nz = [(x,y) for x,y in zip(c[::2],c[1::2]) if x or y]
            assert len(nz)<=1
            if nz:
                x,y = nz[0]
                observed.add((abs(x),abs(y)))
                assert x*y==0 or x==-y
            rows += 1
        assert observed == {(n,0),(0,n)} | {(k,k) for k in range(1,n)}
print(rows, "derivative rows")

# N=2. Test two alpha rows, one beta, one difference.
tests = 0
for a,b,c,d in product(range(-3,4),repeat=4):
    e = max(F(abs(a-b)), F(abs(a-c-d),2), F(abs(b-c-d),2))
    def ok(t):
        lo = max(a,b)-t/2
        hi = min(a,b)+t/2
        return lo<=hi and lo-(c+t/2)<=d+t and hi-(c-t/2)>=d-t
    assert ok(e) and (e==0 or not ok(e-F(1,4)))
    tests += 1
print(tests, "interval tests")
~~~
