# G13 · Which primes can divide the full trace product?

For a fixed nonempty finite list of trace labels, the integer used in the proof has a prime factor outside any prescribed finite list once the primitive order is sufficiently large. The result below gives an explicit threshold and the multiplicities at primes dividing the order. It applies to the full product. It does **not** force any such factor into the least integer for the actual admissible representations. A label need never occur. The [four source comparisons](arith35-uses.csv) include a second application for local step 1361221. G13 remains open as a historical composition.

## A second use of the residue norm implication

[§1361221, cop_norm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L29-L33) takes a prime ideal containing the rational prime $p$ and $p\nmid N$. Since its norm divides $p^{[K:\mathbb Q]}$, the norm is coprime to $N$. The [consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L131-L136) uses this unit to evaluate an inverse Dirichlet character and exhibit a root of unity.

In his 2014 notes, Holden Lee [defines the power residue symbol](https://github.com/holdenlee/number-theory/blob/5a5ed25b38ee12605104604279a4858e69c002b2/cft-chapters/chapter7.tex#L39-L54) using coprimality with the **norm** of the prime. Line 51 spends this to keep the roots distinct. In [the first assertion of pr:hilbert-is-rec](https://github.com/holdenlee/number-theory/blob/5a5ed25b38ee12605104604279a4858e69c002b2/cft-chapters/chapter7.tex#L119-L138) he assumes instead a prime $b\nmid n$ with $a$ prime to $b$ and computes the symbol via [pr:leg-cft](https://github.com/holdenlee/number-theory/blob/5a5ed25b38ee12605104604279a4858e69c002b2/cft-chapters/chapter7.tex#L72-L90). For the comparison restrict to $K$ containing all $n$th roots of unity, as in [the initial setup](https://github.com/holdenlee/number-theory/blob/5a5ed25b38ee12605104604279a4858e69c002b2/cft-chapters/chapter7.tex#L26-L34), and a rational integer $a$ prime to the rational prime $p$ below $b$. Then $b\nmid n$ says $p\nmid n$. The condition from the definition follows from $\mathrm N b=p^f$. This is an implicit use of exactly the implication sought in the [local register](receipts/targets32.csv). Lee does not print the ideal divisibility argument. A stricter inventory requiring that particular derivation would retain only the [earlier Roblot comparison](local34-uses.csv) at this step. Independence is unverified.

For example take $K=\mathbb Q(\zeta_8)$, $b=(3+\sqrt{-2})$, $n=8$, $a=2$. The norm of $b$ is $11^2$ by the quadratic subfield. The quotient has characteristic 11 and contains $i$, giving a field of size 121 since $X^2+1$ is irreducible modulo 11. Thus $b$ is prime, $121$ is a unit modulo 8, and $2^{(121-1)/8}\equiv-1\bmod b$. The implication alone would not give $\mathrm N b\equiv1\bmod n$ without roots of unity in the field. Keeping $b$ and changing $n$ to 7 gives $121\equiv2\bmod 7$.

## The product on the original hypotheses

Fix $K,e,N,p,w$ as in [NumberU3U_s](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L30-L45). Write $q=\mathrm N w$, $A=q^e\ge7$. Use the [finite trace data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/Classifies.lean#L10-L30) before selecting the coefficient prime. Let $s$ be the number of labels, counted with multiplicities. The hypotheses give $|t_j|\le3$, $A t_j$ integral over $\mathbb Z$, and permutation of the list by every complex field automorphism. Set
$$
 x_j=A(t_j-1),\quad H(X)=\prod_{j=1}^s (X^2-x_jX+A^2),\quad
 D_r=\left|\operatorname{Res}(\Phi_r,H)\right|.
$$
Here $\Phi_r$ is the cyclotomic polynomial. The coefficients of $H$ are algebraic integers fixed by all automorphisms, so $H$ is monic over $\mathbb Z$. For a root of unity $z$ the quadratic is $-Az$ times the [original gap](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L121). Its modulus is at least $A^2-4A-1\ge20$. If $s=0$ all products are 1. Otherwise put $d=2s$.

The symmetry of the indexed roots gives each primitive order $r$ a common multiplicity $h_r$ for **each** primitive root. Thus $\prod_r D_r^{h_r}$ is the absolute [integer in the proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/FrobeniusTraceCountBoundOfRatEigensystemCount.lean#L329-L400). At every odd $\ell\ne p$, both $A$ and $z$ are units. For each index the selected classes inject into the label list, and the omitted quadratic factors are integral. This gives the [required product inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L146-L172) with a single integer, even if factors at 2 and $p$ are first removed. For the character application [only one order occurs](orbit33.md) when the fiber is nonempty. The larger family of all orders used below is allowed by NumberU3U_s for fixed $N$. No claim of unbounded orders at a fixed character level is needed.

## Exact local test and a large prime factor

At a prime $\lambda$, write $r=m\lambda^a$ with $\lambda\nmid m$. Count the roots of $H\bmod\lambda$ having **exact multiplicative order** $m$ over the algebraic closure, with algebraic multiplicity. Call this count $b_\lambda(m)$. Then
$$
 v_\lambda(D_r)>0\iff b_\lambda(m)>0,\qquad
 \varphi(\lambda^a)>d\ \Longrightarrow\ v_\lambda(D_r)=b_\lambda(m).
$$
In particular $m>\lambda^d-1$ excludes the prime. These tests include $\lambda=2,p$.

**Proof.** Work over $\overline{\mathbb Q}_\lambda$ with $v_\lambda(\lambda)=1$. Factor $H$ into its $d$ linear factors, including repeats. Every root $u$ is integral. Each primitive $r$th root is uniquely $\omega\xi$ of respective orders $m,\lambda^a$. The first component reduces injectively, the second to 1. Consequently the factor $\omega\xi-u$ has positive valuation precisely for a matching residue. Its order divides $\lambda^f-1$ for a residue degree $f\le d$ since the residue is a root of $H$.

In the second assertion $a>0$. For a matching $u$ and the unique matching $\omega$,
$$
 v_\lambda(u-\omega)=v_\lambda(u^m-1)\ \ge\ 1/d
$$
with infinity allowed. The quotient from the difference of powers is a unit and the field of $u$ has ramification index at most $d$. In contrast, $v_\lambda(1-\xi)=1/\varphi(\lambda^a)$ by cyclotomic conjugacy and $\Phi_{\lambda^a}(1)=\lambda$. This is strictly smaller. Each of the $\varphi(\lambda^a)$ distances to $\omega\xi$ therefore contributes that smaller amount, totaling exactly 1 per matching root. This proves the formula without a separability assumption on the reduction.

**Boundary test.** Take $A=7$, $t_1=1$, $\lambda=2$, $r=4$. Here $\varphi(4)=d=2$ and $H=X^2+49$. The reduction has two roots counted at 1, while $D_4=48^2$ has valuation 8. Replacing strict inequality by equality fails even on the finite trace hypotheses. These data test the product lemma only.

**Consequence.** Suppose
$$
 r>\max\{2d(d+1)^d,\ p^d\}.
$$
After removing all prime factors dividing $2pr$ from $D_r$, a factor greater than 1 remains. Every prime $\ell$ in this remainder satisfies $\ell^d\ge r+1$.

Indeed, for $\lambda\mid r$, either the exact formula bounds the valuation by $d$, or $\varphi(\lambda^a)\le d$. In that case $\lambda\le d+1$ and $\lambda^a\le2d$, so $m>\lambda^d-1$ and the valuation vanishes. If 2 or $p$ is outside $r$ it is excluded separately by the size test. Hence the removed part divides $r^d$. Meanwhile
$$
 D_r\ge20^{s\varphi(r)}>r^{2s}.
$$
For the last step, $\varphi(r)^2/r\ge1/2$ by the prime-power formula. For $r\ge36$ we have $\sqrt{r/2}\log20>2\log r$ by the value at 36 and monotonicity of $\sqrt r/\log r$. The threshold guarantees this range. Apply the first test with $m=r$ to the remaining primes.

This yields an unbounded set of prime divisors as $r$ varies, even after removing the primes of the order. For example at $t_1=1$, $A=7$, $D_{64}=(7^{32}+1)^2$ and its 2-adic valuation is exactly 2. The argument supplies no lower bound on the fraction of slots realized by actual representations. Compare the [distinction between arbitrary classifiers and admissible representations](trace-twenty-two.md).

## Size with an error independent of the number of primitive roots

Let $b=r/\operatorname{rad}(r)$, including $b=1$ for $r=1$, and $\rho=17/(4A)$. Then
$$
 \left|\log D_r-d\varphi(r)\log A\right|
 \le d\,\frac{\rho^b}{1-\rho^b}.
$$
For $r=64$, $A=7$ the error per label is below $2.33\cdot10^{-7}$. One may take the smaller of this upper error and the original $s\varphi(r)$ allowance and sum with multiplicities $h_r$.

**Proof.** For each $j$ let $\alpha,\beta$ solve $X^2-(t_j-1)X+1=0$, counting both roots. Their moduli are at most $2+\sqrt5<17/4$ by the quadratic equation. Divide the quadratic in $H(z)$ by $A^2$ to get $(1-\alpha z/A)(1-\beta z/A)$. For one root $\alpha$, the sum of the logarithms of absolute values over primitive $z$ is
$$
 -\Re\sum_{k\ge1}\frac{c_r(k)}{k}(\alpha/A)^k,\qquad
 c_r(k)=\sum_{z\text{ primitive of order }r}z^k .
$$
The series is absolutely convergent. For a prime power $l^u$, subtract the sum over all $l^{u-1}$th roots from that over all $l^u$th roots. This gives 0 unless $l^{u-1}\mid k$, then $-l^{u-1}$ or $\varphi(l^u)$ according as $l^u\nmid k$ or $l^u\mid k$. Multiplication over prime powers gives $c_r(k)=0$ unless $b\mid k$ and $|c_r(k)|\le\gcd(r,k)\le k$. Summing the geometric majorant over multiples of $b$ proves the claim, including $r=1$ directly.

## Earlier applications and the failed transfers

* **Dang.** The [resultant lemma](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207637/source0.tex#L786-L813) keeps the Cartesian product of conjugate Hecke values with multiplicities. The [general factorization](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207637/source0.tex#L418-L445) is explicitly conjectural. In the [worked level 61 case](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207637/source0.tex#L2051-L2083) the Yoshida factors have degrees 6 and 27, and neither contains $-7$. Specializing the integral product at a separated value explains how one obtains an integer. There is no all-prime bound for selectable finite subsets. The [primary author line](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207637/source0.tex#L78-L79) resolves the extra classification and abstract text in the archive's author field.
* **Ray and Shah.** The [primitive-order norm products](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188503/source0.tex#L1624-L1637) are [used to compute orders](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188503/source0.tex#L1641-L1668) for cyclic branched covers of torus knots. For odd $\ell\mid p$ and $\ell\nmid q$ the quotient at levels $k\le v_\ell(p)$ is a geometric sum with value $q$, so the norm is $q^{\varphi(\ell^k)}$. Other levels cancel. The [printed statement](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188503/source0.tex#L1619-L1622) switches the cover index and fails to interchange parameters when $\ell\mid q$. For the trefoil $(p,q)=(2,3)$ and $\ell=3$, $n=1$, it gives 9. The [Fox–Weber resultant](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/188503/source0.tex#L1338-L1349) with $X^2-X+1$ gives 3 for the printed degree 2 and 4 for the intended degree 3. This preserves the restricted calculation while rejecting the unrestricted transfer.
* **Bell.** The notes [derive the series](https://github.com/jordanbell2357/jordanbell2357.github.io/blob/62209879f8e82f16ea1b86cf4bed384e84d7df2f/LaTeX/mathematics/cyclotomic/cyclotomic.tex#L798-L827) and [use it for a lower bound](https://github.com/jordanbell2357/jordanbell2357.github.io/blob/62209879f8e82f16ea1b86cf4bed384e84d7df2f/LaTeX/mathematics/cyclotomic/cyclotomic.tex#L1518-L1536) in their [presentation of Vaughan's argument](https://github.com/jordanbell2357/jordanbell2357.github.io/blob/62209879f8e82f16ea1b86cf4bed384e84d7df2f/LaTeX/mathematics/cyclotomic/cyclotomic.tex#L1441-L1451). That proves no uniform upper bound on the trace product. The series belongs to the separate refinement above. No credit is taken as a historical use of the pinned G13 argument.

## Reproducing the checks

Run `python3 arith35.py`. The [script](arith35.py) computes $\operatorname{Res}(H,X^r-1)$ by the determinant of multiplication on $\mathbb Z[X]/H$, then divides out proper orders. For rational scaled labels it checks a second calculation. With $L_0=2,L_1=x_j,L_{k+2}=x_jL_{k+1}-A^2L_k$, the contribution of label $j$ to the all-roots product has absolute value $|A^{2r}-L_r+1|$ by factoring the quadratic. Reduction counts use gcd with $(X^m-1)^d$ and remove proper orders. A rational Taylor lower bound for the exponential certifies the tested log inequalities in both directions.

The script checks 3,456 products through order 144, including repeated labels, nonintegral rational traces and a complex conjugate pair. It runs 3,816 exact valuation checks, 8,100 exclusions and 1,065 large-order tests. These are overlapping checks of deductions from the finite trace inputs. They add no historical matches.
