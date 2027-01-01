# G31 and J20 · How few pairs can the downstream comparison use?

**A conditional estimate.** At [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L36-L296), keeping all other inputs, a fraction tending to zero of the unordered pairs can suffice for the scalar term. Under the [Review 30 hypotheses](blocks30.md), choose the pairs by index before seeing the ranks, maps, heights or the height threshold. The order of the fraction is sharp in the worst case of a reduced integral model with graphs fixed in advance. The lower test allows ranks to be known. It supplies no lower bound on the actual automorphic family.

This changes the coefficient **at one consumer**. Keep the [Review 30 estimate](blocks30.md) for the stronger [FrameF](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L258-L260), and keep [the other rank use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1462) and [the stronger field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L142-L156) separate. These deductions give no historical whole credit.

## Which coefficient is available?

Use $s=x^{-C_H}$ with $C_H>0$. By the [window calculation](paths30.md), the construction in [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L36-L296) lines 96–99, 158–168, 207–211 and 219–248 can use the [Frame_at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193) bound with any nonnegative coefficient
$$
 B\le K n_T x^{1+\varepsilon}s
$$
eventually, taking the local and upper parameters $B,0$. Keep the other [ErrWindows](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L43-L45) inputs, taking the fixed $K$ at least 1 and large enough for the other constants as in that calculation. Since $n_T\ge1$, one available choice is $B=x^{1+\varepsilon}s$. This choice is uniform over records. With $C_H\le1+\varepsilon$, $B\ge1$ already suffices without any pair estimate under the retained target slope and deletion hypotheses. Indeed $S-\mu_C\le L$ at each admissible height $L$, and $(1-\delta)^{-1}\ge1$.

Suppose $C_H>1+\varepsilon$. More generally take $B\to0$ with $H=\log(1/B)$ and $sH/B\to0$. Then one can use at most
$$
 \left(\frac{9\exp(1)}{64}+o(1)\right)\frac{s}{BH}
$$
of the unordered pairs. For the stated choice this is $O(x^{-1-\varepsilon}/\log x)$. If ranks may be read first, replace $\exp(1)$ by 1. The argument requires $sH/B\to0$, which fails for the original $6s$.

## Two groups with different block sizes

Retain the [exact number of words](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L115-L122), [rank formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L95-L103), [level interval](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L153-L160), [share](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L858-L884), [ambient and diagonal hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L145-L156), [matrix identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1097-L1110), [two norm estimates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L464-L517) and [step inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) as in [Review 30](blocks30.md). Thus $G=\Gamma^2\ge1$, $M=\lceil 3G/s\rceil$ and the full and retained ranks satisfy
$$
 (1-\tau)D_*/G\le d_i<\exp(1)D_*/G,\qquad
 0<n_i\le d_i,\qquad n_i/d_i\ge1-E^2 .
$$
The target dimensions satisfy $P\le(1+E)D_*$ and $Q\ge(1-\delta)P>0$, with $0\le\delta<1$. The small errors $E,\tau,\theta$ decay faster than every power of $s$, uniformly. Require the [signed excess](selection29.md) at most zero on **each block separately** for one orientation per internal pair, without omitted internal pairs. The individual [main-row estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L381-L398) suffices. No cross-block bound enters this calculation.

Put $A=H-3\log H$ and $\alpha=3\exp(1)/(8A)$. Use $k=\lceil\alpha M\rceil$ initial words and the remaining $M-k$ words as the two groups. For the rank variant set $\alpha=3/(8A)$ and take the $k$ largest full ranks first. Break ties by index. The minimum block sizes in the two groups are
$$
 m_1=\left\lceil\frac38(1+1/H)Ms/B\right\rceil,
 \qquad m_2=\left\lceil Ms/(BH^2)\right\rceil.
$$
For a group of size $t$ and minimum $m$, partition it as evenly as possible into $\lfloor t/m\rfloor$ blocks. In both groups $m\to\infty$ since $Ms\ge3$ and $BH^2\to0$. Also $m_1/k=O(sH/B)\to0$ and $m_2/(M-k)\to0$. Thus every block has size between $m$ and $(1+o(1))m$. The number of tested unordered pairs divided by $\binom M2$ is at most
$$
 (1+o(1))\frac{k m_1+(M-k)m_2}{M(M-1)}.
$$
Substitution gives the stated constants.

