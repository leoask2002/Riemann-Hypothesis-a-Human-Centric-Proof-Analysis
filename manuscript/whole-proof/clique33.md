# G31 and J20 · One fixed set of words at the character comparison

**Conditional result on the original inputs.** Put $s=x^{-C_H}$, $G=\Gamma^2\ge1$, $M=\lceil3G/s\rceil$ as in [Review 31](frame31.md). Use $C=e_{\rm Div}+e_{\rm Loss}+3$ and fix $C,C_H,\varepsilon$ with $\varepsilon>0$. At the [pointwise comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37-L72) one can choose **one set by index alone**, before seeing the maps, ranks or heights. For this use only, the fraction of unordered word pairs requiring a comparison is at most
$$
  (1/36+o(1))x^{-6-2(C+1769/200)\varepsilon}.
$$
No such pairs are necessary if $C_H\le 3+(C+1769/200)\varepsilon$. At the final [window bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L48-L74) the fraction can be reduced further. These statements retain the original diagonal, rank, height, projection, arithmetic and character inputs at the same points. The number of words can still be enormous.

[Review 31](frame31.md) requires a bound relative to the pooled mean. Here the arithmetic input gives a **common lower bound for each adjusted mean**. We use this lower bound in the projection argument. The earlier obstruction for a fixed graph concerns the stronger comparison with the pooled mean. We change the proof at the consumer and make no claim to construct [the full frame field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193) or [the full linkage](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L142-L156). In particular retain [the other rank use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1462). A replacement of the proof of an inequality need not provide an inhabitant of [the original conjunction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19).

## A common threshold without seeing the heights

Work at one translate and its original [word data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L464-L504). Keep the [actual heights and slopes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L63-L81), [DIV, initial slopes and height budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L113-L163), [quotient, count and loss bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L15-L54) and [window sizes and constants](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L16-L52). Let $H=x^{C_H}b$, $C_H=c_{\rm HH}>0$, $V=\mathrm{MLo5}$ and
$$
 S_0=\mathrm{Ga}+\mu_C-\mathrm{Main}-\mathrm{K0v5}-V,\qquad
 U=c_{\rm Slope}n_Ta\,\mathrm{La}(2+m/k)+c_{\rm Sl1}mB_0+V .
$$
Here $k$ is the level parameter and $m$ the number of lifts. The [arithmetic identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L105-L111) gives $\mathrm{K5v5}=\mathrm{Main}+\mathrm{K0v5}$. For **every** word $i$,
$$
 \mu_{N,i}-h_i\ge S_0,\qquad
 0\le \mu_{\max N,i}-\mu_{N,i}\le U.
 \tag{1}
$$
Indeed $\mathrm{Lo5}_i\le V$ pointwise by the upper count and IO bound, since both coefficients are nonnegative. The [calculation before averaging](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L50-L66) uses the lower count, DIV, the upper bound for $E_i$, the initial mean lower bound and lower quotient to give $\mu_{N,i}-h_i\ge\mathrm{Ga}+\mu_C-\mathrm{K5v5}-\mathrm{Lo5}_i$. For the second inequality subtract the lower quotient estimate from the upper one **at the same word**. The gain, Fo and $E_i$ cancel. These two deductions do not spend the height variation, count variation or lower $E_i$ bound. Their upstream uses must still be checked separately.

The full rank-weighted mean is at least $S_0$. Thus $S_0-\mu_{\min C}\le H$ by the original height budget. For the projection argument only, raise the majorant to $h'_i=\mu_{N,i}-S_0\ge h_i$. The [integral map and height test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L679-L689) and [step inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) remain valid, since a larger majorant only shrinks each retained source step. The original heights are unchanged in the arithmetic comparisons. The adjusted source labels now have mean $S_0$ in **each** word and maximum at most $S_0+U$.

## One clique

Choose $s\le B<1$ and any
$$
 l=\lceil G/B\rceil
$$
words. If only the word count is visible, take $l=\lceil Ms/(3B)\rceil$ instead. Since $G\le Ms/3<G+s/3$, this retains $G/l\le B$ and the same asymptotic fractions when $B\to0$. Eventually $l\le M$. Use the packet, diagonal and rank assumptions of [Review 29](selection29.md), with its signed excess (1) at most zero on one orientation of each pair inside this set, summed and normalized on this set only. The individual [main-row bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L381-L398) with the [numerical comparisons](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L525-L550) suffice. Neither the excess nor the diagonal assumption uses the raised majorants.

