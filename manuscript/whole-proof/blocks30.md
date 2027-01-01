# G31 and J20 · Fixing pairs before the maps are known

**A sufficient rule on the original scale.** Fix any order of the $M$ words and put $s=x^{-CH}$ with $CH>0$ as at the indicated call. The order can be chosen by index alone. Set
$$
 K=\lceil M/18\rceil,\qquad m=\lceil 4096Ms/3\rceil .
$$
Make the first $K$ a block. Partition the remaining words into blocks of size $m$, merging any remainder into the last of these blocks. Take one orientation of each unordered pair within a block. **No pairs between blocks are needed.** This rule works for all sufficiently small $s$, before seeing individual ranks, maps, heights, slopes, energies or the later threshold. It gives the [scalar comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193) in [FrameF](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L258-L260) at [linkGLOBAL7_items](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L693-L721). The leading fraction is $1/324$, about 0.309% of unordered pairs. The finite correction can be large.

[Review 29](selection29.md) obtains a stronger linear width bound from an order that depends on the heights. Here we retain the released logarithmic width cost. The additional pairs cost $O(s)$ as a fraction of all pairs. For a fixed first block of this size, the order of this correction is necessary on some reduced inputs, even if the extra pairs can be placed arbitrarily.

These are new deductions under specified inputs. For [the other rank use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1462) and [the stronger field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L142-L156) retain their own assumptions. This does not prove the existence of the period data or assign a historical source for the whole inference.

## Data retained from the proof

