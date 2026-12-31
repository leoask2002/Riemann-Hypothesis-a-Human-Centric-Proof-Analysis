# J20 · Keeping the division and loss powers separate

**Result.** Before the last scalar comparison, the release gives an upper bound involving the **maximum** of three powers. The division exponent affects only one term, and the loss term need not carry a factor $\sqrt x$. There are two versions. The first uses the per-translate comparison and keeps a logarithmic factor on two powers. The second uses the geometric witnesses underlying that comparison to remove its logarithmic loss.

## The original inputs

Fix the character and order $o$ in [the window calculation](window-cost.md). At a knot $x$ use $n=|H|$, $n_T=|TT|$, $n_2=|T_2|$, $d=n_2/n$, $Q=n_Tmb$, $a_E=D.a$, and write
$$
 y=x^\varepsilon,\quad A=n_T a_E,\quad Y_1=yA,\quad
 J=m(B_0+N_c),\quad M=Qy^{e_L},\quad P_0=(1+K)^2.
$$
Here $M$ is a loss scale. It is unrelated to the cardinality bound in the character comparison.

Retain [the host comparison and its thresholds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L12-L62), including the hypotheses used in [the character estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343-L360). At the chosen translate retain the actual [identifications and bounds on $B_0,N_c$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/SplitInertia.lean#L67-L77), [size and error hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreAtH.lean#L29-L41) and [large-$x$ conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L19-L52). In particular
$$
 x\ge3,\quad 0<\varepsilon\le1,\quad
 0\le C.eDiv\le e_D,\quad 0\le C.eLoss\le e_L,\quad
 0\le C.cHH\le c_{HH},\quad e_K,K\ge0.
$$
The seven coefficients in `ConstsBound` are in $[0,K]$. Take $K,c_{HH},e_K$ uniformly bounded when using big-$O$ estimates. The source provides all translates via the covering map. As in [the selected-translate argument](g31-back.md), it suffices here to have a preimage with the required data for one subgroup translate at or above the mean of the summed thick signal. Keep the character and omitted-character estimates at the same point.

For **either** signed upper bound $E$ below, [the subgroup identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L302-L338), [the character lower bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L419-L440) and [the omitted-character estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L55-L74) give
$$
 G(x)\le U_x=(4+4o)\sqrt x\,y+\frac{2E}{Qd}+\frac4{xd}.
 \tag{1}
$$

## 1. Stop at the individual error

The [eleven predicates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) give [the per-translate bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L175-L197). In [`Deduction.ch_top`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37-L72) the gap identity and line 54 already give $\mathrm{gapA}\le\mathrm{ErrX5at}$. Stop before line 55, which [uses a common power on the entire sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L613-L672).

Put $\ell=\log(1+x^{C.cHH})$. Directly,
$$
 \boxed{\mathrm{ErrX5at}\le P_0\left[23Y_1+2Jy^{e_D}+2M+
 8\ell\big((15+2e_K)Y_1+4J+M\big)\right].} \tag{2}
$$
To verify this, use the [error definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L37-L54), [division terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L105-L121) and [variation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L165-L167). Write $C_D$ for the two additive terms in `DIV`, and set
$$
 W=c_{\rm Slope} A\,\mathrm{La},\qquad P=W(1+m/k)+\mathrm{MLo5},\qquad
 R=c_E mB_0+\mathrm{sumA}\,c_{\rm Count}\,\mathrm{La}(1+m^2/k).
$$
Let $T=(\bar\eta+4\sqrt{\bar e})x^{C.cHH}b$. For the finite nonempty word set $\mathcal W$ of this translate the exact expression is
$$
 C_D+R+P+\mathrm{LoP}+\log|\mathcal W|+
 \frac{4\ell(\mathrm{UBar5}+b)+T}{1-\bar\delta}.
$$

Here $m\le x$, $xm\le k\le a_E$, so $m/k,m^2/k\le1$. Also $1\le b\le a_E\le A$, $k b'\le a_E$, $0\le X''\le a_E$, $\mathrm{sumA}\le 2A$, $L,\mathrm{La}\in[0,2y]$, $\log k\le e_K\log x\le e_K y$, $\log|\mathcal W|\le k$, $T\le K Y_1$ and $\bar\delta\le1/2$. Consequently

| Term | Upper bound after division by $P_0$ |
|---|---|
| $C_D$ | $2Y_1+Jy^{e_D}$ |
| $R$ | $8Y_1+J$ |
| $W$, $\mathrm{LoP}$ | $2Y_1$, $M$ respectively |
| $\mathrm{MLo5}$ | $6Y_1+M$ |
| $P$ | $10Y_1+M$ |
| $\mathrm{Vvar}$ | $(2+2e_K)Y_1+3J$ |
| $\mathrm{UBar5}+b$ | $(15+2e_K)Y_1+4J+M$ |

Indeed the term containing $b'$ in $\mathrm{MLo5}$ together with its $a_E/k$ part is at most $4K^2 Y_1$ by $m^2/k\le1$. The two terms $c_{\rm Sl1}X''+1$ cost at most $2P_0Y_1$. Finally $\mathrm{UBar5}=W(2+m/k)+\mathrm{Vvar}+c_{\rm Sl1}mB_0+\mathrm{MLo5}$. Summing proves (2), using $J\le Jy^{e_D}$.

## 2. A bound without the logarithm

Keep the **geometric** hypotheses of [the signed comparison, §4](g31-back.md) and [the integrated frame estimate](lattice-later.md). These include the actual index and level comparisons, the map heights, integral image and the matrices [before projection to the scalar inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L538-L600). Use the frame parameters there with [their common upper bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L630-L646) and [the slope, height and parameter bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L139-L163). The scalar predicate `SlopeIneq` alone gives a different loss.

The signed comparison gives $\mathrm{gapA}\le C_D+\mathrm{LoP}+P+R+F_*(W+P)$. For width $v\ge0$ and height $0\le H\le x^{C.cHH}b$, use $0\le\delta\le\bar\delta\le1/2$, $0\le e\le\bar e\le1/4$ and $0\le\eta\le\bar\eta$. Then
$$
 F_*(v)\le
 \frac{2Hv/(H+v)+(\eta+\sqrt{e/(1-e)})H}{1-\delta}
 \le 4v+2T
$$
with zero harmonic term at $H=v=0$. Since $W+P\le P_0(12Y_1+M)$, the same table now gives
$$
 \boxed{\mathrm{gapA}\le P_0\big(70Y_1+2Jy^{e_D}+6M\big).} \tag{3}
$$
This version does not require suppressing the rounding term or optimizing the lattice.

## 3. Consequence at one knot

Use [the size bounds other than the common error cap](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L117), equivalently the relevant [remaining sizes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L50-L58) together with the preceding conditions. In particular $Q,d>0$, $1/d\le y$, $n/n_T\le 2y^{1/8}$ and $a_E\le2xb$. Thus
$$
 \frac{2Y_1}{Qd}\le4\sqrt x\,y^3,\qquad
 \frac{2J}{Qd}\le8\sqrt x\,y^{21/8}+4\sqrt x\,y^{9/8},\qquad
 \frac{2M}{Qd}\le2y^{e_L+1}.
$$
The first estimate uses $m\ge\sqrt x/y$. For $J$ use $B_0\le2nmb y$ and $N_c\le n_2kb y^2/n^2$, then $m\le\sqrt x\,y^{1/2}$ and $k\le n^2\sqrt x/y$. The factor $n_2$ cancels in the second summand.

With (2) in (1), the resulting cap satisfies
$$
 U_x\ll_{o,K,c_{HH},e_K}
 \sqrt x\, y^{e_D+21/8}
 +\log(2x)\left(\sqrt x\,y^3+y^{e_L+1}\right).
 \tag{4}
$$
With (3), one may take
$$
 U_x\le(8+4o)\sqrt x\,y+
 P_0\left(280\sqrt x\,y^3+24\sqrt x\,y^{e_D+21/8}+12 y^{e_L+1}\right)
$$
for the cap formed using its right side. Thus in [the integral window](window-cost.md) a sufficient exponent test in either version is
$$
 \max\{1/2+3\varepsilon,\ 1/2+(e_D+21/8)\varepsilon,\ (e_L+1)\varepsilon\}\le\theta.
$$
**Equality is permitted.** On a window $[Y,B]$ with $B=Y^{3/2}$ the caps in (4) are at most $C_0\log(2B)x^\theta$ for a fixed $C_0$. By concavity the chords of these caps, before the separate centering error, lie below $C_0\log(2B)t^\theta$ at scale $t$. Their integral against $t^{-1-\theta}$ is at most $C_0\log(2B)\log(B/Y)=O(\log^2 Y)$. This fits [the integral hypothesis](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L41-L45) for every positive tolerance exponent, provided the mesh cost also grows more slowly than every positive power on arbitrarily late windows. Keep fixed exponents, $1/2<\theta<1$ and all remaining scale restrictions of the corresponding suppliers.

If the same $n,m,k$ satisfy the [rank bands](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L28-L32), with [the frame scale](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsRanksRankValFrame.lean#L45-L65) and $0<\varepsilon<1/52$, then
$$
 n\ge x^2y^8,\qquad k\le2x^{9/2}y^{10},\qquad
 \sqrt x\,y^{-1/16}\le m\le2\sqrt x\,y^{-1/16}.
$$
The bounds on $2Y_1/(Qd)$ and $2J/(Qd)$ become $4\sqrt x\,y^{33/16}$ and $16\sqrt x\,y^{33/16}+8\sqrt x\,y^{-31/8}$. Equation (3) now yields $U_x\ll_{o,K}\sqrt x\,y^{e_D+33/16}+y^{e_L+1}$. The rank identification is an additional hypothesis at this interface.

## 4. Why the three charges occur

The size clauses used to estimate $\mathrm{ErrX5at}$ permit separate large contributions. Fix $\varepsilon=1/64$, $y=2^{16j}$, $x=y^{64}$ for large integers $j$, and set
$$
 n=x^2,\quad n_T=\frac n{2y^{1/8}},\quad n_2=n/y,\quad
 b=x^5,\quad a_E=xb,\quad k=xm.
$$
Take $K=1$, all seven coefficients equal to one, $C.cHH=1$, $e_K=5$, $C.eDiv=e_D$, $C.eLoss=e_L$, $L=\mathrm{La}=y$, $a_t=a_E$, $b'=1$, $B_0=2nmb y$, $N_c=X''=0$, one word and all barred errors zero. These satisfy the numerical size, error and large-$x$ restrictions for either endpoint of the $m$ band. With $m=\sqrt x/y$, $2Y_1/(Qd)=2\sqrt x\,y^3$. With $m=\sqrt x\,y^{1/2}$, $2Jy^{e_D}/(Qd)=8\sqrt x\,y^{e_D+21/8}$. In both cases $2M/(Qd)=2y^{e_L+1}$, and $\mathrm{UBar5}\ge Y_1+M$ multiplies a logarithm of order $\log x$. Thus the orders in (4) are needed to bound that scalar error expression uniformly on these numerical inputs. No claim of saturation for an actual gap or a prime sum follows.

[Standalone checks](before-scalar.py) exercise the numerical clauses, both estimates, the optional rank bands and the three separate lower controls. They do not construct hosts, lattices or a new Lean proof.
