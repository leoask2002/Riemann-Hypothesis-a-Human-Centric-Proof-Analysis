# J20 to J16 · How many geometric estimates does the analytic argument need?

**Conditional result.** It suffices to control an integrated cost of selected translates on finite, unevenly sampled windows. For a window ending at $B=Y^{3/2}$ and a fixed zero-exclusion line $1/2<\theta<1$, the optimal power for the number of knots under centered convexity with zero endpoint caps is $B^{(1-\theta)/2}$. A single missing interval near $X$ can be as long as order $X^{(2+\theta)/3}$. As the line approaches $1/2$ these gap exponents approach $5/6$, compared with $3/4$ for the earlier pointwise construction. The hypotheses below specify exactly what would have to be proved about the arithmetic data. No uniform new geometric estimate is assumed to have been found.

## 1. The price of a knot

Fix a primitive character $\psi$ and its [cyclic level](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105-L124) $L$ of order $o$. Let $G=L.\mathrm{Gm}$. Keep the corresponding [one family](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L41-L52) $F$ throughout. At each sampled $x$ retain the [host, sizes, thin scales, costs, subgroup and character hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343-L360) and the large-scale conditions of that comparison. Require the [identification and omitted-character bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L55-L74) $\mathrm{GmA}=G(x)$, $\mathrm{SigA}\le 4o x^{1/2+\varepsilon}$. The symbols $\theta,\eta$ in [CostWindows](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L50-L51) are local thinness and width parameters, unrelated to the zero line and the exponent in the integral test here. The auxiliary data may vary between knots. Keep all conditions used to construct those data when invoking a source theorem that needs them.

Put $n=|H|$, $n_T=|TT|$, $n_2=|T_2|$, $d=n_2/n>0$, $Q=n_Tmb>0$. Replace just the common gap bound by a signed upper bound $E$ at **one translate at least at the subgroup mean of the thick signal**, as in [the selected-translate argument](g31-back.md). The [character estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L419-L442) and the [comparison before using a uniform bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283-L339) give
$$
 Q(d/2)\big(G(x)-\mathrm{SigA}-4x^{1/2+\varepsilon}\big)
 \le E+2Q/x,\qquad
 G(x)\le U_x=(4+4o)x^{1/2+\varepsilon}+\frac{2E}{Qd}+\frac4{xd}. \tag{1}
$$
Choosing the cheapest translate without the signal condition would not prove (1). For the same point the [determinantal estimate](lattice-live.md) with the [integrated frame loss](lattice-later.md) is an admissible choice of $E$ whenever its hypotheses hold. Keep cancellations inside $U_x$.

**Check against the original size bound.** The [six J20 roles](receipts/terminal-uses.csv) supply the [four terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L21-L113) and the specification to [the scalar theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507-L592). Under [SizeWindows](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L122), direct division of its error bracket gives
$$
 \frac{2E}{Qd}\le 2x^{C\varepsilon}
 \left[\frac{a_E}{mbd}+\frac{a_E m}{bkd}
 +2\frac{n}{n_T}\frac{m x^\varepsilon}{d}
 +\frac{n}{n_T}\frac{k}{n^2}x^{2\varepsilon}\right]. \tag{2}
$$
In the fourth term $n_2$ cancels exactly. After factoring out $x^{C\varepsilon}$ the four upper bounds, in order, are
$$
 4x^{1/2+2\varepsilon},\quad4x^\varepsilon,\quad
 8x^{1/2+21\varepsilon/8},\quad4x^{1/2+9\varepsilon/8}.
$$
Use $a_E\le2xb$, the lower bound for $m$ in the first term, $k\ge xm$ in the second, the upper bound for $m$ in the third and $k\le n^2x^{1/2-\varepsilon}$ in the fourth. Use $n/n_T\le2x^{\varepsilon/8}$ and $1/d\le x^\varepsilon$ only where they occur. The [source already reaches $21/8$ before rounding](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L580-L590). Keeping the constant here avoids both final absorptions by a power, for fixed $C\ge0,o$. With $C=e_D+e_L+3$ the resulting exponent is $1/2+(e_D+e_L+45/8)\varepsilon$ with a constant, compared with the final coefficient $e_D+e_L+7$ and unit constant in the source.

The exponent $C+21/8$ in the scalar comparison cannot decrease under those scalar hypotheses alone. Fix $\varepsilon=1/64$, $x=2^{1024j}$ for integers $j\ge1$, $n=x^2$, $n_T=n/(2x^{\varepsilon/8})$, $n_2=n/x^\varepsilon$, $m=x^{1/2+\varepsilon/2}$, $k=xm$, $a_E=0$, $b=1$. All cardinalities are integral, the upper bound on $k$ holds and $26\le x^{3\varepsilon/8}$. Take equality in the error cap and the input inequality for $G_x$ in GrowthSizeBound. The third term alone reaches the displayed upper bound. This example concerns scalar data, with no claim about the actual arithmetic family.

If one additionally imposes the [rank bands](host-transfer.md) on these same variables, $n\ge x^{2+8\varepsilon}$, $k\le2x^{9/2+10\varepsilon}$ and $x^{1/2-\varepsilon/16}\le m\le2x^{1/2-\varepsilon/16}$, then the first, third and fourth bounds become $4x^{1/2+17\varepsilon/16},16x^{1/2+33\varepsilon/16},8x^{1/2-31\varepsilon/8}$. This refinement requires those extra identifications. None is required below.

## 2. A sharp test from the endpoint information