In detail, write $d_i,n_i$ for full and retained ranks, $P,Q_c$ for ambient and target dimensions. We have $Q_c\ge(1-\bar\delta)P>0$. As in [the trace calculation](selection29.md), let $\eta$ be the centered defect of the sum of the selected full frame operators. Its estimate (2) used no ordering of means. Thus $\eta\le G/l+o(s^j)\le B+o(s^j)$ uniformly for every fixed $j>0$. Here and below use the original errors $E,\theta,\tau$ smaller than every fixed power of $s$.

At threshold $S_0-t$ for $0\le t\le H$, average over $t$ and let $q$ be the averaged discarded target count divided by $P$. Each source label $z$ contributes $\min(H,(S_0-z)_+)/H\le (S_0+U-z)/(H+U)$. By (1) with the raised majorants, the averaged discarded source count divided by $\sum_{i\ {\rm selected}}d_i$ is at most $v=U/(H+U)$. The [centered projection estimate](g31advance27.md) gives
$$
 q-\sqrt{\eta q(1-q)}\le \beta=(v+E+E^2)/(1-E),\qquad
 q\le(\eta+2\beta)/(1+\eta)\le B+2v .
$$
For the middle inequality square when $q>\beta$, otherwise use $q\le1$ as well. The last bound follows from $(1-B)\eta-B+O(E)\le -B^2+o(s^2)<0$. Since every target label is at least $S_0-H$, $Q_c(S_0-\mu_C)\le PHq$. Consequently
$$
 \mathrm{gapA}=\mathrm{ASK}-\mathrm{Main}
 \le \mathrm{K0v5}+\mathrm{LoP}+V+
 \frac{BH+2U}{1-\bar\delta} .
 \tag{2}
$$
Use the [arithmetic identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L45-L52) and $\mathrm{ASK}-\mathrm{Ga}\le\mathrm{LoP}$. If $B\ge1$, (2) follows at once from $S_0-\mu_C\le H$ without pair estimates. For the earlier coefficient $B=x^{1+\varepsilon}s\to0$, this reasoning already gives a fraction at most $(1/9+o(1))x^{-2-2\varepsilon}$ by counting $\binom l2/\binom M2$.

## Spending the actual error allowance

Set $y=x^\varepsilon$, $D=\max(1,e_{\rm Div},e_{\rm Loss})$, $T=\mathrm{ErrText}$ and $J=$ [the larger bracket](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L133-L135). The [size identifications](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L250-L262) give
$$
 n_Ta\le T\le J,\qquad J\ge 2nm^2by,\qquad n=|H_{\rm group}|.
$$
Under [ErrWindows0 and LargeX](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L16-L52), the terms of (2) apart from $BH/(1-\bar\delta)$ total at most
$$
 (25K^2+46K+5)y^D T\le y^C T/(8y).
 \tag{3}
$$
For clarity, the respective upper bounds in units of $y^D T$ are
$$
 \mathrm{K0v5}\le12K,\quad \mathrm{LoP}\le K,\quad
 V\le5K^2+K+1,\quad U\le7K+5K^2+K+1 .
$$
Indeed $m\le x$, $m\le k$, $mb\le a$, $\sum a_t\le2n_Ta$, $\mathrm{La},L\le2y$, $kb'\le a$, $X''\le a$ and $T\ge1$. In [K0v5](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L17-L29) the count, division, exponent and slope costs give $4K,3K,K,4K$. In $V$ the level term uses $4K^2n_Ta(m^2/k)y$. Use $(1-\bar\delta)^{-1}\le2$, $y\ge200(1+K)^2$ and $C-D\ge2$ for (3).

Thus take
$$
 B=(1-\bar\delta)(1-1/(8y))y^C J/H .