Use the [original pooled mean and width](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L127-L135) $S,u$. At an admissible $L>0$ write $a=u/(L+u)$ and $W(a)=4a\log(1/a)/(1-a)$ with $W(0)=0$. As in [Review 30](blocks30.md), average the discarded counts over thresholds $S-t$, $0\le t\le L$. Write $q$ for the target average divided by $P$, $b_J$ for the source average in block $J$ divided by its full rank $R_J$, and $R=\sum_J R_J$. The [source label](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L275) bound, centered trace and projection estimates there give
$$
 \sum_J R_J b_J\le Ra,\qquad
 q-\sqrt{\eta_J q(1-q)}\le\beta_J=\frac{b_J+E+E^2}{1-E},
 \qquad 0\le\eta_J\le G/|J|+o(s^j)
$$
for each fixed $j>0$, since $G/|J|=O(1)$. In particular the same $q$ works for all blocks. Using $\sqrt{\eta_J q}\le q/3+3\eta_J/4$ yields
$$
 q\le 9\eta_J/8+3\beta_J/2 .
$$

* For $0\le a\le BH^2$, average this last inequality with full rank weights over the first group. Its rank $R_1$ satisfies $R/R_1\le\exp(1)/((1-\tau)\alpha)$ by the rank bounds, or $R/R_1\le1/\alpha$ with ranks read first. Thus
$$
 q\le B/(1+1/H)+o(s^2)+\frac{4A}{(1-\tau)(1-E)}a .
$$
The constant term is eventually at most $B$, since $B/H\gg s$. The coefficient is eventually at most $4(H-2\log H)$, bounded by $W(a)/a$ for $a>0$ in this range.
* For $BH^2\le a<1$, average over **all** blocks by full rank. Now $G/|J|\le BH^2/3$ everywhere. Thus $q\le(3/8+3/2+o(1))a\le4a\le W(a)$.

Hence $q\le B+W(a)$ uniformly. The target slope bound gives $Q(S-\mu_C)\le PLq$ as before, and $LW(a)=4u\log(1+L/u)$ with the zero-width convention. This proves the scalar estimate even before subtracting $\log M$.

## A lower test allowing arbitrary fixed graphs

Consider the reduced integral pair model of [Reviews 29](selection29.md) and [30](blocks30.md). For every sufficiently small $B$ some $G$ requires a fraction at least
$$
 (1/64-o(1))s/(BH)
$$
for uniform validity with graphs fixed before maps and heights, in the regime above. Along $G=p+2$ and $B=1/(2G)$ for primes $p\to\infty$, replace $1/64$ by $1/48$. This includes $B=x^{1+\varepsilon}s$ at $x=(2G)^{1/(C_H-1-\varepsilon)}$. These tests concern the stated coefficient. They do not optimize over other downstream budgets, adaptive tests or restricted ranks.

For the general case take a prime $p$ strictly between $\lfloor1/(4B)\rfloor$ and twice that integer by Bertrand's postulate. Put $G=p+2$, $d=p+1$, $N=d^2-d+1$, $z=BG$, so $1/4\le z\le1/2+o(1)$. On the special sequence use its given prime, so $z=1/2$. Let $M=\lceil3G/s\rceil$, $r=G^M$. All word ranks equal $r$, full and retained. Use $P=Q=D_*=rG$ and $\delta=0$. Even knowing these dimensions, suppose the fixed graph has fraction $F\le c s/(BH)$ of all pairs for a fixed $0<c<1/64$, or $c<1/48$ on the sequence. Mark vertices of degree at least $N$. The marked fraction $\lambda$ satisfies
$$
 \lambda\le F(M-1)/N\le (3c/z+o(1))/H .
$$
The unmarked induced graph has maximum degree below $N$ and hence a greedy coloring in $N$ colors.