Use the [order of choices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CountsIrreducibilityConstants.lean#L95-L101), [original choice of maps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L679-L689), [ambient and diagonal hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L145-L156), [ranks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L821-L852) and [share](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L858-L884) of the preceding reviews. In particular the [exact number of words](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L115-L122), [rank formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L95-L103) and [level interval](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L153-L160) give [these bounds](g31advance27.md) for $G=\Gamma^2$,
$$
 M=\lceil 3G/s\rceil,\quad
 (1-\tau)D_*/G\le d_i<\exp(1)D_*/G,\quad
 0<n_i\le d_i,\quad 1-n_i/d_i\le E^2 .
$$
Here $d_i,n_i$ are full and retained ranks. We have $P\le(1+E)D_*$ and $Q\ge(1-\delta)P>0$, $0\le\delta<1$. All small errors $E,\tau,\theta$ are smaller than every power of $s$ eventually, uniformly on the fibre. As in Review 29 we assume the [two norm estimates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L464-L517), [matrix identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1097-L1110) and signed excess (1) there at most zero **separately in each block**, with the sum and its denominator restricted to that block. Individual bounds from the [main-row estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L381-L398) suffice. An inequality only on the sum of all excesses would not by itself justify using one block separately.

Take $G\ge1$ as on the large scale. Then $M\ge3/s$, $m/M\le4096s/3+1/M$, and eventually $K\ge m$ and $M-K\ge m$. With $B$ running over blocks after the first,
$$
 \frac{\binom K2+\sum_B\binom{|B|}2}{\binom M2}
 \le\frac{K(K-1)+(M-K)(2m-2)}{M(M-1)}
 =1/324+O(s).
$$
The actual finite number is computed by the left side. This bound is asymptotic and gives no runtime estimate for the full formal proof.

## How the two sizes handle the same threshold

Use the [original pooled mean and width](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L127-L135) $S,u$. For any admissible $L=HH>0$ put $a=u/(L+u)$ and
$$
 W(a)=4a\log(1/a)/(1-a),\qquad W(0)=0 .
$$
For $0\le t\le L$ let $q(t)$ be the discarded target count at $S-t$ divided by $P$, and $j_i(t)$ the discarded source count. Write $q$ without argument for its interval average and $\bar j_i$ for the analogous averages. Set $R_B=\sum_{i\in B}d_i$, $R=\sum_i d_i$, $b_B=\sum_{i\in B}\bar j_i/R_B$. Each [source label](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L275) $z$ contributes at most $(S+u-z)/(L+u)$ to the discarded average. Its numerator summed over retained source labels is exactly $u\sum_i n_i$. Hence
$$
 \sum_B R_B b_B/R\le a,\qquad 0\le b_B\le1
$$
where the sum now includes the first block $I$. In particular
$$
 b_I\le a R/R_I\le a(1+17\exp(1)/(1-\tau)).
$$
The parenthesis is strictly below 48 eventually, even after division by $1-E$. The use of the upper rank estimate here matters.

For each block take $H_B=\sum_{i\in B}F_iF_i^*/R_B$ with the original weighted full matrices, and $\eta_B=P\operatorname{tr}(H_B^2)/(\operatorname{tr}H_B)^2-1$. The [trace calculation](selection29.md) used no ordering in (2). For every fixed $j>0$ it gives
$$
 0\le\eta_B\le G/|B|+o(s^j),\quad
 \eta_I\le 6s+o(s^j),\quad
 \max_B\eta_B\le1/4096+o(1).
$$
The [step inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) and centered projection estimate from that calculation, before using any prefix inequality, give
$$
 q-\sqrt{\eta_B q(1-q)}\le \beta_B=\frac{b_B+E+E^2}{1-E},\quad
 q\le\beta_B+\sqrt{\eta_B}/2,\quad q\le\frac{\eta_B+2\beta_B}{1+\eta_B}.
$$
The same $q$ occurs in **every** block. We need no claim of orthogonality between blocks.

1. For $0\le a\le e^{-24}$ use the last inequality on $I$. Its constant part is at most $6s$ eventually because $(1-6s)\eta_I+2(E+E^2)/(1-E)\le6s-36s^2+o(s^2)$. Its remaining part is at most $96a\le W(a)$.
2. For $e^{-24}\le a\le e^{-12}$ use the middle inequality on $I$. The coefficient of $a$ in $\beta_I$ is bounded strictly below 48 by a fixed margin. The other terms tend to zero uniformly. Since $a\ge e^{-24}$ and $W(a)\ge48a$, this gives $q\le W(a)$ eventually.
3. For $e^{-12}\le a<1$ average the last bound with weights $R_B/R$, dropping its denominator. This gives $q\le1/4096+2a+o(1)$, regardless of the number of blocks. In fact $W(a)-2a$ is increasing since $-\log a-(1-a)\ge(1-a)^2/2$ gives $W'(a)\ge2$. At the lower endpoint the difference exceeds $46e^{-12}>1/4096$.

Thus $q\le6s+W(a)$ uniformly for all $L$. Every target label is at least $S-L$, so $Q(S-\mu_C)\le PLq$. Since $LW(a)=4u\log(1+L/u)$ with the zero-width convention, take the scalar witnesses $6s,0$ in the release. No subtraction of $\log M$ is needed. The proof uses the original diagonal error up to the last step. No selection depends on knowing which of the three cases occurs.

## Two different lower tests

The [coloring obstruction](selection29.md) already gives the leading lower bound $1/324$ in the reduced pair-test model. It applies here since a fixed graph has less information than an adaptive test. The following second obstruction explains why the extra blocks are useful. It concerns designs with a prescribed first clique. It gives no second-order optimum over all graphs.

Let $p$ be a sufficiently large prime, $P=p+1=Q=D_*=G$, $N=P^2-P+1$, $M=9P^2$, $s=3P/M$, $K=\lceil M/18\rceil$. Take $\delta=0$, no omitted pairs among the tests and all ranks one. Fix the first $K$ and allow any tests there. Even with **every cross pair** between the first block and the rest, fewer than $MP/2000$ edges internal to the rest cannot suffice uniformly. The assertion is about graphs fixed before the heights.

Mark the first $K$ and every other vertex of degree at least $h=\lfloor P/8\rfloor$ in the graph induced by the rest. The marked fraction $\alpha$ satisfies
$$
 1/18\le\alpha\le K/M+P/(1000h)<1/15
$$
eventually. Hence $\alpha M<N$. Greedily color the unmarked vertices in $h$ colors, possible since their degree among themselves is less than $h$.

Use $N$ [Singer columns](g31advance27.md) in **all $P$ coordinates**, assigning distinct ones to marked vertices. Give unmarked vertices the corresponding vectors among the first $h$ coordinate axes. On a tested pair the normalized squared inner product multiplied by $P$ equals $(P-1)/P$ for two marked vertices, 1 for a mixed pair and 0 for two unmarked vertices. Use that number for the single row in the reduced energy test. Every tested pair passes in either direction and diagonal errors vanish.

Here is an integral realization with those normalized columns. Over $\mathbb Q(\zeta_N)$ take free standard sources and a target (the dual in the release) with [metric frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianLattices/StatementMaj.lean#L66-L81) equal to 1 on the first $h$ axes and $1/D$ on the rest, $D>1$ an integer. Write $Z=2\log D$. For marked vertices take the unnormalized integral character columns and **multiply their first $h$ entries by $D$**. The inverse target frame now gives every entry modulus $D$ at every infinite place. Weights $1/(PD^2)$ for marked and 1 for unmarked give the columns above, with [map heights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementPl.lean#L55-L71) $Z+\log P$ and 0. Omitting the integer multiplier would spoil the mixed-pair calculation.

The target mean is $-(1-h/P)Z$ and its minimum is $-Z$. Indeed the [covolume proof](subset28.md) now uses at least $\max(0,j-h)$ stretched coordinates in every nonzero rank-$j$ coordinate minor, giving the same minimum bound via the [quotient formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/Statement.lean#L26-L34). A stretched coordinate quotient attains it. With $u=-S=\alpha(Z+\log P)$, take $L=Z-u$, positive for large $D$. Even allowing $\log M$, the released inequality would imply
$$
 (1-h/P)Z\le \log M+u+4u\log(Z/u)+6s(Z-u).
$$
First let $D$ tend to infinity with $P$ fixed. The right side divided by $Z$ tends to $\alpha+4\alpha\log(1/\alpha)+6s(1-\alpha)$, at most $(1+4\log 15)/15+6s$ by monotonicity on this range. This is strictly below $7/8$ for large $P$. The left side divided by $Z$ is at least $7/8$. Thus the required extra edges can be of order $MP$, a fraction of order $s$. These examples do not assert realization by the automorphic family. [Exact tests](blocks30.py) check the inequalities, including finite $D$ and the change of metric.