$$
This gives $\mathrm{gapA}\le y^C J$, exactly what [the caller](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L48-L60) uses. It bypasses the last error-window test and the two middle steps of [ch_top](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L53-L72). No enlargement of the published final exponent is needed. Here [the deletion bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L498-L504) tends to zero. The [family sizes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/ShortIntervalPrimes.lean#L350-L366) give $n\ge x^{2+7.99\varepsilon}$ and $m\ge x^{1/2-0.0725\varepsilon}$. Hence
$$
 B\ge (2-o(1))s x^{3+(C+1769/200)\varepsilon}.
$$
One can replace $B$ by the explicit lower bound $2(1-\bar\delta)(1-1/(8y))s x^{3+(C+1769/200)\varepsilon}$, independent of the maps. If this tends to zero, the pair fraction is at most $(1+o(1))s^2/(9B^2)$ for this choice, proving the first estimate. Otherwise this lower bound eventually exceeds one.

## If only the final window is needed

Keep the common arithmetic subgroup, covering, characters, [remaining sizes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L279-L290) and the [retained-character estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L426-L440). At this use $C$ may be the common upper exponent $e_D+e_L+3$ of [CoreGm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L48-L74). Set
$$
 Z=x^{1/2} y^{C+4},\quad N=n_Tmb,\quad d=n_{T2}/n,\quad R=Nd Z/2.
$$
By [the character summation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283-L338) and $\mathrm{SigA}\le4o\sqrt x\,y$, with $o$ the fixed character order, it suffices to bound every required gap by
$$
 R-\tfrac12 Nd\,4(o+1)\sqrt x\,y-2N/x.
$$
This keeps the summation and replaces the last scalar call at [lines 440–442](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L440-L442). Under [the size inequalities](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L117), $J/N\le10\sqrt x\,y^{13/8}$. Indeed its expanded terms are bounded by $2\sqrt x\,y+2$, $4\sqrt x\,y^{13/8}$ and $2\sqrt x\,y^{9/8}$ using $xm\le k\le n^2\sqrt x/y$ and $n_T\ge n/(2y^{1/8})$. Since $d\ge1/y$, (3) costs at most $(5/2)y^{-19/8} R$. Dividing the other two deductions from $R$ by $R$ gives $4(o+1)y^{-C-3}$ and $4/(xd Z)$. These three fractions sum to at most $1/y$ eventually. Use
$$
 B=(1-\bar\delta)(1-1/y)R/H
 \ge \tfrac14(1-\bar\delta)(1-1/y)s x^{3+(C+4317/400)\varepsilon}.
$$
For this lower bound use $n_T\ge n/(2y^{1/8})$, $d\ge1/y$ and the same family sizes. Taking the explicit lower bound as coefficient therefore costs at most $(16/9+o(1))x^{-6-2(C+4317/400)\varepsilon}$ of the pairs when it tends to zero, and none when $C_H<3+(C+4317/400)\varepsilon$. At equality the bound tends to $1/4$ and the fraction is $O(s^2)$.

## With the more precise rank bands

On [the actual design](design-twenty-four.md#4-the-two-estimates-meet-at-one-index), the data at the chosen index give $n\ge x^2 y^8$, $m\ge\sqrt{x}\,y^{-1/16}$ and $d^{-1}=x^{o(1)}$. These are additional inputs compared with the wider bands above. In the pointwise estimate $J$ now supplies $8-2/16+1=71/8$ in place of $1769/200$. In the last estimate, fix any $\zeta>0$ and apply $d\ge y^{-\zeta}$ eventually for fixed $\varepsilon$. Since $n_T\ge n/(2y^{1/8})$, the exponent supplied by $R$ becomes $8-1/8-1/16+4-\zeta=189/16-\zeta$ in place of $4317/400$. Thus when $C_H<3+(C+189/16)\varepsilon$ one can choose $\zeta$ small enough to need no off-diagonal pairs for the last scalar comparison. The equality case at this improved endpoint does not follow.

## Test of the dependence on the coefficient

For the reduced projection argument, the order $s^2/B^2$ as $B\to0$ is sharp along some sequences. Use [the integral Singer example](selection29.md) for primes $p\to\infty$, $G=p+2$, $d_0=p+1$, $N_0=d_0^2-d_0+1$, $B=(1-1/G)/G$ and $s=o(B)$. For any graph with fewer than $\binom{N_0+1}2$ edges, greedy removal gives a coloring with $N_0$ colors. Use the same color columns in $d_0$ axes, leaving the last axis stretched by $e^{Z'/2}$. Every adjusted mean equals $S_0=-\log d_0$ and $U=0$. The target mean is $-Z'/G$ and the height budget $H=Z'-\log d_0$ suffices. Every tested pair passes, yet $S_0-\mu_C>BH$ for sufficiently large $Z'$ since $B<1/G$. The edge threshold as a fraction is $(1+o(1))s^2/(9B^2)$. This tests the projection estimate with a common lower bound, without claiming sharpness on arithmetic families.

[Finite checks](clique33.py) verify arithmetic, rank rounding, the projection inequalities, both exponents and the reduced obstruction. The synthetic arithmetic tests take $x=y^2$ to check the error algebra separately from the admissible scale and the actual growth of the family. The result still requires the maps in the selected set to act on the same target with all the indicated controls. No historical application of that whole construction follows.