On every compact positive interval $G(y)+f(y)$ is convex for $f(y)=y\log y$. Indeed the [ramp and centerings](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L10-L22) and [level weights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L30-L38) give an affine function plus hinges $(y-n)_+$ with coefficients
$$
 \frac{\Lambda(n)}n\left(1+\frac1{3o+1}\sum_{\chi\in L.\mathrm{Nt}}\Re\chi(n)\right)\ge0 .
$$
There are at most $o-1$ terms of absolute value at most one in the sum, even at primes dividing the original modulus. See [the fourth-power calculation](../../reconstruction-v3-1/window.md).

Choose $Y=t_0<\cdots<t_N=B$ with $Y>1$. Write $U_i=U_{t_i}$. Let $P$ be the lower convex hull of $(t_i,f(t_i)+U_i)$, obtained at $y$ by minimizing the weighted mean of these ordinates over nonnegative weights of sum one with barycenter $y$. It is convex by mixing minimizers and piecewise affine by finiteness. Every convex function obeying those caps lies below $P$ by Jensen. Since $P$ itself obeys them,
$$
 \boxed{\mathcal I=\int_Y^B (P(y)-f(y))_+\,y^{-1-\theta}\,dy} \tag{3}
$$
is the **exact worst-case minimum cost** of a nonnegative majorant of $G$ given only those caps and centered convexity. Indeed $G=P-f$ attains it in that relaxed class. The actual fixed prime sum has additional structure. A large positive cap between two inexpensive neighbors can be discarded whenever its lifted point lies above their chord. Clipping negative caps first can destroy this saving.

For each $\eta>0$, assume arbitrarily late windows with (3) at most $Y^\eta$. The nonnegative majorant $(P-f)_+$ on the interval, extended by zero outside, is integrable with the indicated weight. This proves [WindowHyp](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L41-L45) for $\delta=1/2$. Apply [lemmaL](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/lemmaL.lean#L13-L22) directly and use the fixed family identification to obtain $L.\mathrm{ZeroFreeAbove}(\theta)$. This bypasses the [stronger pointwise input](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/Imports.lean#L8-L19). The construction can depend on $\theta,\eta$ and the requested lower bound for $Y$. Repeat for each $\theta$ in $(1/2,1)$ and each primitive character to cover the right half of the strip. No interpolation of fields, lattices or characters is involved.

## 3. Explicit mesh budgets

On one cell $[a,b]$ of length $h$, the chord error of $f$ lies between $(y-a)(b-y)/(2b)$ and $(y-a)(b-y)/(2a)$ since $1/b\le f''\le1/a$. The weighted positive-part cost is at most
$$
 \frac{h}{2a^{1+\theta}}\big((U_a)_++(U_b)_+\big)
 +\frac{h^3}{12a^{2+\theta}} . \tag{4}
$$
One can sum over the original mesh or just the active hull knots. For example, if $U_x\le A x^\alpha+J_x$ with fixed $A\ge0$, $0<\alpha<\theta$ and $J_x\ge0$, concavity bounds the interpolated first part by $A y^\alpha$. Its total contribution is at most $A Y^{\alpha-\theta}/(\theta-\alpha)$. It suffices that the remaining sum in (4), using $J$ in place of the endpoint costs, grow more slowly than every fixed positive power along arbitrarily late windows. Thus on a regular local spacing $h$ near $X$, even one excess of order $X^{1+\theta}/h$ costs only a constant. With the original sizes choose $\varepsilon$ so that $1/2+(C+21/8)\varepsilon<\theta$.

**Sharpness.** With zero caps all knots are active and the integral lies between the sums of $h^3/(12b^{2+\theta})$ and $h^3/(12a^{2+\theta})$. Therefore one gap on $[X,2X]$ costs order $h^3/X^{2+\theta}$, whereas $N$ cells covering that interval cost at least order $X^{1-\theta}/N^2$ by Jensen. Uniform spacing realizes that order. A gap of size $X^{(2+\theta)/3}$ on each dyadic slab costs $O(\log Y)$ in total. Repeating such gaps to fill each slab would cost a positive power.

**Optimal allocation across the full window.** Put $\rho=(1-\theta)/3$ and $S=(B^\rho-Y^\rho)/\rho$. For zero caps and $N$ comparable to $B^{(1-\theta)/2}$ the minimum over all meshes satisfies
$$
 \inf \mathcal I=(1+o(1))\frac{S^3}{12N^2}.
$$
Use equal increments of $t^\rho$ for the upper bound. Their relative size is at most $(B^\rho-Y^\rho)/(NY^\rho)=o(1)$, so $b/a=1+o(1)$ uniformly. Each cell cost is then $(1+o(1))(\int_a^b y^{\rho-1}\,dy)^3/12$. Conversely, any mesh within a constant of this bounded upper cost has $h/b=O(b^{-\rho})$ by the single-cell lower bound. The same approximation holds uniformly and Jensen gives the lower bound with the stated constant. Even for cost $Y^{o(1)}$ one still has $h/b=o(1)$, forcing $N\ge B^{(1-\theta)/2-o(1)}$. These limits concern interpolation from the stated information. A stronger prime-sum theorem might use fewer observations.

## What remains open

The test is sufficient for the analytic conclusion if the required upper bounds are supplied. It gives no estimate for the actual determinantal defects on a new sequence of knots. It also leaves open a historical application combining this entire arithmetic selection with the integral window. [Finite controls](window-cost.py) check the cancellation, saturating family, signed hull and mesh constants.
