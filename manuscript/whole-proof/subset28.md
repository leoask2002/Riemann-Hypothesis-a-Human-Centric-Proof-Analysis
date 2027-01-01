# G31 and J20 · How many words need pair estimates?

**New sufficient condition.** One can prove the [scalar comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193) required by [the frame field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L258-L260) at [the original consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L693-L721) using pair estimates on just a subset of the words. A fixed **10% of the retained dimensions** suffices when the tested pairs meet the individual bound. More generally the limiting threshold for the fraction in this reduced argument is
$$
 r_0=0.0966496222\ldots,\qquad 4r_0\log(1/r_0)=1-r_0,\quad 0<r_0<1.
$$
This fraction itself suffices. In fact a bound of $r_0(1-5s)$ suffices at scale $s$. For any smaller proposed limiting threshold, examples with genuine integral maps defeat the comparison even with perfect diagonal control and no excess on the tested pairs. No optimality is asserted for the coefficient five.

This concerns the frame conclusion alone. We still require the [original choice of maps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L679-L689), [share](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L858-L884), [ranks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L821-L852) and [ambient and diagonal hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L145-L156). No construction of a good subset of the actual period data is claimed. Any estimates used for [the other rank calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1462) or [the stronger field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L142-L156) must be checked independently. The argument supplies no new historical grade.

## A test on the same point and scale

Use the notation and normalizations of [Review 27](g31advance27.md). In particular $s=x^{-CH}$, the number of words is $M=\lceil 3\Gamma^2/s\rceil$, and $d_i,n_i$ are their full and retained dimensions. Write $P,Q$ for the full and target ambient dimensions. We retain $P\le(1+E)D_*$, $Q\ge(1-\delta)P>0$ with $0\le\delta<1$, and
$$
 d_i\Gamma^2\ge(1-\tau)D_*,\qquad
 0\le 1-n_i/d_i\le E^2,\qquad
 \|F_i^*F_i-I\|_{\mathrm{HS}}\le E\sqrt{d_i}.
$$
Both $\tau,E$ and the off-diagonal comparison errors are smaller than any fixed power of $s$ eventually. These estimates use the [word count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L115-L122), [rank formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L95-L103) and [rank bands](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L28-L32).

