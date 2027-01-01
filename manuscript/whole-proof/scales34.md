# Which estimates have to hold at the same scale?

[Sixteen comparisons](scales34-uses.csv) examine eleven local arguments. Each entry names an earlier use and the place consuming it. The grades below are for that local question only. File headers at a dated version supply attribution, subject to a separate authorship audit.

## J16 · Temporary choices, permanent choices and a change of scale

The [temporary host data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CoprimeRanks/SecondSetNoRelation.lean#L116-L154) use four increasing primes above $QS$, with two in the residue class 1 modulo 15. Taking the unit ideal and empty sets discharges the other conditions. [The final existence argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L97-L119) has already been given the actual level primes, second set, constant and width. It must preserve these through admission. The [consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L159-L255) uses both constructions. In particular, taking empty sets at the second call would lose data. Voss's prime beyond a product in the construction of pseudoprimes, Stoll and Stephan's prime outside a finite set and their calculation of an integer ideal norm for a denominator each supply only part of this reasoning.

[The rescaling](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L136-L141) uses precisely
$$
  x^{1/J}\le Y\quad\Longrightarrow\quad x^{(\varepsilon/J)/c}\le Y^{\varepsilon/c}.
$$
Here $x>1$, $\varepsilon,c>0$. The upper end of [PairWin](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L66-L66) is unused. Monotonicity of floors then allows transfer of the split bound. For the method, ask whether the source uses a lower endpoint that is a positive power, raises the inequality to a positive power, and recombines exponents in a subsequent estimate. Bailey takes $e^{1/a}\le z$ to $e\le z^a$ to apply monotonicity on the required interval. Macbeth and Loreaux obtain a uniform coordinate bound from $\|f_i\|^q\le A$ in an inclusion of sequence spaces. Both are whole for this operation, even though the exponent product becomes one in each case. Requiring a noncancelling product, a prime window or the subsequent arithmetic use removes both.

[The logarithmic derivative](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L38-L45) requires two steps. Induce the quadratic character at $8qd$, then project the norm estimate to a real part. Changing level in the trivial character identity and bounding the real part of a modular denominator are two separate examples. Joining them across articles would create an application neither article makes.

## J14 · The best uniform page exponent is three

Take the [released page and prime conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L27-L42) with $0<\varepsilon<1/52$, $T=C_t\ge1$. Write $b=2+8\varepsilon$, so $2<b<28/13<9/4$. For every $x\ge2$ let $z=\log_2 x$. Then $bz\le e(x)\le bz+1$ implies $e(x)\ge3$. If $e=3$, then $e\le3z$. Otherwise
$$
  e/z\le b e/(e-1)\le4b/3<3.
$$
Thus $2^e\le x^3$, and $2\le\lfloor x^T\rfloor\le x^T$. At $x=2$ the only admissible page is 3, attained for example by taking the ceiling of $b\log_2 x$ on $x\ge1$. This proves the sharp uniform exponent for [admissibility](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L23-L24). Dropping integrality and taking $e=b+1$ at $x=2$ would break it.

[The proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/AdmissibleOfPageN.lean#L41-L129) can take 3 in place of 4 at lines 44, 45 and 112. [JointWin](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L88-L94) and [ThmBc](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L59-L62) quantify over the exponent. Fix it before obtaining the joint witnesses. The resulting constants and interval may change. This gives no substitution into an interval already chosen for 4. The Behrend application has two rounded parameters under a common threshold. It lacks the dyadic condition at this consumer.

## What changes under the other five local estimates?

1. For [1359553](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/bigpair.lean#L6-L77) write $U=X^{1/J'}$ with $J'=\max(J,1)$. For $U\ge e$ both prime logs exceed $U^{\varepsilon/5}/2$. This dominates $\log(2X^T+1)$ and every fixed real constant as $X$ grows. The pair can therefore be selected after one cutoff. Gouëzel uses exponential domination after a change of scale, with no two-prime requirement.
2. For [1359552](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/logpair.lean#L6-L28) put $H(U)=U^{\varepsilon/5}(1+\log^2 U)$. Every qualifying pair has $H(U)/2<\log(qd)\le H(U)$. Thus the log product is $o(U^{\varepsilon/5+\eta})$ for every fixed $\eta>0$. The lower inequality excludes an $O(U^{\varepsilon/5})$ bound along any unbounded sequence of such pairs. No existence follows. The proof uses $\eta=\varepsilon/20$ first at $X$ through $J'\ge J$, then at $x\ge U$. The Chebyshev integral proof absorbs a squared logarithm but lacks the joint interval.
3. At [1359551](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/LogConductorMulHeightLeOfPageN.lean#L6-L56), with the same pair and $N\le 2^{e+2}mqd$, $1\le t\le x^T$, we get
$$
 \log(Nt)\le\log(8m)+(b+T)\log x+H(U)
             \le(1+o(1))H(x).
$$
Positivity of $N$ forces $m>0$. The error is uniform for $x\ge U$ as $U$ grows. For the standalone lemma, only $\log(qd)\le x^{\varepsilon/4}$ is given. Its corresponding conclusion is $(1+o(1))x^{\varepsilon/4}$. Loeffler uses an exponent gap to pay for a logarithm in Mellin differentiation, without this product.

4. At [1359549](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/minusle.lean#L6-L75) take exactly $1\le N,t$, $0\le n\le N$, $s=\log(Nt)\le2W$. Let $F$ be the fixed odd prime divisors of $o$ and $C_+=\max(C,0)$. Then [minusBound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L69-L71) is at most
$$
 e^{4W}\left(6W+C_+\sum_{\ell\in F}\ell(2W+\log\ell)^2\right).
$$
Indeed $nt^2,n^2t^2\le(Nt)^2$ and all displayed logarithms are nonnegative. Every rate $4+\eta$ with $\eta>0$ therefore works with a constant chosen before the integers. For $C\ge0$ or $F$ empty this is exact at $n=N=1$, $2W=\log t$, so rate 4 with a constant alone fails. If $C<0$ and $F$ is nonempty, the negative term dominates uniformly as $s$ grows, since $n^2\ge n$ for natural $n$. For bounded $s$ the positive part is bounded. Rate zero then suffices. These tests use the lemma's numerical domain, without requiring the endpoint examples to be fields. Neither the earlier explicit Chebyshev bound nor Zhao's uniformization over polynomial roots supplies the full signed estimate.

5. At [1359550](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/ErrorTermsLeSqrtExpRpow.lean#L6-L88) the exact supremum over $1\le u\le e^{2a}$, $a=x^{\varepsilon/4}$, $d=x^{4\varepsilon/5}$, is
$$
 (\log 2+C)e^d+K e^{8a}+ e^{2a\max(C,0)}.
$$
Use the upper endpoint for $C>0$ and 1 otherwise. For all fixed real $K,C$ the ratio to $e^d$ tends to $\log 2+C$. If that limit is positive, the coefficient in front of $d$ in the logarithm of the supremum is exactly one. For every sign the upper bound is eventually below $e^{x^\varepsilon/2}$. This sharpens the numerical estimate at the original order of choice. The field argument may realize a smaller set of $u$. Loeffler absorbs a power using half an exponential for gamma integrability. That application has no auxiliary interval.

The [finite checks](scales34.py) use exact rational exponent comparisons. The conclusions retain all arithmetic inputs to the [earlier conditional assembly](field-twenty-three.md). The next note separates [the two different exterior estimates](moments34.md).
