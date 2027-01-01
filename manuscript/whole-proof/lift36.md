# Local applications and a shorter prime-level search

The [three comparisons](lift36-uses.csv) are whole uses at the level of the local method. Each has a narrower reading on which it loses that credit. None settles how the ingredients were combined on the five paths, and independent derivation is unverified.

## 242208 · A logarithm with a prescribed coefficient

[The host lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L47-L56) makes $C\log x\le x^\varepsilon$ eventually for positive $C,\varepsilon$. The [consumer fixes four](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L167-L177), then [uses the cutoff](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L240-L249) to bound the actual logarithmic error. This needs control of the coefficient. A big-O estimate at the very same exponent could allow twice the budget, as in the [earlier comparison](places33.md).

Lawrence C. Paulson's [Diagonal Ramsey formalization, dated 2 September 2024](https://github.com/isabelle-prover/mirror-afp-devel/blob/161bf40e5b51fd56244bf4a02e420b488ad8b243/metadata/entries/Diagonal_Ramsey.toml#L1-L22), uses the same absorption with a ceiling. In [ok_fun_93h_uniform](https://github.com/isabelle-prover/mirror-afp-devel/blob/161bf40e5b51fd56244bf4a02e420b488ad8b243/thys/Diagonal_Ramsey/Far_From_Diagonal.thy#L322-L328) a tolerance $e>0$ must work uniformly in another parameter. [Equation eq93 and estimate B](https://github.com/isabelle-prover/mirror-afp-devel/blob/161bf40e5b51fd56244bf4a02e420b488ad8b243/thys/Diagonal_Ramsey/Far_From_Diagonal.thy#L349-L365) isolate the rounded summand and require, for all sufficiently large natural $k$,

$$
\frac{|\lceil k^{3/4}\rceil\log k|}{k}\le e/5.
$$

