# When does extra multiplicity pay for itself?

**All three comparisons have historical matches once the objects may change.** A coding theorem combines a sum over selected primes with an explicit price for every extra order of vanishing. A second application, to approximate common divisors, obtains several independent auxiliary polynomials from a single determinant. Two arithmetic geometry papers retain the actual passage from local jets to a signed global slope. These comparisons concern the logic of the estimates. They establish neither historical influence nor the estimates for the moving theta family.

## What changes at each step

| Target in the archived proof | What the comparison keeps | Two earlier applications |
|---|---|---|
| **G31** · [composed lifts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L55-L71) and [one observable and cost](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L35) | First preserve actual iterated theta operations. Then allow a power of a local ideal to realize the repeated arithmetic gain. | Gritsenko’s orthogonal forms, Guruswami–Sahai–Sudan’s decoding. Cohn–Heninger also retain the gain and the cost. |
| **J18** · [one arithmetic grid](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L57) and [a uniform section estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MemberBundlesLargeUnramifiedExponents.lean#L43) | Keep one integral lattice, its actual covolume and simultaneous independent short vectors. Allow the norm and section space to change. | Zhang–Cheng’s integer equations and Cohn–Heninger’s simultaneous auxiliary polynomials. |
| **J20** · [local minor divisibility](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132) and [signed global estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507) | Keep one evaluation map, its local orders and the sign of their contribution after summing over places. | Bost’s algebraicity argument and Chen’s hypersurface covering theorem. |

## G31 and J18 together in a decoding problem

Gritsenko differentiates transversely and restricts, feeding one lift into the next from $D_8$ to $D_2$. After $j$ steps the weight is $4+j$ and the domain dimension is $10-j$. The normalized first Fourier–Jacobi coefficient still contains a monomial with coefficient one. The tower exhibits a changing geometric price, while a growing common prime divisor cannot follow from this normalization. [Gritsenko, 2010, seed on p. 13](https://arxiv.org/pdf/1005.3753#page=13) and [proof of Corollary 3.4, p. 18](https://arxiv.org/pdf/1005.3753#page=18).

For an arithmetic comparison, consider a message $x$ encoded by residues at distinct primes $p_i$. The received symbols $r_i$ may contain errors. Guruswami, Sahai and Sudan construct a single small integer polynomial in the intersection of powers of $(p_i,X-r_i)$. If $x$ agrees at a position, evaluation there earns the corresponding power of $p_i$. Enough agreement forces an integer root. The authors count the local conditions and use lattice reduction for the algorithm. [FOCS 2000, §3.2, Theorem 3 and Lemmas 1–2, pp. 163–164](https://web.cs.ucla.edu/~sahai/work/web/2000%20Publications/GSS00.pdf#page=5) and [the algorithm, p. 166](https://web.cs.ucla.edu/~sahai/work/web/2000%20Publications/GSS00.pdf#page=8).

**A simultaneous version derived here.** Fix coefficient rank $n$, integer scale $M\ge1$, common multiplicity $1\le m\le n$ and $P=\prod_i p_i$. For $\deg c<n$, impose all the ideal conditions above and scale coefficient $c_j$ by $M^j$. In the integral triangular basis $(X-r_i)^j$, the entries with $j<m$ must be divisible by $p_i^{m-j}$. Thus each prime costs $1+2+\cdots+m$ powers. The indices multiply by the Chinese remainder theorem, giving the scaled lattice covolume

$$
V=M^{n(n-1)/2} P^{m(m+1)/2}.
$$

For the unit cube, the successive minima satisfy $1\le\lambda_1\le\cdots\le\lambda_n$ by integrality and $\prod_j\lambda_j\le V$ by [Minkowski’s second theorem, Henk’s proof, Theorem 1.3, p. 2](https://arxiv.org/pdf/math/0204158#page=2). Hence $\lambda_s^{n-s+1}\le V$. Choose $s$ independent polynomials with scaled sup norm at most $V^{1/(n-s+1)}$. For every integer $|x|\le M$, each has $|c(x)|\le nV^{1/(n-s+1)}$. If $S$ is the set of agreements, then $(\prod_{i\in S}p_i)^m\mid c(x)$. Consequently **all $s$ polynomials vanish** whenever

$$
\sum_{i\in S}\log p_i>\frac{A_s}{m}+B_s(m+1),\qquad
 A_s=\log n+\frac{n(n-1)\log M}{2(n-s+1)},\quad
 B_s=\frac{\log P}{2(n-s+1)}.
$$

Each order buys one copy of the prime sum. Its triangular cost becomes linear after division by $m$. The continuous minimum occurs at $\sqrt{A_s/B_s}$, clipped to $[1,n]$, with the two adjacent integers to check. This is an existence bound, separate from the paper’s algorithmic constants.

**Worked check.** Take primes $2,3,5,7,11$, $n=6$, $M=3$, $s=2$. For $m=1,2,3,4$ the exponentiated thresholds are $762.50,129.97,120.77,171.47$. The received word $(1,0,0,1,1)$ agrees with $x=1$ at $2,7,11$, with product $154$. Multiplicity three forces both polynomials to vanish at $1$. Multiplicity one gives no such guarantee.

**A published simultaneous application.** In approximate common divisor recovery, Cohn and Heninger make several polynomials divisible on evaluation by $p^k$ for an unknown $p\mid N$, $p\ge N^\beta$. In rank $d$, their equation (2.1) compares $\sqrt d\,2^{d/4}(\det L)^{1/(d+1-s)}$ with $N^{\beta k}$ for $s$ short basis vectors. The same denominator $d+1-s$ occurs above. They explicitly separate linear independence from the additional algebraic independence needed for their general recovery argument. [Cohn–Heninger, 2012 version, §2, pp. 7–9](https://arxiv.org/pdf/1108.2714#page=7).

## J18 and J20 on the same determinant

For a full row rank integer $b\times n$ matrix $A$, $b<n$, let $D$ be the positive gcd of its maximal minors. Zhang and Cheng identify the covolume of the integral kernel in its real span and obtain $n-b$ independent integer solutions $v_j$ satisfying

$$
\sum_j\log\|v_j\|_\infty
 \le \log\operatorname{covol}(\ker_{\mathbb Z}A)
 =\tfrac12\log\det(AA^\mathsf{T})-\sum_p v_p(D)\log p.
$$

This is their formulation of the [Bombieri–Vaaler estimate, 1983](https://doi.org/10.1007/BF01393823). For $A$ with rows $(1,1,1,1)$ and $5^h(0,1,2,3)$, $h\ge1$, the minors have gcd $5^h$ and the Gram determinant is $20\cdot5^{2h}$. The two terms cancel the entire $h\log5$. Independent solutions $(1,-2,1,0)$, $(0,1,-2,1)$ have sup norm product $4\le\sqrt{20}$. Dropping the finite term would manufacture growth on an unchanged kernel. [Zhang–Cheng, 2017, Theorems 2.4, 2.6 and 2.7, p. 3](https://arxiv.org/pdf/1707.05941#page=3).

**Two geometric uses of the sign.** Bost filters a generically injective map by vanishing order. The normalized degree of the source is bounded above by the sum, weighted by successive ranks, of maximal target slopes plus the heights of the induced maps. For a Zariski-dense formal germ and truncation sufficiently deep for the fixed degree, the maps are actual jets. A small finite-place norm contributes a negative logarithm. [Bost, 2001, Proposition 4.6, (4.14), p. 200](https://numdam.org/item/10.1007/s10240-001-8191-3.pdf#page=40) and [application (4.18), p. 203](https://numdam.org/item/10.1007/s10240-001-8191-3.pdf#page=43).

Chen applies the same sign to rational points sharing prescribed reductions modulo $\mathfrak p_j^{a_j}$ at distinct primes. For rank $r$ in degree $D$, injective evaluation would imply

$$
\frac{\widehat\mu(F_D)}D
 \le \sup_i h(P_i)+\frac{\log r}{2D}
 -\frac{\sum_j a_j Q_{x_j}(r)\log N\mathfrak p_j}{[K:\mathbb Q]Dr}.
$$

Here $Q_x(r)$ sums the first $r$ local orders, repeated with the graded multiplicities of the special fiber. At a smooth curve point these orders are $0,\ldots,r-1$. Violating the inequality produces a hypersurface containing the points without containing the variety. [Chen, 2012, Theorem 3.1, pp. 6–7](https://webusers.imj-prg.fr/~huayi.chen/Recherche/effunifII.pdf#page=6) and [Proposition 3.4 and proof, pp. 9–10](https://webusers.imj-prg.fr/~huayi.chen/Recherche/effunifII.pdf#page=9).

**Stopping point.** The coding comparison preserves a common lattice, repeated prime gain, opposing cost and square-root choice. Ideal powers impose nested conditions on one space. They supply no composition of differentiated theta kernels on changing hosts. The geometric comparisons require a calibrated starting degree and metrics. In particular the integral lower bound $\lambda_1\ge1$ used above need not hold in Petersson norm. The [common host, word and frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L106), absolute signed degree and simultaneous cusp estimates remain obligations of the original argument. The three structural matches leave that stricter test unchanged.
