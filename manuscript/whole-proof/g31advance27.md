# G31 and J20 · A sharp allowance for missing pair estimates

**For the frame conclusion at the actual design, one orientation of a pair suffices. One can even leave both orientations unestimated on a graph of mean degree at most 17, including equality.** This allows vertices with arbitrarily many missing estimates. The other pairs can be tested by one sum over their signed scalar rows. In the reduced matrix and lattice comparison the constant 17 cannot be increased, even to $17+\epsilon$ for any fixed $\epsilon>0$.

The proof uses the observed word count and rank interval from [Review 24](design-twenty-four.md), the actual step inclusions and the scalar identities in [Review 26](g31scope26.md). It weakens the off-diagonal input to a particular frame calculation. All simultaneous choices, other geometric and arithmetic suppliers and independent uses of the estimates remain in force. This neither verifies those suppliers nor constructs a new family of periods.

## The application and the proposed test

In [linkGLOBAL7_items](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L693-L721) the quantity needed at lines 717–720 is [FrameF](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L258-L260). The [original off-diagonal route](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1348-L1381) passes through a bound for every ordered pair. We bypass that route to prove precisely [Frame_at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193) at each point. The resulting scalar parameters need not be the actual trace and diagonal errors. The [stronger LinkS field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L142-L156) is not recovered. The [other rank use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1462) still needs the diagonal data. This concerns the frame branch at [J20](j20-review.md), independently of the minor order.

Fix $\varepsilon,CH>0$ as in the selected design, take a sufficiently late scale $x$ and any point in its fibre. Use
$$
 s=x^{-CH},\quad E=\exp(-x^{\varepsilon/8}),\quad
 b=\exp(x^\varepsilon),\quad h=b^{-14},\quad
 A=(1+b^{-7})e^h,\quad\theta=b^{-6},\quad g=\exp(6b^{-7}).
$$
Write $P=D_{\rm all}$, $Q=D_{\rm rows}$, and $d_i,n_i$ for the full and retained dimensions of word $i$. For this design $CH=C.P.CF$, $\Gamma=\mathrm{GamL}$ and
$$
 M=\#\mathrm{Word}=\lceil3\Gamma^2/s\rceil,\qquad
 1-\tau\le d_i\Gamma^2/D_*<\exp(1),\qquad \tau=f2^{-k}.
 \tag{1}
$$
Use the [exact number of words](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L115-L122), [class-number rank formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L95-L103), [level definition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L157-L159) and [short interval](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L153-L160). The middle expression is $(T_i/T_i^*)^{fk}(1-T_i^{-k})^f$, with $T_i\ge2$ and $1\le T_i/T_i^*\le1+1/(fk)$. The [rank bands](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L28-L32) with $f=2n$ give $\tau=o(s^j)$ for every fixed $j>0$, uniformly over the point. This calculation uses more than a factor-three proviso.

Keep [the place, basis changes and integral maps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L679-L689). In their common coordinates use the full matrix $F_i$ including the square root of its positive weight and the isometric inclusion $V_i$ of the retained columns. Keep the [diagonal and ambient bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L145-L156), [rank identities](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L821-L852) and [share bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L858-L884),
$$
 P\le(1+E)D_*,\qquad Q\ge(1-\delta)P>0,\qquad
 \|F_i^*F_i-I\|_{\rm HS}\le E\sqrt{d_i},\qquad
 0\le\Delta_i=1-n_i/d_i\le E^2 .
$$
The first $Q$ rows of $F_iV_i$ represent the map up to a nonzero scalar. Neither dropping those scalars inside a trace nor projecting to the first rows before bounding the trace is justified.

