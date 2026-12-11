# The toric denominator and the cost of a chain of lifts

**Historical reconstruction audit, 9 December 2026.** The cutoff is the start of the Alpöge release on 20 November 2026. The source statements refer to revision `40e56bab026552e089d7afcfeff08d2defb9c005`. The geometric denominator R02 and its transfer J-toric have a reconstruction on the required lattice. The quantitative Bergman estimate also has a derivation on the admitted cover. The absolute, degree-weighted height of the moving cusp images remains open. This note gives a new sufficient condition for that height and proves it on an infinite test family. The condition charges an expensive section by the multiplicity of a base locus divided by the degree of the image. On the actual covers those multiplicities and the section costs have yet to be bounded. [Current register](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4/ledger.md) · [Pinned height consumer][consume] · [Release announcement](https://alpo.ge/remark.pdf)

## 1. What the denominator controls

Fix $E/\mathbb Q$ abelian CM with the field data in $\mathrm{IsFieldData}(d,\phi)$, and $s\ge1$. These conditions include a prescribed imaginary quadratic subfield, a CM type of size $g\ge2$, and $2\mid\mathrm{disc}(E)$. The assertion chooses one rational partial-zeta family $z_C$ for $1-2s$ **before** varying the multiweight $\kappa$, admissible base conductor $\mathfrak f$, period lattice, character, coefficient prime $\ell$, and auxiliary split places $Q$ away from $\ell,\mathfrak f$. Write $w=\mathrm{wtM}(2s,\kappa)$. The two beneficiaries are each normalized class term and the Picard-character sum. In the notation of the pin, with its convention for rational valuation at zero,

$$
c_E(\ell)=\max_C\max(0,-v_\ell(z_C/2^g)),\qquad
 R_\ell=12(c_E(\ell)+n_\ell+w a_0).
$$

Here $a_0$ bounds the conductor exponents above $\ell$. The correction $n_\ell$ is calculated from the local conductor or different and the weights. For every $j\ge1$ and integer $b$ with $b/j\ge R_\ell$, $\ell^b A^j$ is integral at $\ell$ for either beneficiary $A$. This demands an explicit cost also at dyadic and ramified places. Clearing finitely many denominators separately for each instance gives a different quantifier order. [Field data and local corrections][vp] · [Two conclusions and order of choice][den]

**Historical substitution.** Put $F=E^+$ and $k=2s$. In the reconstructed coordinates a transformed rank-two Hilbert lattice has the form $(b,bx+c)$ with $b\in B_1,\ c\in C$, two invertible $F$-ideals. Indeed, projection onto the first coordinate gives an extension of $B_1$ by $C$. Projectivity of $B_1$ splits it; on fraction fields the second coordinate of a splitting is multiplication by $x$. Translation removes the shear. Substituting $\mathfrak b=C,\ \mathfrak a=B_1C^{-1}$ into Goren's two-ideal expansion gives the same summation lattice. The partial-zeta constant is indexed by $[\mathfrak D_F C]$, while positive Fourier coefficients after normalization are integral sums of divisor norms to the $(k-1)$st power. Weight two is allowed for $g>1$. The historical rationality and expansion are separate from the needed valuations of all the deformed CM evaluations. [Goren (2001), §5, p. 9](https://www.math.mcgill.ca/goren/PAPERSpublic/Hasse.pdf#page=9) · [Deligne–Ribet (1980), §6](https://math.berkeley.edu/~ribet/Articles/deligne-ribet.pdf#page=43) · [Transformed ideals, all cusps and integral jet](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3/chain-r02-closure.md)

A useful check on the restoring factors is possible before summing any classes. In the previous calculation $t=|\kappa|$, $D_F=v_\ell(|\Delta_F|)$, $a$ is the conductor allowance, $B=a+v_\ell(D_K)$ for the quadratic discriminant $D_K>0$, $\rho$ the differentiation allowance and $c$ the local bound with $D_F/g\le c$. Let $e_z$ be the constant-term loss in that calculation. The all-cusp estimate for the normalized anti-holomorphic jet is $-e_z-sD_F-kgB-t\rho$. The scalar restoring the raw lattice contributes $kgB+t(\rho-c)$. Hence the lower valuation is $-e_z-sD_F-tc\ge-e_z-kgc-tc$. This cancellation retains each derivative order. A torsion tag of order prime to $\ell$ makes $1-\zeta$ a unit whenever the contributing root is nontrivial. At order $\ell$, $v_\ell(1-\zeta_\ell)=1/(\ell-1)$, so the same argument would lose integrality. The weight-two continuation, prime-to-$\ell$ orbit of every tag, modular discriminant normalization of the elliptic period, and the exceptional primes are checked in the two local derivations. [Independent weight-two and valuation check](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3/r02-review.md) · [Exact jet with quantifiers][jet]

For the last operation, take a common $\Omega$ with $\Omega^{12}=\mathrm{latDisc}(\Lambda)$ and write $A=X^{12}$, where $X=C_0T/\Omega^w$. If all terms of a finite sum have valuation at least $-R_\ell/12$ at every place over $\ell$, multiplication by integral factors and summation preserve that lower bound. Finite-order Picard values are units. Thus $v_\ell(\ell^b A^j)\ge b-jR_\ell\ge0$. Taking $j=1,\ b=\lceil R_\ell\rceil$ recovers the host's local payment. There is no factor from the size of the class group in the valuation bound. Changing class representative uses an integral factor and the same common $\Omega$. The argument is the last projection of R02; it supplies no Petersson determinant or normalized jet-lattice estimate for later theta sections. [Formal toric producer][producer] · [Specialization to the host][special] · [Earlier detailed chain](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3/chain.md)

## 2. The remaining numerical target

G4's matched periods allow a nonzero scalar depending on the matched data. G5 requires compatible rows and lifts on a common grid. At a deep cover on that route, write $\delta_Z>0$ for the degree of component image $Z$, $D$ for its dimension, $T$ for the prescribed length in its determinant calculation, $b=b_{\rm sc}$, and $e=\mathrm{unitE}>0$. The normalized Chow height $h_Z$ uses the **actual** finite section lattices and complex Petersson norms at weight $u_1$. If $g_Z$ and $r_Z$ are the transported degree and rank, and $B=\binom{T-1}{D}>0$, the conditional relative inequalities are

$$
g_Z\ge B\delta_Z(Th_Z-253b),\qquad r_Z\ge B\delta_Z,\qquad b\le e.
$$

One sufficient absolute input for this branch is

$$
T\frac{\sum_Z\delta_Z h_Z}{\sum_Z\delta_Z}\ge-C_h e. \tag{1}
$$

Indeed the sum of the degrees is at least $-B(\sum\delta_Z)(C_h+253)e$. Division by $\sum r_Z$ preserves the lower bound $-(C_h+253)e$. The release's squared-norm convention costs a factor two in the slope. $C_h$ must precede the later scales, indices, good covers and weights. This is a lower bound for a signed weighted mean; one may allow individual components to fall below the threshold. [Formal covolume assembly][join] · [Exact definition of height][height] · [Finite-weight relative determinant](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4/slice-height.md) · [Admitted-cover Bergman proof](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4/bergman-assembly.md)

Stepanov's finite-field proof pays a term linear in multiplicity against an inverse-multiplicity term. Bost's filtered slope inequality charges each graded evaluation map by its rank, maximal slope and norm. Once the actual four-term bracket is given, the previously reconstructed scalar calculation chooses $m\asymp\sqrt{x\,x^{-\varepsilon/8}}$ and recovers the square-root exponent. Finite character orthogonality in G6 has no hypothesis about the Chow height. It cannot supply (1). [Stepanov (1969), §3](https://www.mathnet.ru/eng/im2197) · [Bost (2001), Propositions 4.5–4.6](https://numdam.org/item/10.1007/s10240-001-8191-3.pdf) · [Four-term scaling](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v2/G31-writeup.md) · [G6–G7 and the exact consumer](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/proof-comprehension-v5/geometry.md)

## 3. A lower bound from a single extremal Chow monomial

Let $V$ be the $N$-dimensional coefficient space on one component over a number field $K$, $e_1,\ldots,e_N$ any $K$-basis, and $F$ its Chow form in $D+1$ hyperplane blocks of degree $\delta=\delta_Z$ each. Put $q=(D+1)\delta$. Write $h_V(e_j)=\sum_v n_v\log\|e_j\|_v$, with absolute-height weights, finite gauges from the actual lattice and complex Hermitian norms at infinity. Use the same frame at all places. For a vertex $\alpha=(\alpha_{ij})$ of the ordinary Newton polytope of $F$ in these coordinates, let $p_{ij}=\alpha_{ij}/\delta$, and $\mathcal H(p)=-\sum_jp_j\log p_j$. Then

$$
h_Z\ge
 -\frac1q\sum_{i,j}\alpha_{ij}h_V(e_j)
 -\frac1{2(D+1)}\sum_i\mathcal H(p_i). \tag{2}
$$

The entropy cost is at most $\tfrac12\log N$. It may be omitted if the basis is orthogonal for every archimedean metric. The inequality applies to the ordinary variables of the Chow form; bracket coordinates need to be expanded first. The multihomogeneous height convention here includes the $H_{N-1}/2$ normalization. [Pin's harmonic normalization][harm] · [Zelevinsky (1991), joint work with Kapranov and Sturmfels, coordinate torus and Chow polytopes](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0773-11.pdf) · [Passare–Rullgård (2000), §1, torus means](https://www2.math.su.se/reports/2000/10/2000-10.pdf)

**Proof at a finite place.** Write $c_\alpha$ for the nonzero coefficient in this basis. In each block put its $j$th coordinate vector into the unit ball by dividing by a scalar of absolute value $\|e_j\|_v$, which exists for a lattice norm. Substitution by such an integral matrix does not increase the Gauss norm of a polynomial in an integral frame. Taking the $\alpha$-coefficient yields

$$
\log\|F\|_{v,\rm Gauss}\ge
 \log |c_\alpha|_v-\sum_{ij}\alpha_{ij}\log\|e_j\|_v.
$$

**Proof at infinity.** For each block use the linear map with columns $\sqrt{p_{ij}}\,e_j/\|e_j\|_\sigma$. It is a contraction since $\sum_jp_{ij}=1$ and the triangle and Cauchy–Schwarz inequalities apply. One may first replace zero weights by positive weights of arbitrarily small total mass and renormalize. Pullback by these contractions cannot increase the sphere average of $\log|F|$. To see this, use independent standard circular complex Gaussian vectors in the blocks. For a contraction $S$, $SG+(I-SS^*)^{1/2}G'$ is again standard Gaussian; condition on $G$ and apply the submean inequality in the independent centered Gaussian directions. Polar integration removes the identical radial terms by homogeneity. This argument only uses full-rank maps before taking the limit.

For fixed positive coordinate radii, the phase average of the logarithm of the pulled-back polynomial dominates the logarithm of the absolute value of the vertex monomial. Choose integral exposing weights with that vertex the unique minimum. Rotate all phases along their corresponding circle and remove the lowest power of the circle variable. The constant coefficient is the selected monomial. Jensen's inequality followed by integration over the remaining phases proves the assertion. For a uniform vector on the complex unit sphere, the expected log of each coordinate modulus is $-H_{N-1}/2$. For $N>1$ this follows by integrating $(N-1)(1-t)^{N-2}\log t/2$ for the squared coordinate; $N=1$ gives zero. The $qH_{N-1}/2$ term cancels the pinned correction. Column lengths contribute $\sum_{ij}\alpha_{ij}(\log p_{ij}/2-\log\|e_j\|_\sigma)$. At every archimedean place an orthogonal basis permits the normalized columns without factors $\sqrt p$. Finally the global sum of $\log|c_\alpha|_v$ is zero by the product formula. Dividing by $q$ proves (2). This proof leaves the complex metrics in place and requires no choice of a global orthogonal frame.

## 4. Pricing a finite base locus by its multiplicity

Suppose the first coordinates span a subspace $W$ with basis section heights at most $A$, and the remaining basis heights are at most $A+M$, $M\ge0$. Suppose $D$ general hyperplanes from $W$ cut a proper zero-cycle on $Z$, with total geometric intersection multiplicity $r$ on the base locus of $W$. Take the other hyperplane to be $L+tU$, with $L\in W$ avoiding the residual points and $U\in V$ avoiding the base points. These choices may be made over an extension, with the normalized heights unchanged. Specialization of the Chow form is the product, with multiplicities, of the evaluations of $L+tU$ on the slice, up to a nonzero scalar. Its order at $t=0$ is exactly $r$. Thus the original support contains a monomial with at most $r$ expensive factors. In detail, every expensive factor in this specialization contributes one $t$. Cheap factors may also contribute $t$, so an order-$r$ term requires at most $r$ expensive factors. A vertex minimizing expensive degree attains the same minimum. Inserting it in (2) gives

$$
h_Z\ \ge -A-\frac{r}{(D+1)\delta_Z}M-E_Z,\qquad
   0\le E_Z\le\tfrac12\log N . \tag{3}
$$

One can keep the entropy of the chosen vertex as $E_Z$. This argument tests the actual complete intersection with its multiplicities. Counting the base points set-theoretically would miss a nonreduced base scheme. [Chow–van der Waerden (1937), forms of intersection cycles](https://doi.org/10.1007/BF01571660) · [Bost–Gillet–Soulé (1994), §§4.3 and 5.4](https://www.ams.org/journals/jams/1994-07-04/S0894-0347-1994-1260106-X/S0894-0347-1994-1260106-X.pdf) · [Prior slice test for comparison](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4-companion/absolute-height.md)

For the family, (1) follows from the single verifiable upper bound

$$
T\frac{\sum_Z\delta_Z(A_Z+E_Z)+
                \sum_Z r_Z^{\rm base}M_Z/(D+1)}
              {\sum_Z\delta_Z}
 \ \le\ C_he. \tag{4}
$$

Here $r_Z^{\rm base}$ counts base intersection multiplicity, distinct from lattice rank. A uniform bound for the expensive directions at every point would pay their full cost. Formula (4) allows a thin exceptional part of a proper slice to carry those costs. In the existing parameter estimates the expensive term can grow with $\kappa/T$; its aggregate contribution in (4) must actually fit $e$. The existing global span and upper estimates for the Bergman kernel give no bound for these base multiplicities. If all proposed low-cost theta sections vanish on a positive-dimensional subscheme of the actual Chow image, their hyperplanes cannot supply such a proper zero-cycle. One would then need a direct estimate for the vertex weight in (2), a different subspace, or a proof on the image after accounting for the fixed divisor. A computation on the open Shimura variety does not measure that boundary contribution.

**An exact infinite test.** For $d\ge2$ take the smooth plane curve over $\mathbb Q$

$$
X_0X_2^{d-1}+ X_0^d+ X_1^d=0,
 \qquad W=\langle X_0,X_1\rangle .
$$

The three first derivatives have no common projective zero over characteristic zero. The only base point is $[0:0:1]$, which is simple in a generic $W$-slice. For two hyperplanes with coefficients $U,V$, put $B_{ij}=U_iV_j-U_jV_i$. Their intersection is $[B_{12}:-B_{02}:B_{01}]$. Replacing $U_2,V_2$ by $tU_2,tV_2$ gives the Chow polynomial

$$
t B_{12}B_{01}^{d-1}
 +t^d\bigl(B_{12}^d+(-B_{02})^d\bigr).
$$

Thus the minimum expensive degree is exactly one and $q=2d$. With orthogonal coordinate directions of heights $0,0,M$ the bound costs $M/(2d)$, compared with $M/2$ for a criterion that budgets one entire expensive hyperplane among two. For a nonorthogonal global basis (3) still has the entropy allowance. These curves demonstrate the numerical gain on genuine smooth projective images. They are independent of the moving Shimura varieties.

**Calibration test.** Multiply every archimedean norm on $V$ by $e^c$ and retain the finite lattices. Every section height increases by $c$. A $q$-homogeneous Chow form evaluated on the metric unit spheres acquires the factor $e^{-qc}$, so $h_Z$ decreases by $c$. Chow semistability, the Newton support, algebraic base points and their multiplicities all persist. Consequently (3) requires a bound on the absolute section costs as well as the fraction $r/q$. This example constrains the inference from algebraic data alone. It does not assert that the actual Petersson metrics have arbitrary rescalings. [Zhang (1996), semistable varieties and the Chow metric](https://www.numdam.org/item/CM_1996__104_1_77_0/) · [Maculan (2014 preprint), heights on GIT quotients](https://arxiv.org/abs/1411.6786)

## 5. Latest replacements tested and residual claims

Bruinier–Howard compute a self-intersection for the Hodge line on an integral $\mathrm{GU}(n-1,1)$ model. Guo's three-paper construction over CM fields substantially enlarges the historical comparison. Part III, first posted 17 June 2026 and revised 9 October, Theorem 1.1 assumes the lattice, Schwartz and arithmetic local data of Parts I–II and computes the modular height of the canonical metrized line. Even if those data agree in a ball-signature special case, this line is not automatically the weight-$u_1$ flag section system with its finite rule lattice and Petersson coefficient metric. A direct generic-fibre test is to move an intermediate line in a fixed two-dimensional Hodge block: the Hodge determinant is constant there, whereas the prescribed unequal adjacent weights have nonzero degree on that $\mathbb P^1$. Transport would need the missing mixed and vertical flag contributions, their norms and the uniform cost on all covers. [Bruinier–Howard (2021, revised 2024)](https://arxiv.org/abs/2105.11274v3) · [Guo I](https://arxiv.org/abs/2509.24363v4) · [Guo II](https://arxiv.org/abs/2606.18579v3) · [Guo III (October 2026), Theorem 1.1 and Appendix A](https://arxiv.org/html/2606.19158v4) · [Moving-flag comparison and finite budget](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4/mean-height.md)

The November 21 outline and Rubinstein's expositions are post-cutoff guides. Rubinstein's shortened-proof account deduces the inert-prime estimate in Steps 5–10 once the formal development's three theorems A, B and C are supplied; Steps 11–14 outline these inputs. His 9 December guide to the original proof, specialized to zeta, reduces its main inequality to thirteen hypotheses and gives a classical derivation of two separate character estimates. Neither exposition converts the remaining moving-height assertion into a pre-cutoff published theorem. A different lattice can still support an independent route if its own supplier is derived and its observable is sufficient for the endpoint. [November 21 outline](https://hexagonmath.org/pdf/2611.00812v1) · [Rubinstein's dated descriptions of the two reductions](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/index.html)

| Claim on the admitted moving family | Decision and next mathematical test |
| --- | --- |
| R02 and J-toric, all allowed primes and added split places | Reconstructed at the stated consumer by the transformed two-ideal expansion, normalized jets and valuation transfer. |
| Componentwise Bergman bound | Available on the prescribed admitted cover with its metric and quantitative parameters. |
| Absolute mean in (1) | The sufficient replacement (4) is derived. Exhibit a low-height space on each actual component, prove proper cutting and bound the degree-weighted base intersection costs and the actual archimedean frame allowance uniformly. A weighted subset of costly sections may suffice. |
| Geometric chain G31/J20 | Open in historical reconstruction. The original route also calls for fixed finite theta-test spanning, valuations for the normalized integral theta-jet lattice, and flat determinant-line calibration. Equation (4) targets only the signed Chow-height input. |
| G6–G7 after the geometric suppliers | Finite projection and scalar balancing are conditional deductions on the same family. Applying either to another family changes the observable. |

[Normalized theta-test span and valuations](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4/theta-test.md) · [Original covolume dependencies][join] · [Post-cutoff source used for locating claims][release]

## Replay

Read the following source locations by exact revision, or use the project archive's `project/files.tsv` to find each file's XZ block, byte offset, length and SHA-256. Decompress that block, take the indicated byte slice and check its hash. The inspected SHA-256 prefixes for `VpBounds.lean`, `HermSysHypOneLeLambdaZero.lean`, `IsHeightIffOfDegreeEq.lean` and the `ThirdPlaceSeries/TopCovolG.lean` file are respectively `6c3216ee1995`, `4759f0a59ebb`, `4af068aeaa3d` and `f29362501bf6`.

For a short exact numeric replay of the plane-curve identity, substitute $U=(1,1,0)$ and $V=(0,1,1)$; then $B_{12}=B_{01}=B_{02}=1$. The specialized expression is $t+[1+(-1)^d]t^d$. Since every nonspecialized term is divisible by $t$, its nonzero coefficient of $t$ after this substitution certifies order exactly one in the original polynomial for every $d\ge2$. The following needs only Python's standard library.

```python
from fractions import Fraction
for d in (2, 3, 4, 7, 32):
    coeff = {1: 1, d: 1 + (-1)**d}
    order = min(k for k, c in coeff.items() if c)
    assert order == 1
    print(d, order, Fraction(order, 2*d))
# 2 1 1/4; 3 1 1/6; 4 1 1/8; 7 1 1/14; 32 1 1/64
```

[vp]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/VpBounds.lean#L37
[den]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/VpBounds.lean#L69
[jet]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/JetAnalytic.lean#L239
[producer]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ToricDenominatorOfZetaDenominators.lean#L39
[special]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/ClassTermBoundBetaOfToricDenominator.lean#L122
[consume]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HeightLowerBoundGeneral.lean#L21
[join]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolG.lean#L39
[height]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/IsHeightIffOfDegreeEq.lean#L189
[harm]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/HermSysHypOneLeLambdaZero.lean#L73
[release]: https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005