[The proof adds exactly five such allowances](https://github.com/isabelle-prover/mirror-afp-devel/blob/161bf40e5b51fd56244bf4a02e420b488ad8b243/thys/Diagonal_Ramsey/Far_From_Diagonal.thy#L376-L383). [Big_Far_9_3](https://github.com/isabelle-prover/mirror-afp-devel/blob/161bf40e5b51fd56244bf4a02e420b488ad8b243/thys/Diagonal_Ramsey/Far_From_Diagonal.thy#L393-L414) uses the result with the tolerance scaled by the minimum denominator. Dividing by $k^{3/4}$ shows that the second allowance is precisely $(5/e)\log k\le k^{1/4}$ with an additional multiplier $\lceil k^{3/4}\rceil/k^{3/4}\ge1$ on the left. For the numerical coefficient four, take $e=5/4$ in the uniform lemma. This use survives the unit-coefficient test.

The step is discharged by Isabelle's real_asymp. We credit the author's chosen estimate and its application. The exact Lean implementation via an inverse constant in a little-o proof, real input and a variable exponent are absent. In particular the single exponent $1/4$ does not give the entire host lemma by weakening. For $\varepsilon<1/4$ the function $x^{1/4}$ itself illustrates the failure of such a transfer.

**Check on the original hypotheses.** There is an explicit real cutoff independent of the rounding argument. If $\log x\ge 2C/\varepsilon^2$, the exponential series gives $x^\varepsilon\ge(\varepsilon\log x)^2/2\ge C\log x$. Taking $C=4$ gives $\exp(8/\varepsilon^2)$ as a sufficient threshold. This verifies only the logarithmic absorption.

## 242301 · Descent to a composite modulus

[The second host lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L121-L124) takes a remainder of one modulo a product. It first obtains coprimality with that product, then passes to the entire indicated factor. [Five applications](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L208-L215) use the result.

PrimeFan, [PlanetMath record 37765, 22 March 2013](https://github.com/planetmath/11_Number_theory/blob/da34257fa8a961f4d6b8e289869901003a26dcf7/11A55-SylvestersSequence.tex#L3-L12), [forms the next Sylvester denominator](https://github.com/planetmath/11_Number_theory/blob/da34257fa8a961f4d6b8e289869901003a26dcf7/11A55-SylvestersSequence.tex#L42-L48) as $a_n=1+\prod_{i<n}a_i$, starting at $a_0=2$. [The author invokes coprimality](https://github.com/planetmath/11_Number_theory/blob/da34257fa8a961f4d6b8e289869901003a26dcf7/11A55-SylvestersSequence.tex#L52) to obtain an infinitude-of-primes argument. The assertion concerns whole denominators. For example $a_4=1807=13\cdot139$ and $a_5=3263443$ is coprime to all of $1807$. The [earlier single-prime comparison](places33.md) stopped at excluding an individual prime.

The required implication is implicit. For $n\ge1$ write $P=\prod_{i<n}a_i\ge2$. Then $\gcd(a_n,P)=\gcd(P,1)=1$. Since each $a_i$ divides $P$, $\gcd(a_n,a_i)=1$. Taking one prime from each denominator now gives distinct primes. This explains the specific inference consumed by the article. The source does not print the Euclidean algorithm. Withhold the match under a rule requiring the intermediate gcd to be written. Do not infer the converse from coprimality alone. For instance $17$ is coprime to $6$ yet leaves remainder $5$.

## 828458 · The field identification in 1910

[The release](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsPadicAlgClRingEquivComplexCompEqOfCountabl.lean#L31-L35) invokes the classification of uncountable algebraically closed fields of characteristic zero. [The next extension step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsPadicAlgClRingEquivComplexCompEqOfCountabl.lean#L37-L42) uses an initial isomorphism to handle prescribed embeddings. The [arithmetic consumer and exact span](lift36-uses.csv) are recorded separately.

Ernst Steinitz, *Algebraische Theorie der Körper*, Journal für die reine und angewandte Mathematik 137 (1910), [p. 301, §23(6) and §24](https://raw.githubusercontent.com/KokunoYumeto/modern-latex-manuscripts/06cc36ad0dc966047c655c3ec9b17c00810bcfa1/sources/steinitz/Steinitz_21/07_1910_fields/source/source_1910_fields.pdf#page=135), [uses uniqueness at fixed characteristic and transcendence degree](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/06cc36ad0dc966047c655c3ec9b17c00810bcfa1/sources/steinitz/Steinitz_21/07_1910_fields/de/steinitz_1910_fields_de_sec23-24.txt#L265-L271) to [identify the complex numbers with the field of all algebraic functions of one or more variables](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/06cc36ad0dc966047c655c3ec9b17c00810bcfa1/sources/steinitz/Steinitz_21/07_1910_fields/de/steinitz_1910_fields_de_sec23-24.txt#L280-L298). This is a concrete application of classification. Over the complex constants the algebraic closure of a rational function field in finitely many variables has cardinality continuum. Adjoining the variables and then algebraic elements leaves this infinite cardinal unchanged. The transcendence degree over the prime field must equal this uncountable cardinal. Match transcendence bases, then extend to algebraic closures.

The digitized German text serves as a line locator. I compared it visually against printed p. 301, PDF page 135, in the [archived scan with recorded checksum](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/06cc36ad0dc966047c655c3ec9b17c00810bcfa1/sources/steinitz/Steinitz_21/00_checksums/SHA256SUMS.txt#L420). The snapshot date is separate from the 1910 publication. No modern translation is used to establish the historical attribution. Steinitz's example does not involve an uncompleted $p$-adic field or extension of a specified embedding. The [first comparison](places33.md) uses a completed field. Two applications at the classification step still leave its narrower target open.

## G31 · One trial per word and level

This is a new deduction from the [prime-level calculation](chain35.md), with no historical credit. Keep the same hypotheses, notations and scalar attainment argument. There are finitely many allowed log offsets $S_i$ on word $i$, counted with total size $N=\sum_i|S_i|$. The spread may not exceed $D$. The earlier enumeration scans every band and each possible distinguished word and level inside it. In fact **at most $N$ scalar trials** suffice.

Fix a distinguished word $j$ and its level $y$. For each $r$ in the union of the sets define $P_i(r)=S_i\cap[r,r+D]$. Keep $r$ if every $P_i(r)$ is nonempty. Among the retained $r\in[y-D,y]$, take the least if $A>\beta$ and the greatest otherwise. If none exists discard this trial. Set $x_j=y$ and take the respective least or greatest member of every other $P_i(r)$. This minimizes

$$
 c=(A-\beta)\sum_i \alpha_i x_i
$$

among **all** tuples of spread at most $D$ with the specified word and level. Indeed every tuple occurs in the band starting at its minimum. As a nonempty band moves to the right both its least and greatest elements in each fixed set are nondecreasing. Comparing the weighted sums in the appropriate direction proves the claim.

For every feasible slack $z$ the scalar objective, up to an additive constant, is

$$
 f(B+Ay-c+(1-\alpha_j)z)-c-\alpha_j z.
$$

Decreasing $c$ increases the argument of the increasing function $f$, preserves its nonnegative domain and reduces the subtracted charge. The minimizing tuple therefore works for all slack values. The [one-variable maximization](chain35.md) is unchanged. This proves exactness for the scalar problem and an upper bound for tied data.

If every set equals $S$, then for $A>\beta$ take all other levels equal to $m=\min(S\cap[y-D,y])$. The charge is $(A-\beta)(m+\alpha_j(y-m))$, nondecreasing in $\alpha_j$. For $A\le\beta$ use $m=\max(S\cap[y,y+D])$ and the same monotonicity holds. Since $z\ge0$, a word of minimum rank is always sufficient in the common-set case. Unequal allowed sets can invalidate this shortcut.

**Implementation.** Sort all word-level events. As $r$ increases keep one queue of current entries per word and update the weighted sum of the chosen endpoints. Each entry enters and leaves at most once. Save the total at each feasible band. For each $(j,y)$ find the designated feasible band by binary search and replace the endpoint of word $j$ in its sum by $y$. This costs $O(N\log N)$ comparisons and arithmetic operations before the scalar maximizations, with $O(N)$ space. It assumes exact comparisons and does not address the cost of constructing the prime lists.

A tempting shorter rule fails. For $S_1=\{0,2\}, S_2=\{0,4\}, S_3=\{3,4\}$ and $D=2$, force $x_1=2$. An upper endpoint equal to the maximum of $y$ and all the individual minima gives $3$. Its band $[1,3]$ misses the second word. The feasible band $[2,4]$ attains $(2,4,3)$. With $A-\beta=1$ and equal ranks its least cost is three.

**Replay.** [The script](lift36.py) compares every attainable distinguished word and level with complete enumeration for 6,174 finite instances. Of these, 1,260 are infeasible and 22,608 word-level pairs are attainable in total. It checks the Sylvester recurrence and, with the cache argument, verifies the archived PDF digest and the printed-page markers. These are finite checks and source controls.
