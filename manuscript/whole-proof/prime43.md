# G13, G14 and J14 · Which Galois directions need testing?

**Conditional deduction.** In the [linear probe argument](probes31.md) one can remove at least half the order of a prime-to-$\ell$ quotient from the generator count. This applies to the original Case I hosts, simultaneously over the requested weight interval. The saving is additive in the generator count. It need not halve the number of tests, and gives no bound on prime norms.

The result concerns the comparison of [two-sided points](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FOneCharU.lean#L58-L65) in the proof of [CountI](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L58), before abstracting to [the two hypotheses in G13](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110-L172). The [actual caller](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49-L54) has the point inputs. At G14 [the exterior sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L49-L231) applies CountI to a filtered prime set separately at each weight. [PointHV](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L16-L18) still takes a separate interior estimate. The following calculation retains those quantifiers. It does not assume Frobenius trace information for representations outside the two-sided point argument.

## Finite test and bound

Fix a [big host](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L148-L192), $t\ge2$ and an odd prime $\ell$ occurring in [Case I](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L208-L215) at some $1\le e<t$. Write $N$ for its level, $P=p_K(\chi)$ for [the distinguished prime](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L50-L67), $K=\mathbb Q(\sqrt{-P})$, $m=\operatorname{lcm}(N,\ell)$. By the exclusions $P\equiv3\bmod4$, $\ell\ge5$ and $P\nmid m$. The absolute discriminant is $P$. Thus the field of [Review 30](arith30.md) is $F_0=K(\mu_{mP})=\mathbb Q(\mu_{mP})$. Take its two successive maximal elementary abelian $\ell$-extensions unramified away from $\ell$, ending at $F_2$. Put
$$
 G=\operatorname{Gal}(F_2/K),\qquad
 B=\operatorname{Gal}(F_0/K),\qquad
 A=B/B_\ell,\qquad U=\ker(G\to A).
$$
Here $B_\ell$ is the Sylow subgroup. The action on $V=U/(U^\ell[U,U])$ by conjugation factors through $A$. Let $d=\dim_{\mathbb F_\ell} V$, $k=\overline{\mathbb F}_\ell$.

For all eligible $e$ and host characters $\psi$ of [the required parity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L104-L104), take $\lambda=\overline{\kappa^e\psi}$ on $G_K$ with $\kappa$ cyclotomic. These characters factor through $A$. Take all conjugates and form the set
$$
 \mathcal D=\{1\}\cup\bigcup_\lambda\{\lambda,\lambda^{-1},\lambda^2,\lambda^{-2}\},
 \qquad d_*=\sum_{\xi\in\mathcal D}\dim_k(V\otimes k)_\xi .
$$
The sum of these eigenspaces is defined over $\mathbb F_\ell$, since Frobenius permutes the set and the sum of the usual character projectors is fixed. Use lifts of a basis of this **subspace** of $V$. They need not generate $U$.

With $b$ generators of $A$, the [Review 31](probes31.md) bound becomes
$$
  3\min\{1+d_*+d_*^2+d_*^3,\ 360(d_*+1)\}+1+2b,
  \qquad d_*\le d-|A|+|\mathcal D|+1\le d-|A|/2 .
$$
This excludes the two small norm-control probes as before. It bounds the number of split places needed to detect the exact minimum trace valuation of each comparison and distinguish different characters at a fixed weight. The field and list can depend on $\ell$. The bounded integer controlling all primes still needs the original global data.

## Why only these directions occur

Use [the residual diagonal reduction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/IsPtOf.lean#L124-L145), [the common inertia eigenvalues](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/PtIneL.lean#L80-L86) and the level and continuity arguments of [Review 30](arith30.md). Compare two selected points for the same $e,\psi$ or one point and its diagonal target. When their trace difference is nonzero, divide by a value attaining the least valuation and reduce. The resulting nonzero class function $L$ factors through $G$ and kills $I^4$, where $I$ is the ideal generated by $u-1$ for $u\in U$ in $k[G]$. This is precisely the larger-subgroup version in [Review 31](probes31.md). Its key inputs are the three coordinate projectors at one inertia element and the decomposition of a closed walk with four distinguished differences into at least two cycles of positive valuation. It does not require the representations themselves to descend to $G$.

Take the largest $j\le3$ for which $L(I^j)\ne0$. Consider
$$
 f(a_0,\ldots,a_j)=L\big(a_0(u_1-1)a_1\cdots(u_j-1)a_j\big).
$$
Each $a_i$ can be read in $A$ using arbitrary lifts. Changing a lift inserts an extra factor in $I$, so makes no difference. The expression is multilinear in the classes of the $u_i$ in $V$ since the map $u\mapsto u-1\bmod I^2$ is additive and kills $\ell$th powers. Some choice gives a nonzero value by the definition of $I^j$.

Fix any slot $a_i$ and translate it by $a\in A$. Use a single lift of $a$ in the original Galois group. The product of the characteristic polynomials of the two matrices of that lift annihilates each matrix. Expand the other differences into words, use that common recurrence on their trace differences, divide by the same minimum-value element and reduce. The recurrence has polynomial
$$
 ((T-1)(T-\lambda(a))(T-\lambda(a)^{-1}))^2.
$$
Indeed both representations have that residual eigenvalue multiset. This argument applies to **every slot**, including the first. Translations on the finite abelian group $A$ diagonalize over $k$ since $\ell\nmid|A|$. Every character in that slot kills $\ker\lambda$, and evaluation at a generator of the cyclic image of $\lambda$ forces it to be $1,\lambda$ or $\lambda^{-1}$.

Conjugating the $i$th difference by a lift of $a$ replaces the adjacent slots by $a_{i-1}a,a^{-1}a_i$. On a product of Fourier characters the resulting multiplier is the ratio of the adjacent characters at $a$. Hence any eigendirection in $V\otimes k$ outside $\mathcal D$ contributes zero. This follows either by character orthogonality or by comparing coefficients of the product characters. Multilinearity now gives a nonzero value on the chosen basis. Moving intervening lifts to the right conjugates later directions but preserves the chosen subspace. Expand again in its basis. For some resulting product the last slot is a nonzero combination of at most three characters.

An inertia element with primitive cyclotomic residue distinguishes those three values because $\ell-1\nmid 2e$ and the local finite component squares to one. Thus the powers $0,1,2$ suffice by Vandermonde. Expanding the differences gives the short-word bound, including $j=0$. For the linear alternative the [sample proof](probes31.md) uses only a nonzero short word, the degree-three truncation and two lists of three-by-three matrices. Those hypotheses still hold with $d_*$ variables per list of generators. The additional $1+2b$ character checks are unchanged. [Degree-one Chebotarev](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ChebotarevDegreeOne.lean#L17-L64) realizes these classes. No shortening of the screen on arbitrary unused labels is inferred.

## Why the saving is strict

Let $F=F_0^{B_\ell}$, so $\operatorname{Gal}(F/K)=A$. It contains $\mu_\ell$, since the action on those roots has order prime to $\ell$. Let $F'$ be the maximal elementary abelian $\ell$-extension of $F$ unramified away from $\ell$. Then $F'F_0/F_0$ is elementary abelian and unramified away from $\ell$, so $F'$ lies in the first layer. Restriction gives an $A$-equivariant surjection $V\to\operatorname{Gal}(F'/F)$, without requiring $F'$ disjoint from $F_0$.

The latter group surjects onto the Kummer dual of the ordinary units modulo $\ell$th powers. Indeed adjoining $\ell$th roots of units is unramified away from $\ell$ by the unit discriminant there. These units inject modulo powers into $F^\times/F^{\times\ell}$ by finite valuations. The free unit lattice has rational character equal to the regular character of $A$ minus the trivial character. This follows from Dirichlet's logarithm map since $K$ is imaginary quadratic and $A$ acts freely and transitively on the infinite places of $F$. To reduce this statement, extend the lattice over a splitting unramified extension of $\mathbb Z_\ell$. The character idempotents are integral because $|A|$ is a unit. Each direct summand has unchanged dimension on reduction. The torsion units contribute exactly $\mu_\ell$ modulo powers as an $A$-module, also if higher roots are present, by powering down the cyclic primary part. Thus after dualizing into $\mu_\ell$ the free part gives every character except the cyclotomic one and the torsion adds a **trivial** character.

In particular, among the $|A|-|\mathcal D|$ omitted directions all but possibly one occur in $V$. This proves the first rank inequality. Neither the possible missing direction nor the torsion twist can just be dropped.

By CRT there is a simultaneous negation on $\mu_m$ fixing $\mu_P$ and hence $K$. Its image in $A$ has order two. It acts trivially under every $\lambda$ because $\psi(-1)=(-1)^e$. Therefore $|\mathcal D|\le |A|/2$. There is at least one further omission in this half. The nontrivial even quadratic character modulo eight is available since $16\mid N$ and $P$ is odd. It is trivial on inertia at $\ell$, whereas every nontrivial member of $\mathcal D$ is nontrivial there by the local square condition and $\ell-1\nmid2e$. Thus $|\mathcal D|\le |A|/2-1$, proving the second inequality. Removing the parity condition fails even with the trivial finite character at weight one.

## Count for the exterior filter

For $\ell\nmid N$ let $X$ be the full character group of the host quotient $U_N/H$ and put $B_0=|X|/2$. Its order is prime to $\ell$ because the host group of characters is generated by the initial character, the even dyadic page and two quadratic characters, and $\ell\notin B_\chi$. Write
$$
 E=\{\pm e\bmod(\ell-1):1\le e<t,\quad \ell-1\nmid 2e\}.
$$
Then with splitting coefficients and all of [the Case I filter](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L167-L177),
$$
 |\mathcal D|=1+B_0|E|+|X^2|\,|2E\setminus E|.
$$
Indeed $\omega=\bar\kappa$ and the characters of $X$ vary independently by CRT with $P,N,\ell$ pairwise coprime. At each residue in $E$ the required parity selects half the characters. Each square has a preimage of either sign by multiplication by one of the odd auxiliary quadratic characters. Thus over $2E$ all squares occur. In the intersection with $E$ they are already present because those residues are even. Zero occurs in neither set. One may implement membership of a residue $r$ in $E$ by summing $\frac1{\ell-1}\sum_\eta\eta(s^{-1}r)$ over distinct $s\in E$, in multiplicative coordinates on the cyclic group of exponents. This is the character indicator used below. When $\ell\mid N$, keep the union defining $\mathcal D$ instead of asserting independence.

For the trivial initial character, page two, $q_1=11$, $d_{\rm aux}=23$, $t=2$, $P=7$ and $\ell=5$, the [pair congruences](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L26-L26) and Big hold. Here $p_{\rm One}=3$ and $h_\star=1$ by the imaginary quadratic Minkowski bound $2\sqrt7/\pi<2$. Thus $N=4048$ and $\ell$ is outside the excluded set. The order of $B$ is $8\cdot10\cdot22\cdot4\cdot3$, with 5-part five, giving $|A|=4224$. Since $X=C_4\times C_2\times C_2$, the two signed residues $1,3$ and one new square residue $2$ give $|\mathcal D|=19$. The ordinary units alone let us discard at least **4,204** generator dimensions. [The S-unit calculation](units43.md) strengthens this to **4,216**. This avoids assuming a class group rank for $F_0$. The example checks the host and Case I conditions only. It does not certify any additional thresholds in an arbitrary supplied CountI witness.

## Earlier applications and failed comparisons

[The four records](prime43-uses.csv) attach to the consuming arithmetic paths. The comparisons are constituents of this conditional argument. They give no new whole match in the release.

* [Anwesh Ray](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/209329/source0.tex#L1692-L1736) uses [polynomial projection](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/209329/source0.tex#L1516-L1572) to isolate a root direction in a stable congruence image. Its eigenvalue differences may consume precision. Here the inertia projectors have unit denominators. This is a different use from [the finite exceptional set in Review 32](signed32.md).
* [Antoine Labelle](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RepresentationTheory/Character.lean#L132-L142) uses the intertwining-space dimension to establish orthogonality over a splitting field with invertible group order. This supports the frequency comparison on $A$. Applying it to $G$ could fail in characteristic $\ell$.
* [Bhattacharya, Ray and Sujatha](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/208361/source0.tex#L2207-L2280) apply [the order and disjointness calculation](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/208361/source0.tex#L1818-L1860) to exclude cancellation of a twist, obtaining individual Bernoulli integrality. The totally real field and even exponent there do not supply the lengths required here. The application differs from [Review 28](primary28.md) but shares authors and proof inputs.
* [Michael Stoll](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/LSeries/PrimesInAP.lean#L216-L233) multiplies a finite character indicator by the von Mangoldt weight to select a prescribed residue class. This is the averaging calculation on the cyclic group used above, with the characters indexed oppositely. No estimate for the selected weights follows from the identity alone.

The primary-source search did not find an earlier application combining these reductions with a single bounded trace integer before all coefficient primes. Even a complete probe list does not prove ordinary nonvanishing at the same specialization. [The interior, minus and dyadic charges](twist40.md) remain separate at J14.

[Finite checks](prime43.py) enumerate 576 character windows and 13,122 matrix-unit identities, and check the example. They test neither the input Galois representations nor the class groups. The deduction is outside Lean.