At each point, select a subset $I$. Put $R=\sum_{i\in I}d_i$ and $R_0=\sum_i n_i$ over **all** words in the latter sum. Require $R\ge rR_0$ with $r=r_0(1-5s)$. In particular retaining that fraction of the $n_i$ suffices. Among pairs in $I$, omit an unordered set $U$ and test one orientation of each remaining pair, forming $\mathcal T$. Pairs touching the complement of $I$ carry no charge. Use the [scalar sums](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/ThmSOwn.lean#L891-L921) $m_{ij}$ with the original normalization and the original [matrix identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1088-L1107) and [two norm estimates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L464-L517) on the tested orientations. It suffices that
$$
 B=\frac{D_*}{R^2}\left(R+2\sum_{\{i,j\}\in U}\sqrt{d_i d_j}\right),\qquad
 V=\frac{2}{R^2}\sum_{(i,j)\in\mathcal T}d_i d_j(m_{ij}-A),\qquad
 B+V\le6s. \tag{1}
$$
As before $A=(1+b^{-7})e^{b^{-14}}$, $b=\exp(x^\varepsilon)$. The sums defining $m_{ij}$ have nonnegative row energies. Equivalently require (1) for every finite prefix with the same $I,U$ and directions. The selection can vary with the point. The fraction rule and sufficiently late threshold must work across the fibre.

If $U$ is empty, $R_0\ge(1-E^2)(1-\tau)MD_*/\Gamma^2$ gives $B\le s/[3r(1-E^2)(1-\tau)]$. When $R/R_0\ge1/10$ (using $1/10$ for $r$ in this estimate) this leaves room even for $V\le 2.6s$ eventually. In the equal-rank case with $|I|/M=\alpha$ and mean exceptional degree $D$ inside $I$, $B\le(1+D)s/[3\alpha(1-\tau)]$. In particular one can omit **every** pair touching a set of nine tenths of the words when the remaining tenth is controlled with no excess and ranks agree. This exception pattern has unbounded mean degree on the full graph. [The uniform-weight result](g31advance27.md) still gives a different test, especially for widely distributed missing pairs.

## The average can change while the required slopes stay fixed

Use
$$
 H=\frac1R\sum_{i\in I}F_iF_i^*,\quad T=\operatorname{tr}H,\quad
 1+\eta=P\operatorname{tr}(H^2)/T^2.
$$
Here $1-E\le T\le1+E$. Cauchy–Schwarz charges each ordered untested pair at most $(1+E)^2\sqrt{d_i d_j}$ before normalization, including the diagonal. The tangent estimate in [Review 27](g31advance27.md) following the [closing inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L206-L209) bounds the tested terms by $1+\theta+\lambda(m_{ij}-A)$ after normalizing by $d_i d_j/D_*$, where $\theta$ and $\lambda-1$ decay faster than any power of $s$. Matrix symmetry allows the one orientation. Thus
$$
 1+\eta\le\frac{1+E}{(1-E)^2}
 \left[1+\theta+\lambda V+(1+E)^2 B\right]
 \le 1+6s+o(s^2).
$$
Indeed $V\ge-A$ and (1) give $B=O(1)$ and $|V|=O(1)$. We did not average the labels over $I$.

Write $S,u$ for the [original pooled mean and width](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L127-L135) and fix any admissible $L=HH>0$. Set $a=u/(L+u)$. For threshold $S-t$, $0\le t\le L$, let $j_i(t)$ count the discarded source labels in word $i$ and $q(t)$ count the discarded target labels divided by $P$. Use bars for interval means. Each [source label](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L275) $x$ satisfies $x\le S+u$, hence
$$
 \min(L,(S-x)_+)\le L(S+u-x)/(L+u),\qquad
 R^{-1}\sum_{i\in I}\bar j_i\le R_0a/R\le a/r .
$$
The middle step bounds a nonnegative partial sum by the **full** sum where the mean is known. By [step inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) and [coordinate passage](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L68-L112) the discarded target projector $\Pi$ satisfies $\operatorname{tr}(\Pi F_iF_i^*)\le d_i(E+E^2)+j_i$. Centering both $\Pi$ and $H$ as in Review 27, then averaging and using concavity gives
$$
 \bar q-\sqrt{\eta\bar q(1-\bar q)}\le\beta=(E+E^2+a/r)/(1-E).
$$
We need both upper bounds
$$
 \bar q\le \min\big(1,\ \beta+\sqrt\eta/2,\ (\eta+2\beta)/(1+\eta)\big). \tag{2}
$$
The last follows by squaring when $\bar q>\beta$. Otherwise use $\bar q\le\min(1,\beta)$.

Define $W(a)=4a\log(1/a)/(1-a)$, with $W(0)=0$. This increases from 0 to 4, since $-\log a>1-a$, while $W(a)/a$ decreases since $(1-a)/a>-\log a$. This proves uniqueness of $r_0$. We claim $\bar q\le6s+W(a)$ uniformly in $L$.

* For $a\ge r_0$ use $\bar q\le1$.
* For $e^{-6}\le a\le r_0-\epsilon$ and fixed small $\epsilon>0$, $W(a)-a/r_0$ has a positive minimum by strict monotonicity of $W(a)/a$. The middle estimate of (2) is $a/r_0+O(\sqrt s)$, which suffices eventually.
* For $r_0-\epsilon\le a<r_0$, put $\xi=1-a/r_0$ and $t=1-\bar q$. By differentiation $r_0 W'(r_0)=(1-4r_0)/(1-r_0)<7/10$, so choose $\epsilon$ small enough for $W(a)\ge1-7\xi/10$. The unsquared centered inequality gives $\xi\le t+\sqrt{\eta t}+5s+o(s)$ since $(1-\xi)/(1-5s)\le1-\xi+5s+O(s^2)$. Completing the square gives
$
 \bar q-W(a)\le -0.3t+0.7\sqrt{\eta t}+3.5s+o(s)
 \le (49/120)\eta+3.5s+o(s)\le 5.95s+o(s).
$
* For $0\le a<e^{-6}$ use the last estimate of (2). Its constant part $(\eta+2(E+E^2)/(1-E))/(1+\eta)$ is at most $6s$ eventually, since $(1-6s)(1+\eta)\le1-36s^2+o(s^2)$. Its remaining part is at most $2a/[r(1-E)]\le24a\le W(a)$ eventually. Here $0.096<r_0<0.097$, by substitution, so eventually $r>1/12$.

Since $Q(S-\mu_C)\le PL\bar q$, we get the release inequality even before subtracting $\log M$. Indeed $LW(a)=4u\log(1+L/u)$ with the zero-width interpretation in Lean. Take the scalar witnesses $\eta_{\rm witness}=6s$ and $e_{\rm witness}=0$. The actual diagonal error remains in the proof.

## A lower test with the original logarithmic allowance

For the lower test fix $0<r<r_0$ independently of the scale. For a large prime $p$, take $d=p+1$, $N=p^2+p+1$, $P=Q=D_*=d+1$, $M=\lfloor N/r\rfloor$, $\Gamma^2=P$, $s=3P/M$ and every $d_i=n_i=1$. Use the $N$ distinct Singer columns of [Review 27](g31advance27.md) as the tested set, so $\alpha=N/M\ge r$ tends to $r$. Their normalized pair energy is $1-1/d^2$. Take $U$ empty and use that energy as $m_{ij}$ in the reduced scalar test. All other words map to the final coordinate. The tested fraction has $B=P/N$ and $V\le0$. For $r>1/18$ this already meets (1). To rule out any lower proposed threshold $r'\le1/18$, take $r$ strictly between $1/18$ and $r_0$ instead. This separates the width obstruction from a failure of the trace budget.

Over $\mathbb Q(\zeta_N)$ take standard free source lattices and the free target (the dual in the release) with [metric frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianLattices/StatementMaj.lean#L66-L81) $\operatorname{diag}(e^{-Z/2},\ldots,e^{-Z/2},1)$. Use the unnormalized integral columns and the final unit vectors, with identity source frames and coordinate inclusions. The [map heights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementPl.lean#L55-L71) are $Z+\log d$ and 0. Weights $e^{-Z}/d$ and 1 give the stated unit columns. In the [released slope convention](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/Statement.lean#L19-L27) the target mean is $-dZ/P$ and the minimum is $-Z$. For the latter compare with the lattice having every direction stretched by $e^{Z/2}$. On a rank-$j$ submodule the actual covolume dominates the standard covolume to power $j$ times $\exp([K:\mathbb Q] (j-1)Z/2)$ by projecting to $j$ independent coordinates, of which at most one is unstretched. The [quotient formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/Statement.lean#L26-L34) then gives the lower bound $-Z$ on every nonzero quotient. Projection onto a stretched coordinate attains it.

Thus $S=-\alpha(Z+\log d)$, $u=-S$ and $L=Z-u>0$ for large $Z$. With $\delta=0$, the conclusion would require
$$
 dZ/P-u\le\log M+4u\log(Z/u)+6s(Z-u).
$$
Take $Z\to\infty$ first and then $p\to\infty$. This would give $1-r\le4r\log(1/r)$, false. The [finite tests](subset28.py) also give explicit failures with the $\log M$ term present. This shows sharpness of the limiting fraction for this reduced comparison. It does not construct the automorphic family or refute its estimates.