Work over $\mathbb Q(\zeta_N)$ with free integral lattices. Give the target $r$ blocks of $G$ axes, indexed by tuples $y\in\{1,\ldots,G\}^M$. Stretch the last axis in each block by $e^{Z/2}$ in norm, i.e. use [metric frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianLattices/StatementMaj.lean#L66-L81) entry $e^{-Z/2}$ there. Let $Z>0$. Each word has one source basis element per tuple.

* For an unmarked word use standard source metric. In each block send its basis element to the unnormalized [Singer column](g31advance27.md) of its color in the first $d$ axes. Weight $1/d$ gives unit columns. Its [map height](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementPl.lean#L55-L71) is $\log d$ since the blocks are orthogonal.
* For a marked word $i$, use the coordinate inclusion onto axis $y_i$ in block $y$, stretching the corresponding source basis element by the same amount precisely when $y_i=G$. Its height is zero and weight 1 gives unit columns.

All diagonal identities hold exactly. Each normalized pair energy is $G$ times the block average of the squared inner product of the unit columns. This follows by expanding the trace and using disjoint supports across blocks. For a tested pair of unmarked vertices the colors differ, so this is $G(d-1)/d^2=1-1/d^2$. For a mixed pair the average is $(d/G)(1/d)=1/G$. Two distinct marked indices agree in exactly a fraction $1/G$ of tuples. Thus every tested energy is at most 1 in either orientation and can serve as a single reduced row. Allowing coincident colors on untested pairs is essential.

The target mean and minimum are $-Z/G,-Z$. Indeed a nonzero rank-$j$ coordinate minor uses at least $\max(0,j-rd)$ stretched axes. The [covolume argument](subset28.md) and [quotient formula](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/Statement.lean#L26-L34) give the minimum bound, attained on a stretched coordinate quotient. By the same argument the source maxima are zero, since no direction contracts and at least one standard axis exists. Source means are zero for unmarked vertices and $-Z/G$ for marked vertices. Thus
$$
 S=-v,\quad v=\lambda Z/G+(1-\lambda)\log d,\quad 0\le u\le v .
$$
Take $L=Z-v>0$ for large $Z$. Even with the full logarithmic allowance the inequality would require
$$
 Z/G\le\log M+v+4v\log(Z/v)+B(Z-v)
$$
by monotonicity of $u\log(1+L/u)$. Divide by $Z/G$ and first send $Z\to\infty$ with all dimensions fixed. With the continuous convention at $\lambda=0$ this requires
$$
 1\le\lambda+4\lambda\log(G/\lambda)+z(1-\lambda/G)
 \le 12c/z+z+o(1).
$$
Indeed $\log G=H+O(1)$ and $\lambda\log(1/\lambda)=o(1)$. This is impossible since $z(1-z)\ge3/16-o(1)$ generally and equals $1/4$ on the sequence. A finite $Z$ therefore defeats the graph. The large ranks ensure that the mixed energies pass **even if all cross pairs are tested**. No realization by prescribed periods, ranks from specific levels or common arithmetic families is inferred.

**Polynomial ranks suffice.** In fact one can replace $G^M$ by $r=G\ell(\ell-1)<4GM^2$. Choose a prime $M<\ell<2M$ and index the words by distinct elements $i$ of $\mathbb F_\ell$. Index the blocks by $(a,b,c)$ with $a\in\mathbb F_\ell^\times$, $b\in\mathbb F_\ell$ and $c\in\mathbb Z/G$. Partition the field as evenly as possible into $G$ labeled classes. For word $i$ use the class of $ai+b$, shifted cyclically by $c$, as its axis. The shift gives exact uniform marginals. For distinct words, varying $(a,b)$ gives every ordered pair of distinct field elements once. If $\ell=Gm+t$, $0\le t<G$, their probability of coinciding after assignment is
$$
 \frac{Gm(m-1)+2tm}{\ell(\ell-1)}\le\frac1G ,
$$
since the cleared difference is $Gm(G-1)+t(t-1)\ge0$. Thus marked pair energies can only decrease, all mixed averages and slopes are unchanged and the same lower test works at these ranks.

## G17 · A second common-field application with a failed scale choice

The pinned [supplyOfAdmOf](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13-L135) feeds [supplyOfAdm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostOfField.lean#L17-L23). The [existing whole use](priority26.md) is Cascudo, Cramer and Xing. A new comparison is Bloom, Sawin, Schildkraut and Zhelezov, *The sum-product conjecture is false for real numbers*, [arXiv:2605.28781v1](https://arxiv.org/abs/2605.28781v1), [archived author source and retrieval date](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/provenance.json#L1-L17). The archive records 5 October 2026 as retrieval. The [authors’ disclosure](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/source0.tex#L170-L173) credits early GPT-5.5 Pro discussions and an AI suggestion of the unit-separation lemma, used [in constructing the set](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/source0.tex#L393-L398). The authors report writing the paper and nearly all the main ideas. They do not identify the common-field choice as AI-supplied. We have no separate attribution or independent derivation certificate for that step.

**What the authors actually carry through.** Their [field-existence-split-p](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/source0.tex#L539-L555) gives, for each prime $p$ and **every** dyadic degree $d$, one totally real field $K$ with $\Delta_K\le C^d$ and complete splitting at $p$. [finite-field-main](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/source0.tex#L559-L576) explicitly uses this field in [lem-main](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/source0.tex#L374-L404), including the [regulator estimate](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/source0.tex#L291-L300), and reduces the resulting integral set through a residue field of size $p$. For any given eligible $d\ge2$, every nonzero difference of two elements has absolute norm at most $(4Xe^Y)^d$. Coincident residues force divisibility of that norm by $p$. Hence the geometric and arithmetic uses are on the same field and injectivity holds whenever $(4Xe^Y)^d<p$. The field statement here is an input from the paper. The tower and regulator estimates are outside this verification.

**Where the printed proof stops.** In [the scale selection](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/201564/source0.tex#L573-L576), lines 573 and 576 use the *least* dyadic degree satisfying two strict upper bounds. For fixed $X,Y$ and sufficiently large $p$ this gives 1, or 2 if one imposes the minimum degree in lem-main. Doubling need not violate either condition. Line 575 also prints $p^{\delta/f}$, incompatible with the upper bound $p^\delta$ for $0<f<1$, whereas the theorem states $p^{f\delta}$. The growing degree and lower size estimate are necessary to the application at every sufficiently large prime.

**Verification after repair.** Write $c'$ for the positive constant of lem-main, decreased to at most 1. Choose fixed $Y$ large enough that $T=c'Y/C^2>1$, then a fixed large integer $X$ so that
$$
 U=XY/c'>1,\quad V=4Xe^Y>1,\quad
 L=c'XY/C^{3/2}>(e^Y\sqrt C/c')^2>1.
$$
For $0<\delta<1$, take the **greatest** dyadic $d$ strictly below $\delta\log p/\max(\delta\log V,\log U)$. This obeys both bounds and satisfies $d\ge\delta\log p/(2\max(\log V,\log U))$, including equality at a dyadic cutoff. The lower bound $L^d/Y$ eventually exceeds $p^{f\delta}$ with $f=\min(1/2,\log L/(4\max(\log V,\log U)))$. The upper bound is $U^d<p^\delta$. Also
$$
 |A+A|\le(e^Y\sqrt C/c')^d|A|\le |A|^{3/2},
 \qquad |AA|\le Y T^{-d}|A|^2\le |A|^{2-\gamma}
$$
eventually, with $\gamma=\min(1/2,\log T/(2\log U))>0$. Reduction preserves size by injectivity and cannot increase the two resulting cardinalities. These implications use the stated lemmas and supply the needed parameter argument separately.

**Assessment C.** The joint use at an eligible degree is explicit. Counting the repaired all-large-primes reading would give a second comparable whole use for the abstract common-field operation only. We keep the printed failure and the one existing whole use. Neither reading supplies the real scale windows, twists, progression and design comparisons on one RH host. The [exact tests](frame31.py) check the strict cutoff, the block budgets and the lower examples.

## G31 · A historical use of the same aggregate

Sebastián Roca-Jerat and Juan Román-Roche, [arXiv:2504.21084v2](https://arxiv.org/abs/2504.21084v2), [archived source receipt](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/177303/provenance.json#L1-L19), apply the [Welch bound](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/177303/source0.tex#L205-L212) to the [off-diagonal frame potential](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/177303/source0.tex#L164-L169). Their [looseness](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/177303/source0.tex#L409-L416) is $\lambda=\mathrm{FP}_1-(n^2/d-n)$. They [select runs](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/177303/source0.tex#L469-L473) minimizing it at $d=4$, $n=23,40,43$, alongside selections by two other criteria. The trace comparison is ours. On unit columns $v_i$, let $Q=\sum_i v_i v_i^*$. The identity [trace_Qm_sq](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/TraceConjTransposeMulSelf.lean#L66-L87) used in [trQsq_upper](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/TraceConjTransposeMulSelf.lean#L222-L281) gives
$$
 \eta=\frac{d\operatorname{tr}(Q^2)}{(\operatorname{tr}Q)^2}-1
      =\frac{d}{n^2}(n+\mathrm{FP}_1)-1=\frac{d}{n^2}\lambda .
$$
Thus the normalized ordering at fixed dimensions agrees exactly. This is **C**. Their application uses a total error and exact unit columns. It cannot recover the individual pair bounds. In dimension two take the coordinate basis together with a second orthonormal basis obtained by a rotation. Then $Q=2I$ gives zero defect for every angle. At $45^\circ$ the largest squared cross overlap is $1/2$. For the rotation with cosine $3/5$ and sine $4/5$ it is $16/25$, exceeding the bound $1/2$ for $D_*=2$ and zero tolerance in the pinned statement. Neither selection provides the variable ranks, projection loss or slope transfer.
