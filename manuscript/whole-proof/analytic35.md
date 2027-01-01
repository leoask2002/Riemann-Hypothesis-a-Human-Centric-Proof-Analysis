# Can the same zero test use an unsmoothed sum?

**Yes, conditional on the analytic inputs below.** For any fixed admissible family, the released zero exclusion is equivalent to a one-sided test of ordinary prime-power sums on sparse integer samples. The test needs no logarithmic derivatives at one. The proof here uses the project's signed Landau theorem and standard Dirichlet series theory. It establishes no estimates on the required windows.

**Historical result.** An earlier textbook performs the exact forward transform of the general linear cutoff. I found no use there with the required prime-power coefficients at the logarithmic derivative. The [eight rows](analytic35-uses.csv) cover A03, A08, A19, A20 and four separate checks J04, J25, J-Aζ, J-log. All are constituents. These two texts leave both whole-use gaps unchanged. They cannot establish universal reassembly or the route of discovery.

## What the earlier authors do

The page numbers below are printed numbers. Link fragments count PDF pages from one. Both [publisher PDFs](analytic35-pdfs.csv) come from [Olivier Ramaré's repository, 13 October 2026](https://github.com/ramare-olivier/ramare-olivier.github.io/commit/592d6cc2cc95991163613096c7a50154072b21e0), before the pinned release. The authors and editions are identified in the files. Repeat use of one formula supplies one source.

### A03 and J04 · Which transform is applied?

Olivier Ramaré, [*Excursions in Multiplicative Number Theory*](https://doi.org/10.1007/978-3-030-73169-4), 2022, [Theorem 20.5, p. 214, (20.5)][p214]. He takes $w(t)=(1-t)_+$ in a forward integral with an absolute summability hypothesis. The result is
$$
 \sum b_n n^{-z}=z(z+1)\int_0^\infty
        \sum_{n\le y} b_n(y-n)y^{-z-2}\,dy .
$$
In Exercise 20-10(i) he asks for a continuation of zeta using this identity. Unlike the [earlier inverse formula](ops30.md), (20.5) already has the correct direction.

**Check on the release.** Take $b_n=a_n/n$, $z=s-1$, $q=\Re s>1$. The absolute cost is
$$
 \sum_{n\ge1}|b_n|\int_n^\infty (y-n)y^{-q-1}\,dy
 =\frac{\sum |a_n|n^{-q}}{q(q-1)} .
$$
Thus the exchange holds under the [actual summability assumption][ramp]. Each term gives $a_n n^{-s}/[s(s-1)]$. The [consumer][consumer] chooses $a_n=\chi(n)\Lambda(n)$ and adds a separate integrable centering term. Those choices, the identification with $-L'/L$ and [the family pole calculation][poles] are absent in (20.5). This is a whole use of the linear transform alone.

**Failed generalization.** In the proof on p. 214 the displayed formula contains an extra integral sign. The correct substitution is $\check w(z)=n^z\int_0^\infty w(n/y)y^{-1-z}dy$. Even with that repair, convergence of the weighted integral at one real part need not persist farther right for general $w$. Take $b_1=1$, all other terms zero, $w(t)=t^{-2}{\bf1}_{t\ge1}$. At $\sigma=1/2$ the absolute integral is $2/3$, while at $z=2$ it is $\int_0^1dy/y$. The actual linear cutoff vanishes for $y<n$, avoiding the failure.

### A08, J-log and J-Aζ · Three different limits

[Section 20.3, pp. 208–209, (20.3)][p208] sets $x=e^u$ and $s=c+2\pi i v$ in Mellin inversion, reads a Fourier transform and [recovers (20.4)][p209]. The author explicitly labels this reasoning formal. There is no [transfer of the power window][log] or [pair of normalized derivatives][coeff] of the same arithmetic function.

[Exercise 19-1, p. 193][p193] asks the reader to identify the real finite part at one. The proposed bound telescopes to a uniform tail $\le (N+1)^{-1}$ for $x\ge1$ after the first $N$ terms. Thus the difference $\zeta(x)-1/(x-1)$ tends to $\gamma$ from the right. Once analyticity of the filled product $g(s)=(s-1)\zeta(s)$, $g(1)=1$ is established, this limit also computes $g'(1)$. The exercise supplies neither that analytic extension argument nor the test of Lean's assigned value at one. Keep the [closer Mathlib comparison](prior-use.md).

### A19, A20 and J25 · What survives in a sum over heights?

Olivier Ramaré and Robert Rumely, *Primes in arithmetic progressions*, Math. Comp. 65 (January 1996), pp. 397–425. This is the published version of the [work used for A07](analysis32.md). Its section numbers identify the new applications.

* [§2, p. 399][rr399] keeps exactly $0<\Re\rho<1$ and identifies these zero sets under induction. [Lemma 4.1.3, p. 411, (4.1.5)][rr411] rewrites a sum for the dual character by replacing $\beta$ with $1-\beta$ and retaining $|\gamma|$. One of the two exponents is at most $1/2$. Both $\rho\mapsto1-\rho$ and $\rho\mapsto1-\bar\rho$ give this same **numerical** pair. In general the first sends the zero to the dual and the second to its original character. The displayed weights alone cannot certify the sign of the ordinate. No right-hand exclusion is applied to the inverse inducer at that point, as in [Claim.strip][strip].
* [Lemma 3.2.1, p. 401][rr401] bounds a logarithmic gamma derivative. [Lemma 3.3.2, p. 403][rr403] treats conductor one separately, then uses $a=(1-\chi(-1))/2$ with the paired zero sum. These gamma estimates apply to evaluation points to the right of one at large heights. The [released argument][reflect] checks the denominator at the original zero itself.
* [§4.3, pp. 414–415][rr414] substitutes primitive inducers to avoid the extra boundary zeros, then [uses the order at zero to bound an error term][rr415]. This order is zero for the principal inducer or an odd character and one for an even nonprincipal primitive character. Taking the principal character modulo $6$ directly instead gives order two, since both removed Euler factors vanish simply at zero and $\zeta(0)=-1/2$. The [level-one specialization][one] and the exception analysis [needed for A20](sources-twenty.md) remain missing.
* **Endpoint control.** [Lemma 4.1.1, p. 410][rr410] includes $|\gamma|=H$ in $N(H,\chi)$. Therefore the last integral in [(4.1.6)][rr411] covers $|\gamma|>H$. For the printed sum with $|\gamma|\ge H$, replace $N(H,\chi)$ by its left limit or add $(N(H,\chi)-N(H^-,\chi))\varphi_m(H)$ to that integral. This does not affect the pairing in (4.1.5). No failure of the paper's final numerical bounds is inferred.

## A deduction from the original hypotheses

Fix a [CharFamily][family], including all its positive real weights $a_i$ and the restriction that every principal character has modulus one. Fix $0<\theta<1$ and $\delta>0$. Define
$$
 B=\sum_{\chi_i=1}a_i,\quad c_n=\Lambda(n)\sum_i a_i\Re\chi_i(n),\quad
 h(x)=Bx-\sum_{n\le x}c_n .
$$
No closure under inversion is required. Write $v_+=\max(v,0)$.

**Criterion.** Every family member is zero-free on $\Re s>\theta$ if and only if for every $\eta>0$ there are arbitrarily large integers $M$ with
$$
 \sum_{j} (x_{j+1}-x_j) \frac{h(x_j)_+}{x_j^{1+\theta}}\le M^\eta,
 \qquad x_0=M,\quad x_{j+1}=\min\big(\lceil M^{1+\delta}\rceil,\ x_j+\lfloor x_j^\theta\rfloor\big).
$$
Stop upon reaching the upper endpoint. This uses $O_\theta(M^{(1+\delta)(1-\theta)})$ samples, as seen by counting steps on dyadic intervals. Each sample still requires a prime-power sum. The theorem changes the observable in [Review 32](analysis32.md), which used a finite dilation and a particular cyclic family. It makes no assertion uniform in the moduli.

**Why this is the same pole test.** For the original real family ramp put $g(u)=G_m(F,e^u)$. Each summand is locally absolutely continuous. On the complement of the knots, $g(u)-g'(u)=h(e^u)$, since $1-d/du$ sends $(e^u/n-1)_+$ to $-{\bf1}_{e^u>n}$, kills the linear terms in $e^u$ and sends $-ue^u$ to $e^u$. Values at knots do not affect the integral. Equivalently
$$
 G_m(F,y)-a^{-1}G_m(F,ay)=y\int_y^{ay}h(t)t^{-2}\,dt,\qquad a>1.
$$
In particular a one-sided deficit must have the indicated sign.

Let $\Phi$ be [the released function][poles]. For $\Re s>2$, integration by parts gives
$$
 \Psi(s)=\int_0^\infty h(e^u)e^{-su}\,du=g(0)+(1-s)\Phi(s).
$$
The boundary term at infinity vanishes by the given growth bound. The right side gives a function on the same domain as $\Phi$. All [PoleData conditions][data] persist. The new function in log scale is measurable with growth $O_F((1+u)e^u)$. Isolation and differentiability off the zero set follow from the original ones. Every pole has $0<\Re\rho<1$ by [boundary nonvanishing][bound] and conjugation. The multiplier $1-\rho$ is nonzero and positive at every real pole. In the released notation the new residue is $S_\rho/\rho$. Reversing the deficit reverses this mandatory real sign.

**Independent calculation.** For $\Re s>1$, the absolute integral for the step sum costs $\sum |c_n|n^{-\Re s}/\Re s<\infty$. Therefore
$$
 \Psi(s)=\frac B{s-1}+\frac1{2s}\sum_i a_i
 \left(\frac{L'}L(s,\chi_i)+\frac{L'}L(s,\bar\chi_i)\right).
$$
Each principal logarithmic derivative has leading term $-1/(s-1)$, giving a removable singularity in the sum. Its filled value is $B(1+\gamma)+\sum_{\chi_i\ne1}a_i\Re(L'/L)(1,\chi_i)=g(0)$. This calculation uses the ordinary punctured Laurent expansion. Passing to a zero set containing the assigned value of zeta still needs its nonvanishing. At every other zero the paired orders, weighted by $a_i/2$, sum to $S_\rho>0$. On compact subsets of $\Re s>1$ the growth bound above also permits all normalized moments at both centers by dominated differentiation. This is a check of the changed observable. It gives no earlier author credit.

**From samples to zeros.** On a step of length $d_j=x_{j+1}-x_j$, $|h(x)-h(x_j)|\ll_F d_j\log(2x_j)$ by the bound on individual jumps and the linear term. Thus the positive integral on $[M,M^{1+\delta}]$ with weight $x^{-1-\theta}$ is at most the displayed sum plus
$$
 O_F\left(\sum_j d_j^2 x_j^{-1-\theta}\log(2x_j)\right)
 = O_{F,\delta}((\log M)^2),
$$
using $d_j\le x_j^\theta$ and $x_{j+1}\le2x_j$. Use the sample condition with $\eta/2$ and absorb this error for large $M$. The substitution $U=\log M$ gives [WindowHypU][data] with majorant $h(e^u)_+$. Apply [landau_window][window] to the new pole data. Its zero set contains each offending zero.

**From zeros to samples.** Assume the zero exclusion and choose $0<\epsilon<1-\theta$. For half-integral $x=m+1/2$ use the truncated Perron kernel [Lemma 20.7, p. 209][p209] with $\kappa=1+1/\log x$, $T=x^2$ on $-\tfrac12\sum_i a_i(L'/L(s,\chi_i)+L'/L(s,\bar\chi_i))$. Absolute convergence justifies exchange. Since $|\log(x/n)|\gg 1/x$ for integer $n$, the truncation error is
$$
 \ll_F x^\kappa(x/T)\sum_{n\ge1}\log(2n)n^{-\kappa}\ll_F\log^2 x .
$$
Move the contour to $\theta+\epsilon$, crossing only the principal pole with residue contribution $Bx$ if present. For completeness the log derivatives are $O_{F,\epsilon}(\log(2+|t|))$ at large heights throughout this rectangle. Center a disk at $2+it$ of radius $2-\theta-\epsilon/2$. Every character and its conjugate have zero-free holomorphic $L$ there, with $|L|\ll_{F,\epsilon}1+|t|$ by partial summation of the periodic coefficients after subtracting their mean, using the floor-function integral for zeta. Choose the logarithm bounded at the center by the Euler product. Borel–Carathéodory after shrinking by $\epsilon/4$ bounds the logarithm by $O_{F,\epsilon}(\log(2+|t|))$. Cauchy's estimate after another shrink by $\epsilon/4$ bounds the derivative. The new vertical line is regular also at bounded heights. Thus the horizontal terms cost $O_{F,\epsilon}(x^\kappa\log T/T)$ and the vertical term $O_{F,\epsilon}(x^{\theta+\epsilon}\log^2 T)$. The half-integer and integer sums agree, with linear terms differing by $B/2$. It follows that $h(m)\ll_{F,\epsilon}m^{\theta+\epsilon}\log^2(2m)$ in absolute value. Summing over the mesh gives $O_{F,\epsilon,\delta}(M^{(1+\delta)\epsilon}\log^2 M)$. Choose $(1+\delta)\epsilon<\eta$. This direction gives the test for every sufficiently large integer $M$.

**Verification and limits.** [The replay](analytic35.py) compares 455 exact moment coefficients, 198 finite transform pairs, 8,192 prime-power dilation identities and the sign, endpoint, convergence and mesh controls. These finite tests supplement the argument. They do not check the infinite analytic theorems or establish the sample inequality. Run `python analytic35.py` for algebra. Add `--cache DIR` to check each PDF's Git object, SHA-256, length, page count and eleven page markers via Poppler. Name files by the SHA-256 digest of each raw URL in the [PDF register](analytic35-pdfs.csv). No PDF redistribution is needed.

[p193]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/ExcursionsInMultiplicativeNumberTheory.pdf#page=206
[p208]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/ExcursionsInMultiplicativeNumberTheory.pdf#page=220
[p209]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/ExcursionsInMultiplicativeNumberTheory.pdf#page=221
[p214]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/ExcursionsInMultiplicativeNumberTheory.pdf#page=226
[rr399]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.pdf#page=3
[rr401]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.pdf#page=5
[rr403]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.pdf#page=7
[rr410]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.pdf#page=14
[rr411]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.pdf#page=15
[rr414]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.pdf#page=18
[rr415]: https://raw.githubusercontent.com/ramare-olivier/ramare-olivier.github.io/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.pdf#page=19
[ramp]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L65-L114
[consumer]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L116-L130
[poles]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L248-L400
[log]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/WindowHypUOfWindowHyp.lean#L29-L56
[coeff]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/LandauCoeff.lean#L10-L28
[strip]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L59-L73
[reflect]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L35-L57
[one]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/CritLine.lean#L29-L32
[family]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L10-L45
[data]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauZeroFreeCriterion.lean#L9-L30
[bound]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/CharFamilyLFunctionNeZeroOfOneLeRe.lean#L9-L20
[window]: https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83-L89
