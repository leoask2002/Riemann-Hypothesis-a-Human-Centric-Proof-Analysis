# G17, J12 and J16 · How large a height does the rank calculation require?

[Body 240286](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/EventuallyRankLeRpowOfLtOneDivFiftytwo.lean#L5-L16) proves that $t\le x^{400}$ once $x\ge2^{100}$. [Its consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L129-L135) uses this to lower a bound on all weights below a prescribed height to the actual rank. The [local audit](guide32.md) separates this use from the supply of the host itself.

**Result.** At the same cutoff one may use $x^{399.75}$. More precisely, writing $\varepsilon$ for the scale parameter, put
$$
E(\varepsilon)=\frac{797}{2}+\frac{929}{16}\varepsilon,\qquad
E_*=\frac{332481}{832}=399.6165865\ldots .
$$
Under the original rank conditions,
$$
20x^{E(\varepsilon)} < t \le 8064x^{E(\varepsilon)}.
$$
For fixed $\varepsilon$ the smallest and largest limiting ratios $t/x^{E(\varepsilon)}$ are 20 and 2560. Both occur along actual families satisfying the rank hypotheses. The exponent $E_*$ suffices even before the dilation in the [window argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L5-L18) when the cutoff may depend on $\varepsilon$. We prove this last statement below with the same field and weight requirements as in the release. These are deductions of this review and supply no historical credit.

## Recovering the exponent

Take the [scale](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataParams%E2%82%82.lean#L9-L27) with $0<\varepsilon<1/52$, $J\ge1$ and $L=x^\varepsilon$. Its [small factor](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataParams%E2%82%82.lean#L45-L45) is $x^{-\varepsilon/8}$. Use [the rank structure](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/Params.lean#L6-L34) and [the two ceilings and RankVal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L17-L32). Set
$$
a=2+8\varepsilon,\qquad b=9/2+10\varepsilon,\qquad
c=1/2-\varepsilon/16,\qquad d=2a+3b+2\varepsilon-c .
$$
The original upper bound on $n$ suffices directly, without spending the extra $\varepsilon/100$ in [the auxiliary estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L38-L44). Thus
$$
2x^a\le f=2n\le4x^a,\quad
x^b\le k\le2x^b,\quad
x^c\le m\le2x^c,\quad
k\le r=k+m-1\le 2k .
$$
Define the real term $B$, the two integers $W,T$ and the rank by
$$
B=f^2(k-1)^3 L^2/m,\quad W=8\left\lceil 10r(f+B)/8\right\rceil,\quad
T=\lceil x^{377}\rceil,\quad t=(8f-1)r+4+TW.
$$
Since $k-1\ge k/2$, we have $x^d/4\le B\le128x^d$. Also $d-a\ge15$. Then $f+B\le132x^d$ and $W\le(10\cdot4\cdot132+8)x^{b+d}=5288x^{b+d}$. For $x\ge2$ we have $T\le(3/2)x^{377}$. The remaining terms are at most $132x^{a+b}$. Using $377+b+d=E(\varepsilon)$ gives the stated upper bound. As $E_* - E(\varepsilon)>0$, $1599/4-E_*=111/832$ and $100\cdot111/832>13$, the original cutoff pays for the coefficient $8064<2^{13}$.

For the lower bound, $m\ge8$ and $k\ge m+3$ give
$$
\frac{r(k-1)^3}{k^4}
=\left(1+\frac{m-1}{k}\right)(1-1/k)^3
\ge 1+\frac{m-4-3(m-1)/k}{k}>1 .
$$
Hence $t>10x^{377}f^2k^4 L^2/m\ge20x^{E(\varepsilon)}$.

## Checking sharpness with the original frames

Uniformly over admissible ranks and scales as $x\to\infty$,
$$
\frac{t}{x^{E(\varepsilon)}}=
10\frac{(f/x^a)^2(k/x^b)^4}{m/x^c}+o(1).
$$
Indeed $r/k=1+O(x^{-4})$, $(k-1)/k=1+O(x^{-9/2})$, $f/B\le16x^{-15}$, and rounding adds less than 8 to $10r(f+B)$ and less than 1 to $x^{377}$. The term $(8f-1)r+4$ divided by $x^{E(\varepsilon)}$ tends uniformly to zero. The extreme limiting coefficients from the displayed intervals are $10\cdot 2^2/2=20$ and $10\cdot4^2\cdot2^4=2560$.

For every real $x\ge2^{100}$ take $J=1$ and a dyadic $n=2^e$ in $[x^a,2x^a]$. For example choose $e=\lceil\log_2(x^a)\rceil$. Use [the group of units modulo signs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/FrobeniusOrbits/Statement.lean#L24-L25). It has order $n$, with the class of 5 of order $n$ by [the order and cardinality formulas](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RankBoundMonotoneInDimension.lean#L463-L467). Independently, the $2$-adic valuation of $5^{2^j}-1$ is $j+2$ by induction, since the other factor in each squaring is 2 modulo 4. No power is $-1$ modulo 4. The $2^{e+1}$ units modulo $2^{e+2}$ pair off under the two signs. This proves both formulas here. For [the required frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ZsmulGeneratorEqZeroOfProjection.lean#L15-L23) transport the additive form of this group to $\mathrm{Fin}(n)$ by a bijection. Take the resulting isomorphism as the projection and the preimage of the class of 5 as generator. Surjectivity and the condition on integer multiples follow by bijectivity. The [index parameter](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ZsmulGeneratorEqZeroOfProjection.lean#L61-L70) is one.

Choose $m,k$ even in their intervals, for example by rounding the lower endpoints up to even integers. Both intervals have length greater than two. The inequalities $2\le m\le f\le k$ and $m+3\le k$ follow from $c>0.49$, $a-c\ge1.5$, $b-a\ge2.5$ and the cutoff. Define $t$ by the displayed identity. It is odd since $r$ is odd and $8\mid W$. It is at least $7r+4$, so $r+5\le t$, $3m<t$ and $m^2\le k+m(t+1)$. This verifies the remaining rank fields.

To approach 20 at fixed $\varepsilon$, take $x=(2^e)^{1/a}$, choose the largest even $m$ and the smallest even $k$ allowed, and let $e$ tend to infinity. To approach 2560 take $x=(2^{e-1})^{1/a}$, the smallest even $m$ and the largest even $k$. In both cases use $n=2^e$. For rational $\varepsilon=u/v$ and $x=2^{16vj}$ with $j$ a positive integer, the choices $n=2x^a,\ k=2x^b,\ m=x^c$ hit all three upper-ratio endpoints exactly. The strict lower comparison with $10x^{377} f^2 k^4 L^2/m$ now gives $t>2560x^{E(\varepsilon)}$. In particular 2560 itself fails as an upper coefficient on every tail for these rational parameters.

A fixed exponent below $E_*$ fails even with a cutoff depending on $\varepsilon$, by fixing $\varepsilon$ with $E(\varepsilon)$ above that exponent. At $E_*$ the coefficient one works for each fixed $\varepsilon$ eventually. A single cutoff independent of $\varepsilon$ fails for that coefficient. For any arbitrarily large $x$ choose $\varepsilon$ so close to $1/52$ that $x^{E_*-E(\varepsilon)}<20$ and use the frame just constructed. This sharpness statement concerns the rank comparison. It makes no assertion that these frames admit all the arithmetic data.

## Lowering the required input height in the host implication

In [supplyOfAdmOf](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13-L29) one can replace the hypothesis $VWinAt\ \psi\ 401$ by $VWinAt\ \psi\ E_*$, retaining its other hypotheses and conclusion. The [quantifiers of VWinAt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L39-L49) fix $\varepsilon$ before selecting the tail. The change requires a corresponding modification of the intermediate [WinDatum height](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/TwistForm.lean#L19-L26) from $\lfloor x^{400}\rfloor$ to $\lfloor8064x^{E(\varepsilon)}\rfloor$. The next argument proves the modified implication on paper.

Write $C\ge1$ for the constant called $c$ in [winPairs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L9-L26) and put $\lambda=C^{1/a}$. In choosing the lower cutoff $M$ keep the original conditions $M\ge1,y,Y_1,\lambda^3$ and replace $M\ge\lambda^{400}$ by
$$
M\ge(8064\lambda^{E(\varepsilon)})^{1/(E_*-E(\varepsilon))}.
$$
This choice is finite and precedes the window and both primes. As [in the release](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L26-L55), choose $X\ge\max(X_0,M^J)$, the same pair at $X^{1/J}$, and the window starting at $W_0\ge X^{1/J}\ge M$ with $W_0^2\le X$. The output window begins at $Z=\lambda W_0$ and satisfies $Z^{3/2}\le W_0^2$ by $W_0\ge\lambda^3$.

For $Z\le x\le Z^{3/2}$ put $z=x/\lambda$. We have $W_0\le z\le W_0^2$, so the input applies at $z$ with the same pair and level $e(z)$. As in [the dyadic rescaling](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L56-L73), $Cz^a=x^a$, giving exactly the required order interval. The bounds on the auxiliary scale and the pair persist since $X^{1/J}\le x\le X$. In [the height transfer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L74-L81) use instead
$$
8064x^{E(\varepsilon)}=8064\lambda^{E(\varepsilon)}z^{E(\varepsilon)}
\le z^{E_*}.
$$
Taking floors preserves this inequality. The error allowance increases with the scale because $z\le x$. Apply [monotonicity of VVle](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L51-L65) to the same field. In [the final choice of cutoff](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L36-L57) use $2^{100}$ for the rank threshold and the modified window condition. The remaining [field and host choices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L87-L116) use unchanged data. At the final height comparison the new estimate supplies $t\le\lfloor8064x^{E(\varepsilon)}\rfloor$ directly.

This lowers a sufficient hypothesis for the specified implication. The window itself, admission, the common arithmetic host and the estimates at all primes remain required. No Lean rebuild or sharpness claim for those additional hypotheses follows.

[Exact tests](rank33.py) check 250 rank choices at five rational parameters, including 140 nonintegral inner ceilings and five upper endpoints exceeding the limiting coefficient. The tests verify the order of 5 modulo signs at ten frame orders. They also check 720 transfers in rational logarithmic coordinates with a 13-bit allowance for 8064. These finite examples check arithmetic and quantifier choices, leaving the general conclusions to the proofs above.
