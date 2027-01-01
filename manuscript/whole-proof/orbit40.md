# One integral torsion estimate and three different exponents

[1271037](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HermiteNormalForms/Assembly.lean#L25-L30) bounds integral homology torsion using exact tuple chains, the number of orbits and a bound on finite stabilizers. [1271979](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HermiteNormalForms/Orbnum.lean#L80-L92) bounds the **same** number of orbits for positive matrix size. The two meet at [1271985](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/ExponentLe.lean#L70-L117). One earlier consumer of the first result [only uses finiteness](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/TorsionRankCounts/TorsStab.lean#L16-L39). Here the numerical cost also survives. [The next call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/ExponentLe.lean#L121-L125) specializes to the maximal size, keeping the same field and degree.

## What an earlier paper actually did

In [de la Torre Durán's theorem on the number of representatives](https://github.com/qkwang98/Arxivs/blob/9110b09284e20f7a4ad69012771418e25b44b0c1/2611.06300_source/main.tex#L819-L837), the explicit estimate combines a sublattice count, a factorial ratio and a volume ratio. The [last step of its proof](https://github.com/qkwang98/Arxivs/blob/9110b09284e20f7a4ad69012771418e25b44b0c1/2611.06300_source/main.tex#L864-L869) separates the powers of the discriminant from the growth in dimension. [His application](https://github.com/qkwang98/Arxivs/blob/9110b09284e20f7a4ad69012771418e25b44b0c1/2611.06300_source/main.tex#L988-L1003) combines the resulting orbit count and the norm of a boundary. [The final estimate](https://github.com/qkwang98/Arxivs/blob/9110b09284e20f7a4ad69012771418e25b44b0c1/2611.06300_source/main.tex#L1005-L1019) absorbs the remaining factors. We count one provisional **method** use for 1271979, where the input is already an explicit orbit expression. Both reductions collect its discriminant powers and bound dimension factors uniformly before use in the log torsion bound. Neither the underlying orbit construction nor the exact scalar comparison is transferred. The [archive](methods40-uses.csv) fixes the exact TeX bytes by a commit of 18 November 2026 UTC. The [earlier discussion](../../reconstruction-v3/host-small-primes.md) cites the public versions separately. We have not equated these bytes with a specific numbered arXiv revision.

There are two reasons to withhold stronger credit.

- The [source comparison](https://github.com/qkwang98/Arxivs/blob/9110b09284e20f7a4ad69012771418e25b44b0c1/2611.06300_source/main.tex#L960-L979) discards all components at small primes and uses odd matrix size. For a cyclic group of order $2^j$, the surviving part has order one for every $j$ when the cutoff is at least two. A bound on that part plus a single generator places no bound on $j$. The RH formula keeps the stabilizer cost. The paper has only constituent value for 1271037 and 1271985 and does not establish this meeting.
- [The author's disclosure](https://github.com/qkwang98/Arxivs/blob/9110b09284e20f7a4ad69012771418e25b44b0c1/2611.06300_source/main.tex#L1044-L1045) says ChatGPT suggested Solomon's identity for a counting lemma after completion of the original arguments. The credited step concerns absorption of an already supplied count. No text of the unassisted draft has been verified. Withhold the comparison entirely when a specifically human derivation must be established. This is an example where a date alone cannot resolve provenance.

The earlier leads to Soulé and Bayer-Fluckiger, Emery and Houriet are retained. Access to the latter paper could not be renewed for an independent check here. There is no second use awarded from those leads.

## A stronger calculation on the original hypotheses

Let $e,n,N,m,D$ denote the weight parameter, field degree, matrix size, homological index and absolute discriminant. Write $d=nN$, $L=\log(2D)$ and $B=2Dd$. We have $e\ge1$, $1\le N\le4e+6$, $0\le m\le2e+1$. The [integral estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/TorsionBoundsChains/LogLeExp.lean#L67-L95) with $s=3^{dN}$ and orbit bound $A$ gives
$$
 \log|\mathrm{tors}|\le A\log(m+2)+mAs^m\log s
 \le\exp(\log A+2(m+1)dN+2m).
$$
The [budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GeneratorCountTuples/LemmaK.lean#L11-L11) is $\exp((2en)^C L)$. The pinned proof chooses 24. The following exponents are the **least integers for the indicated upper expressions**. Their lower tests say nothing about how large the actual torsion is.

**21 with only the scalar assumptions.** In [the scalar lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClassCounting/ExponentLe.lean#L6-L10), replace $\log A$ by $12(m+1)d^3N\log B$. Put $v=en\ge1$. Here $n,D\ge1$, $d,N\le10v$, $m+1\le4v$, $m\le3v$. Even if the real variable $m$ is negative we can increase it to its allowed maximum. Then
$$
 \log B/L\le 1+\log(10v)/\log 2\le(13/3)v,
$$
using $10^3<2^{10}$, $\log v\le v-1$ and $\log 2>1/2$. The exponent divided by $L$ is at most $(2080000+1612)v^6< (2v)^{21}$. At $e=n=D=1,N=10,m=3$, the first term divided by $L$ exceeds $480000\cdot4>2^{20}$. This is a scalar test only.

**12 keeping the released orbit inequality.** For the totally complex field, [the signature](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/NumberField/InfinitePlace/TotallyRealComplex.lean#L237-L239) gives $n\ge2$ and [Hermite–Minkowski](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/NumberField/Discriminant/Basic.lean#L274-L283) gives $D\ge3$. Set $u=en/2\ge1$. Then $N\le10u$, $d\le20u$, $m+1\le4u$, $m\le3u$ and $\log B/L\le 1+\log(20u)/\log6\le3u$. The normalized exponent is at most $(11520000+1606)u^6<(4u)^{12}$. On $\mathbb Q(\sqrt{-3})$ take $e=1,N=10,m=3$. Then $d=20$, $D=3$ and $\log B/L>2$. The first term alone exceeds $3840000\cdot2>4^{11}$ after division by $L$.

**11 using the exact orbit expression.** From [the pinned definition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HermiteNormalForms/SmulStrictMono.lean#L244-L249),
$$
 X=D^N d^d,\quad R=N^N X^2,\qquad A=X^{1+dN}((2R+1)^d+1)^{dN(m+1)}.
$$
Since $N\le d/2$, $X\le B^d$, $R\le B^{5d/2}$ and $(2R+1)^d+1\le(4R)^d\le B^{(5d/2+1)d}$. Thus
$$
 \log A/L\le3u\{d(1+dN)+(5d/2+1)d^2N(m+1)\}
 \le3u(4020u^3+816000u^5).
$$
Adding at most $1606u^3$ for the other terms gives less than $(4u)^{11}$. At the same quadratic example, $R>20^{40}>6^{66}$ and $A>R^{16000}$. Hence $\log A/L>1056000>4^{10}$. The common $C=11$ is admissible for the original conclusion without changing the small primes, the range of sizes or the input field.

[The finite checks](orbit40.py) use exact integer inequalities for the margins and sampled tests of the unreduced logarithms. The proof above is mathematical. It does not modify the release or close the remaining compatibility conditions.
