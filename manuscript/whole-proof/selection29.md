# G31 and J20 · Which pairs actually need a bound?

**A selection from the original data.** At each eligible point rank the $M$ words by decreasing
$$
 a_i=\mu(\mathrm{Nu}_i)-h_i.
$$
Take the first $K=\lceil M/18\rceil$ words, breaking ties arbitrarily. For the [scalar frame conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193) it suffices to check **one orientation of each pair within this prefix**. This uses at most $1/324+o(1)$ of all unordered pairs as $M$ grows. It works with unequal ranks. In the reduced comparison no smaller leading fraction of tested pairs can work uniformly, even allowing graphs other than cliques.

[Review 28](subset28.md) handled a subset with no information about which source means it contains. Its 9.665% threshold concerns dimensions for that question. Here the choice uses the actual [mean and width](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L127-L135) and the count is in words. In particular the test set is specified **before** looking at any pair energies or choosing the threshold $HH$.

This is a conditional deduction. The uniform all-pair suppliers of the release imply the tests by restriction. The calculation does not independently construct those suppliers. It isolates exactly which estimates are needed on this route to [the call in linkGLOBAL7_items](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L693-L721). Keep [the other rank use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1462) and the [stronger linkage requirement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L142-L156) separate.

## Use at one point

Keep the original [order of choices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CountsIrreducibilityConstants.lean#L95-L101), [place, integral maps and basis changes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L679-L689) and the [ambient and diagonal hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L145-L156). Use the notation of [Review 27](g31advance27.md). In particular $s=x^{-CH}$ tends to zero and $G=\Gamma^2$. The [word count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L115-L122), [rank formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L95-L103) and [level interval](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L153-L160) give
$$
 M=\lceil3G/s\rceil,\qquad d_i\ge(1-\tau)D_*/G,\quad 0<n_i\le d_i,\quad 1-n_i/d_i\le E^2.
$$
Here $d_i,n_i$ are full and retained ranks, $P\le(1+E)D_*$, $Q\ge(1-\delta)P>0$ with $0\le\delta<1$, and $E,\tau$ decay faster than every power of $s$ uniformly. Write $S=\sum_i n_i a_i/\sum_i n_i$ and $u$ for the released width. If $I$ is any nonempty prefix in decreasing order of $a_i$, its **retained-rank weighted** average is at least $S$. Indeed every retained label mean outside is at most the smallest selected mean. This uses only positivity of the ranks. A choice by the unadjusted slopes can reverse the inequality when heights differ.

Let $k=|I|$, $R=\sum_{i\in I}d_i$, $b=\exp(x^\varepsilon)$ and $A=(1+b^{-7})\exp(b^{-14})$. For every unordered pair in $I$ choose one direction. Retain the [packet identities](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1097-L1110) and [two norm estimates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L464-L517) for these choices. In the notation of [the scalar calculation](g31scope26.md), require only
$$
 V=\frac{2}{R^2}\sum_{(i,j)\text{ chosen}}d_i d_j(m_{ij}-A)\le0.
 \tag{1}
$$
Equivalently require (1) with all row sums stopped at the same arbitrary finite prefix. The row energies are nonnegative, the set of pairs is finite and the direction choices are fixed. The [main-row estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L381-L398) with the [numerical bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L525-L550) suffices term by term. This tests no pair across the boundary of $I$.

**Trace.** Write $F_i$ for the weighted full matrix, $H=R^{-1}\sum_{i\in I}F_iF_i^*$, $T=\operatorname{tr}H$, $1+\eta=P\operatorname{tr}(H^2)/T^2$. Then $1-E\le T\le1+E$ and $\eta\ge0$. For $i\ne j$ the tangent estimate of Review 27 bounds $D_*\operatorname{tr}(F_i F_i^* F_j F_j^*)/(d_i d_j)$ by $1+\theta+\lambda(m_{ij}-A)$, with common $\lambda>0$ and $\theta=b^{-6}$. Only the matrix trace is symmetric. For $i=j$ use $\|F_i^*F_i\|_{\rm HS}\le(1+E)\sqrt{d_i}$. Retaining the missing diagonal of the constant term gives
$$
 1+\eta\le\frac{1+E}{(1-E)^2}
 \left[(1+\theta)\left(1-\frac{\sum_{i\in I}d_i^2}{R^2}\right)
       +\lambda V+(1+E)^2\frac{D_*}{R}\right].
$$
Since $\sum d_i^2/R^2\ge1/k$ and $D_*/R\le G/[k(1-\tau)]$, whenever $G/k=O(1)$,
$$
 \eta\le (G-1)/k+o(s^j)\qquad\text{for each fixed }j>0.
 \tag{2}
$$
Taking $k=K$ gives $G/k\le6s$. A slightly smaller sufficient value is
$$
 k_*=\max\left(1,\left\lceil\frac{(G-1)_+(1-6s)(1+s^2)}{6s}\right\rceil\right)\le K .
$$
For all sufficiently small $s$, either choice has $G/k\le1+6s/[(1-6s)(1+s^2)]$. Thus
$$
 (1-6s)\eta\le6s/(1+s^2)+o(s^3).
 \tag{3}
$$

**From trace to slopes.** Take any admissible $L=HH>0$. At threshold $S-t$ for $0\le t\le L$ let $q(t)$ be the number of discarded target labels divided by $P$, $j_i(t)$ the discarded count in word $i$, and bars denote interval means. Each [source label](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L275) $z$ is at most $S+u$. The averaged discarded indicator is $\min(L,(S-z)_+)/L\le(S+u-z)/(L+u)$. Summing over the selected words gives
$$
 \frac{\sum_{i\in I}\bar j_i}{R}\le
 \frac{\sum_{i\in I} n_i(S+u-a_i)}{R(L+u)}
 \le \frac{u}{L+u}=:a .
$$
The prefix inequality removes the reciprocal dimension fraction from Review 28. The [step inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) in [these coordinates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L68-L112) gives $\operatorname{tr}(\Pi F_i F_i^*)\le j_i+d_i(E+E^2)$ for the discarded target projector. Indeed its restriction to the retained columns has rank at most $j_i$. Restoring the other columns costs at most $d_i-n_i$ more dimensions and the diagonal Hilbert–Schmidt error adds at most $Ed_i$. Center both $\Pi$ and $H$, apply Cauchy–Schwarz and then concavity of $\sqrt{q(1-q)}$. Thus
$$
 \bar q-\sqrt{\eta\bar q(1-\bar q)}\le\beta=(a+E+E^2)/(1-E),
 \qquad
 \bar q\le\min(1,(\eta+2\beta)/(1+\eta)).
$$
For the last bound square when $\bar q>\beta$ and drop the nonnegative $\beta^2$ term. Otherwise use $\min(1,\beta)$. In either case **$\bar q\le6s+2a$**. To see this take $a\le1$, subtract $(6s+2a)(1+\eta)$ from $\eta+2\beta$ and bound the difference by $(1-6s)\eta-6s+O(E)$, negative eventually by (3).

Every target label is at least $S-L$. Hence $Q(S-\mu_C)\le PL\bar q$ for the target mean $\mu_C$. We have proved the stronger estimate
$$
 S-\mu_C\le\frac{6sL+2uL/(L+u)}{1-\delta}.
$$
Since $\log(1+t)\ge t/(1+t)$ for $t\ge0$, the log term with coefficient four in the released comparison covers this width cost. For $u=0$ both costs vanish. The extra $\log M$ deduction is unnecessary. In [FrameF](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L258-L260) choose the two scalar allowances $6s,0$ uniformly on the fibre. The proof kept the actual diagonal error. No threshold or bound depends on which words break a tie.

## Why fewer pair tests can fail even if chosen adaptively

Use the [Singer construction and integral lattices](g31advance27.md) with prime $p>3$, $d=p+1$, $N=d^2-d+1$, $P=Q=D_*=G=d+1$, $M=18P^2+1$, $s=3P/M$ and all $d_i=n_i=1$. Take any graph of fewer than $\binom{N+1}{2}$ tested unordered pairs. Every nonempty subgraph has a vertex of degree below $N$, since minimum degree $N$ requires at least $N+1$ vertices and at least $\binom{N+1}{2}$ edges. Remove such vertices successively, then color in reverse order using at most $N$ colors.

Assign to each color one distinct unit Singer column in the first $d$ coordinates. On every tested edge the normalized energy is exactly $1-1/d^2$, whichever direction was requested. The diagonal errors vanish. In the reduced scalar comparison one row with that energy suffices. Consider a deterministic rule intended to certify the scalar conclusion from successful individual pair tests under the remaining reduced hypotheses. If it sees only the common word data, diagonal errors and the pair energies it requests, answer every new request with this same value. Any resulting transcript below the edge limit is realized by the coloring. This argument concerns tests which try to infer the bound from those successful comparisons. A rule inspecting the full columns or the target slopes has different information. The argument makes no sample complexity claim for a probabilistic estimator.

For clarity, over $\mathbb Q(\zeta_N)$ use the unnormalized integral columns with weight $1/d$, the standard source lattices, and a target whose last coordinate is stretched by $e^{Z/2}$. All heights are $\log d$, hence every source mean is $-\log d$ after adjustment, $u=0$, and all tie orders are eligible. The target mean is $-Z/P$, and its minimum is $-Z$ by the [covolume comparison](g31advance27.md). Take $L=Z-\log d$. Even with the full released allowance the conclusion fails when
$$
 (1/P-6s)Z>\log M+(1-6s)\log d,
$$
which is possible since $M>18P^2$. These are integral examples for the reduced hypotheses. No realization of the moving automorphic packets is claimed.

As $p$ grows, $\binom{N+1}{2}/\binom{M}{2}\to1/324$, and the upper construction uses $\binom{\lceil M/18\rceil}{2}/\binom{M}{2}\to1/324$. This establishes the leading fraction for the restricted test above. It gives no exact finite optimum. [The checks](selection29.py) include ties, unequal ranks, an incorrect ordering by unshifted means, prefix rounding, coloring and integral failures.