Declare some unordered pairs exceptional. Let $D$ be the mean degree of this graph, twice its edge count divided by $M$. For each remaining unordered pair choose just one directed version $(i,j)$, and write $\mathcal T$ for these choices. On these orientations retain the packet identities and all estimates used for (1) and (1a) of [Review 26](g31scope26.md). With that normalization let $m_{ij}$ be the signed generic scalar sum divided by $d_i d_j/D_*$. Thus $m_{ij}=\alpha_{ij}\sum_{\rho\ge0} L_{ij}(\rho)$ with $\alpha_{ij}>0$ and nonnegative row energies. No identification of $m_{ij}$ with $m_{ji}$ is made.

**Sufficient test.** At every such point it suffices that
$$
 D\le17,\qquad
 v=\frac{2}{M^2}\sum_{(i,j)\in\mathcal T}(m_{ij}-A)
 \le \frac{17-D}{3}s .
 \tag{2}
$$
For example each tested orientation may have $m_{ij}\le A+(17-D)s/3$. Or in (2) replace $m_{ij}$ by $\alpha_{ij}\sum_{\rho<N}L_{ij}(\rho)$ and require the single inequality for every integer $N\ge1$. This is equivalent by monotone convergence on the finite set of pairs. Compare [the original finite-subset bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L1135-L1159) and [the norm identification in hypOwnS_off](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/ThmSOwn.lean#L891-L921). An exceptional pair has no signed-row price in (2). Its matrix is still controlled by the retained diagonal hypotheses.

## Why the endpoint survives

Put $A_i=F_iF_i^*$ and $H=M^{-1}\sum_i A_i/d_i$. Each word has the same weight in this average, even though the [released mean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L127-L135) uses the retained ranks. Write $T=\operatorname{tr}H$ and $\rho=P\operatorname{tr}(H^2)/T^2=1+\eta$. The diagonal estimates give $1-E\le T\le1+E$, $\eta\ge0$ and $\|A_i\|_{\rm HS}\le(1+E)\sqrt{d_i}$. For all pairs including the diagonal, Cauchy–Schwarz gives
$$
 k_{ij}=\frac{D_*\operatorname{tr}(A_i A_j)}{d_i d_j}
 \le\frac{(1+E)^2\Gamma^2}{1-\tau}.
$$
For tested pairs the [matrix identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1088-L1107) and [separate norm bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L464-L517) give the sharper estimate
$$
 k_{ji}=k_{ij}\le g(\sqrt{m_{ij}+2h}+\sqrt{2h})^2
 \le1+\theta+\lambda(m_{ij}-A),\qquad
 \lambda=g(1+\sqrt{2h/(A+2h)}).
$$
This is the tangent bound using [the closing inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L206-L209). Only the matrix entry is symmetric. The diagonal and exceptions together occupy $(1+D)M$ ordered positions. Consequently
$$
 \rho\le
 \frac{1+E}{(1-E)^2}
 \left[
 (1+\theta)\left(1-\frac{1+D}{M}\right)
 +\lambda v+\frac{(1+E)^2}{1-\tau}\frac{(1+D)\Gamma^2}{M}
 \right]\le1+6s+o(s^2).
 \tag{3}
$$
Indeed use (2), $\Gamma^2/M\le s/3$ and the superpolynomial error bounds. All cutoffs can be uniform on the fibre.

To see why this suffices even at $D=17$, put $S=\mathrm{sFrame}$, $u=\mathrm{uFrame}$ and $z=S+u$. Let $L>0$ be **any** admissible $HH$, so the target minimum is at least $S-L$. For each word the [normalized slope labels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L275) $x_{ia}$ have maximum at most $z$ and pooled mean $S$ with each retained direction counted once. The target labels $y_a$ have mean $\mu_C$. These are the labels with field-degree multiplicity divided out, as in [the earlier step argument](lattice-later.md).

For threshold $S-t$, $0\le t\le L$, write $j_i(t)$ for the number of discarded labels in word $i$ and $q(t)$ for the number discarded in the target divided by **$P$**. A bar denotes the average over this interval. Since labels are discarded strictly below the threshold,
$$
 \overline{\frac1M\sum_i\frac{j_i}{d_i}}
 \le\frac{\sum_i n_i}{M\min_i d_i}\frac{u}{L+u}
 \le B\frac{u}{L+u},\qquad B=\frac{\exp(1)}{1-\tau}.
 \tag{4}
$$
Indeed $\min(L,(S-x)_+)\le L(z-x)/(L+u)$ for $x\le z$. This accounts for the change of weights without changing $S$ or $u$.

Let $\Pi$ project onto the orthogonal complement of the retained target step inside the first $Q$ rows, extended by zero. By [the step inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) and [coordinate passage](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L68-L112) it kills the images of the retained source steps. In the full $d_i$ coordinates take $R_i$ to project onto the complement of the isometric image under $V_i$ of the retained source step. Its rank is $d_i-n_i+j_i$. Thus $\Pi F_i=\Pi F_iR_i$, and
$$
 \operatorname{tr}(\Pi A_i)\le\operatorname{tr}(R_i F_i^*F_i)
 \le d_i(\Delta_i+E)+j_i .
$$
Center $H$ at $(T/P)I$ and $\Pi$ at $qI$. Their centered Hilbert–Schmidt norms are $T\sqrt{\eta/P}$ and $\sqrt{Pq(1-q)}$. Hence $q-\sqrt{\eta q(1-q)}\le\operatorname{tr}(\Pi H)/T$. Averaging and applying (4) and concavity yields
$$
 \bar q-\sqrt{\eta\bar q(1-\bar q)}
 \le \beta=\frac{E+E^2+B u/(L+u)}{1-E}.
$$
If $\bar q>\beta$, squaring gives $(1+\eta)\bar q^2\le(\eta+2\beta)\bar q-\beta^2$. If $\bar q\le\beta$, use $\bar q\le1$ as well. In both cases
$$
 \bar q\le\frac{\eta+2\beta}{1+\eta}\le 6s+\frac{6u}{L+u}.
 \tag{5}
$$
For the second inequality, $2B/(1-E)\le6$ eventually. The constant term is at most $6s$ exactly when $(1-6s)\rho\le1-2(E+E^2)/(1-E)$. By (3) the left side is at most $1-36s^2+o(s^2)$, while $E=o(s^2)$. This is where replacing $\eta/(1+\eta)$ by $\eta$ would lose the endpoint. In fact (2) can tolerate a further additive $(36-\xi)s^2$ on its right for any fixed $0<\xi<36$.

Now $Q(S-\mu_C)\le PL\bar q$, since all target labels are at least $S-L$. We also have $S-\mu_C\le L$. If $u>0$ and $L\le4u$, concavity gives $L\le4u\log(1+L/u)$. For $L\ge4u$, $6uL/(L+u)\le6u<4u\log 5$ when $u>0$. For $u=0$ the width term vanishes as in the totalized Lean expression. Therefore
$$
 \mu_C\ge S-\frac{4u\log(1+L/u)+6sL}{1-\delta}.
$$
Subtracting $\log M\ge0$ on the right gives the required comparison. Use $\eta_B=\eta_{\rm witness}=6s$ and $e_B=e_{\rm witness}=0$ in the scalar statements. This does not set the actual diagonal error to zero.

## Why 17 is sharp in this reduced comparison

Here is a test with genuine integral maps and normalized slopes. It uses the word count, rank interval and matrix bounds as numerical hypotheses. No identification with the special automorphic family, heights from the period argument, or packet parameters is asserted.

For a prime $p$ let $d=p+1$, $N=p^2+p+1=d^2-d+1$, $P=Q=D_*=d+1$, $\Gamma^2=P$. In the cyclic group $\mathbb F_{p^3}^{\,*}/\mathbb F_p^{\,*}$ of order $N$, select the $d$ lines in the trace-zero plane and write their exponents as $J\subset\mathbb Z/N$. Every nonzero difference occurs once. Indeed multiplication by a nonscalar cannot preserve this plane, since such an element generates the degree-three extension as an algebra. The plane and each nontrivial translate therefore meet in a unique line. This is Singer’s construction. For an earlier use of the difference property alone see Jánosik, Nádor, Nagy and Simon, arXiv 2601.14465v2, [Singer lemma and proof of the square bound](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/193088/source0.tex#L515-L527), archived 5 October 2026. They use a Sidon restriction and averaging over translates. That passage does not give the harmonic frame or its lattice cost and earns no new G31 or J20 grade.

Take the $N$ unit columns $d^{-1/2}((\zeta_N^{aj})_{j\in J},0)$ in $\mathbb C^P$, indexed by $a$ modulo $N$. For unequal $a,a'$ the squared modulus of the unnormalized inner product is $d-1$ by summing all nontrivial differences. Thus $k_{aa'}=P(d-1)/d^2<1$ for the unit columns, and $k_{aa}=P$. Use $l_a$ copies of each column, $M=\sum l_a$, $s=3P/M$ and $d_i=n_i=1$. Then (1) holds and the diagonal errors vanish. Only pairs within one group of copies are exceptional. The good matrix bound even holds with no excess. At the level of the scalar inequalities one may set $m_{ij}=k_{ij}$ with a single row energy on each tested orientation. This last assignment models the inequalities, without producing packet data.

Use $K=\mathbb Q(\zeta_N)$, which is totally complex. Give every source the unit lattice $\mathcal O_K$ and use $\mathcal O_K^P$ in the target. Take the unnormalized integral columns as maps and weights $1/d$. The auxiliary matrices are identities, the inclusions are identities and $\delta=0$. For a free parameter $Z>\log d$ choose the target metric frame $\operatorname{diag}(1,\ldots,1,e^{-Z/2})$ at every place. In the [realization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianLattices/StatementMaj.lean#L66-L81) the last coordinate is stretched by $e^{Z/2}$. Every image has last coordinate zero. Hence [the map heights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementPl.lean#L55-L71) are all $\log d$.

In the [slope convention](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/Statement.lean#L19-L27) the normalized mean of a standard free lattice is zero by the covolume $2^{-[K:\mathbb Q]/2}|\mathrm{disc}(K)|^{1/2}$ per coordinate. Source means and maxima are zero. The target mean is $-Z/P$ and its minimum is $-Z$. Indeed each rank-$r$ submodule projects injectively onto a sublattice of finite index in $r$ suitable coordinates. Orthogonal projection does not increase volume, so the submodule covolume is at least the standard covolume to the power $r$. A [saturated quotient](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/Statement.lean#L26-L34) of rank $P-r>0$ consequently has normalized slope at least $-Z/(P-r)$ by the covolume ratio. Keeping just the last coordinate as quotient attains $-Z$.

Thus $S=-\log d$, $u=0$, and $L=Z-\log d$ is admissible. Even the largest permitted coefficient $6s$ fails the scalar inequality for large $Z$ if
$$
 1/P>6s\quad\Longleftrightarrow\quad M>18P^2 .
$$
Indeed choose $(1/P-6s)Z>\log M+(1-6s)\log d$.

* With $l_a=19$ this happens for every prime $p\ge59$, since $19N-18P^2=d^2-55d+1$. The mean and maximum exceptional degree are both 18.
* With $l_a=18$ except on $r=\lceil 60N/d\rceil$ groups of size 19, for sufficiently large $p$ one still has $M=18N+r>18P^2$ since $P^2-N=3d$. The mean degree is $17+19r/M\to17$ from above. Consequently no larger fixed mean-degree allowance is guaranteed by the reduced hypotheses, even when every good pair has $k_{ij}<1$.

This obstruction tests the matrix and lattice comparison with its original logarithmic deduction. It says nothing adverse about the released estimates on all pairs. [Finite checks](g31advance27.py) verify the difference sets by integer arithmetic, the counts for repeated columns, a rational bound on the endpoint errors and samples of the discarded-rank inequalities.
