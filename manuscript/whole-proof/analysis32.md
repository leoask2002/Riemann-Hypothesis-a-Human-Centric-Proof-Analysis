# A07 · A finite prime sum for one fixed target

The [earlier comparison](../../reconstruction-v2/analytic-01-07.md) requires a named primitive character, fixed positive weights and the same centered sum at every argument. Two earlier applications preserve different parts. **Both are constituents.** The equivalence below is a deduction of this review, conditional on the cited analytic inputs. It supplies no estimate on the required windows.

## Two earlier applications

Olivier Ramaré and Robert Rumely, *Primes in arithmetic progressions*, [publisher TeX](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L1-L10) on the coauthor's site, [last revision listed 10 January 1995](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L69-L88), [snapshot 13 October 2026](https://github.com/ramare-olivier/ramare-olivier.github.io/commit/592d6cc2cc95991163613096c7a50154072b21e0). The authors [credit McCurley and Stechkin](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L285-L290). Their [real sums and five coefficients](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L294-L323) use the same kernel $n^{-\sigma}-\kappa n^{-\sigma_1}$ across the powers. Let $\chi_m$ induce $\chi^m$ for the [chosen primitive $\chi$](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L589-L599). Then $\chi_1=\chi$ with the same conductor, a fact [already used in Lemma 3.4.3](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L643-L654).

[Lemma 3.4.5 and (3.5.1)–(3.5.2)](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L681-L713) restore the omitted prime powers separately at every admissible $\sigma$. In (3.5.1) restrict the polynomial sum to $(n,k)=1$. At $p\mid k$ even $\chi^0(p)$ is zero and $\arg 0$ is undefined. Giving zero the angle zero would insert the strictly positive $P(0)$. On units $P(u)=8(0.9126+\cos u)^2(0.2766+\cos u)^2$. The [consumer](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L739-L770) sets $t$ to the ordinate of the named zero, $|t|\ge1000$. The $m=1$ term retains $-a_1/(\sigma-\beta)$, giving $w=a_1/a_0>0$ in (3.6.2). This is a genuine return to the target. The four positive powers occur at heights $mt$. The [different construction in §4.3](https://github.com/ramare-olivier/ramare-olivier.github.io/blob/592d6cc2cc95991163613096c7a50154072b21e0/Maths/rumely.tex#L1299-L1329) does preserve an arithmetic sum for each $x$, but with all characters and progression phases. Combining these passages into a single earlier use would change the argument.

[Jacob Denson, *Number Theory*](https://github.com/jdjake/Notes/blob/08cb9a24de265b6a9f5b37bf8bb066824b6055cf/Math/DiscreteComputingLogic/NumberTheory.tex#L5-L6), [16 January 2024 snapshot](https://github.com/jdjake/Notes/commit/08cb9a24de265b6a9f5b37bf8bb066824b6055cf), [Black Box Friday](https://github.com/jdjake/Notes/blob/08cb9a24de265b6a9f5b37bf8bb066824b6055cf/Math/DiscreteComputingLogic/NumberTheory.tex#L789-L800). For a character modulo $q$ induced by $\chi^*$ of conductor $d$, the unsmoothed primitive sum minus the induced sum equals
$$
\sum_{p\mid q,\ p\nmid d}\log p\sum_{1\le j\le\log_p x}\chi^*(p)^j.
$$
Its magnitude is at most $\omega(q)\log x$. The [next formula](https://github.com/jdjake/Notes/blob/08cb9a24de265b6a9f5b37bf8bb066824b6055cf/Math/DiscreteComputingLogic/NumberTheory.tex#L802-L807) includes the resulting $O(\log q\log x)$ cost. The notes state the full truncated formula without proof. Only the prime-power calculation is used. It does not retain a weighted family and return a zero bound for a named member.

## A test without logarithmic derivatives at one

Fix a primitive $\psi$ of conductor $N$, [apply the primitive-image construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105-L114) to [the cyclic group $H=\langle\psi\rangle$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L121-L121) at that modulus, and put $o=|H|$, $w=1/(3o+1)$. Use weights $a_1=1$ for the principal character and $a_\chi=w$ for every other member, as in [the level](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L32-L38). Write $\chi^*$ for the primitive inducer. The map on $H$ is injective since induction back to $N$ recovers the original character. In particular $\psi^*=\psi$ [belongs to the image](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L123-L124). Let $G$ denote [the primitive family sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L41-L52) with [its original centering](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L10-L22).

Choose any fixed $a>1,\ \delta>0,\ 0<\theta<1$. Define
$$
K_a(t)=(t-a^{-1})_+-(t-1)_+,\qquad
S(y)=\sum_{\substack{n\le ay\\(n,N)=1}}\Lambda(n)
\big(1-w+wo\,{\bf1}_{\psi(n)=1}\big)K_a(y/n).
$$
Every term is nonnegative. **All $L(s,\chi^*)$ for $\chi\in H$ are zero-free in $\Re s>\theta$ if and only if**, for every $\eta>0$, arbitrarily large $Y$ satisfy
$$
\int_Y^{Y^{1+\delta}}\!\!\big(y\log a-S(y)\big)_+\,y^{-1-\theta}\,dy\ \le Y^\eta .
$$
Use the usual pole convention at one or the release's assigned nonzero zeta value. This criterion tests the whole family, including the named character. No uniformity in $N$ is assumed.

**From windows to zeros.** Write $S^*$ for the sum over all $n\le ay$ with coefficient $\sum_{\chi\in H}a_\chi\chi^*(n)$ in place of the unit restriction and its factor. Orthogonality gives exactly the stated coefficient on units. At $p\mid N$ let $H_p$ consist of the characters whose conductors are prime to $p$. By the Chinese remainder theorem these have trivial local component at $p$, so evaluation $\chi\mapsto\chi^*(p)$ is a homomorphism on $H_p$. Put $h_p=|H_p|$ and let $d_p$ be the order of its image. At $p^j$, $j\ge1$, the weighted coefficient is
$$
b_p(j)=1-w+wh_p{\bf1}_{d_p\mid j}>0.
$$
Thus $S^*\ge S$. Subtraction term by term gives
$$
G(y)-a^{-1}G(ay)=y\log a-S^*(y)\le y\log a-S(y).
$$
All linear terms cancel, including every logarithmic derivative at one. This inequality transfers the very same window majorant.

Set $g(u)=G(e^u)$ and $b=\log a$. Take [the released transform](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L248-L254) with [its pole data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L336-L379) and the [boundary exclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/CharFamilyLFunctionNeZeroOfOneLeRe.lean#L9-L20). Denote the original transform by $\Phi$. The transform of $g(u)-a^{-1}g(u+b)$ for $\Re s>2$ is
$$
(1-a^{s-1})\Phi(s)+a^{s-1}\int_0^b g(v)e^{-sv}\,dv.
$$
The finite integral is entire by compact domination. Every pole $\rho$ has $0<\Re\rho<1$, so the multiplier never vanishes there and is positive at real poles. The residues retain precisely the [required signs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauZeroFreeCriterion.lean#L15-L23). The pole set, isolation and differentiability away from poles persist. Measurability and the $O(e^{2u})$ bound follow from those of $g$. Substituting $u=\log y$ now gives the hypothesis of [landau_window](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83-L89) for the difference. Every pole has real part at most $\theta$. The [zero set](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauZeroFreeCriterion.lean#L9-L13) includes every offending family zero.

**From zeros to windows.** Induction removes only Euler factors whose new zeros have real part zero. For $c=2$, Mellin inversion gives
$$
 S(y)=\frac1{2\pi i}\int_{(c)}
 \left(-\sum_{\chi\in H}a_\chi\frac{L'}L(s,\chi)\right)
 \frac{a^{s-1}-1}{s(s-1)}y^s\,ds .
$$
Here every character is taken modulo $N$. The transform of $K_a$ against $t^{-s-1}dt$ follows by integrating the two ramps for $\Re s>1$. Continuity and quadratic vertical decay justify inversion, and absolute convergence allows summation. Move the line to $\sigma_0=\theta+\epsilon<1$, $\epsilon>0$. Only the principal term contributes a pole at one, of residue $y\log a$ after multiplication.

For clarity, the logarithmic derivatives are $O_{N,\epsilon}(\log(2+|t|))$ at large heights throughout the intervening strip. On the disk centered at $2+it$ of radius $2-\theta-\epsilon/2$, each $L$ is holomorphic and zero-free at large $|t|$. Subtract the period mean from the coefficients and use partial summation with bounded partial sums, treating the mean times zeta by the analogous floor-function integral. This gives $|L|\ll_{N,\epsilon}1+|t|$. Choose a holomorphic logarithm with bounded center value from the Euler product. Its real part is bounded above by $O_{N,\epsilon}(\log(2+|t|))$. Borel–Carathéodory on the disk shrunk by $\epsilon/4$ and Cauchy's derivative estimate on the disk shrunk by another $\epsilon/4$ give the claim. Horizontal integrals vanish and the new vertical integral is $O_{N,a,\epsilon}(y^{\theta+\epsilon})$. Taking $(1+\delta)\epsilon<\eta$ proves the window inequality for every sufficiently large $Y$.

**A finite test on integers.** Equivalently require, for every $\eta>0$, arbitrarily large integers $M$ with
$$
 \sum_{M\le m\le M^{1+\delta}} \frac{(m\log a-S(m))_+}{m^{1+\theta}}\le M^\eta .
$$
The contour bound proves this for all sufficiently large $M$, by summing $O(m^{-1+\epsilon})$ with $(1+\delta)\epsilon<\eta$. Conversely on each $[m,m+1]$ the deficit varies by $O_a(\log(2m))$. Indeed $K_a$ is continuous and piecewise linear, and the only possible nonzero slopes of $S$ are bounded by $(4/3)\sum_{m\le n\le a(m+1)}\log(n)/n$. Weight each interval by at most $m^{-1-\theta}$ and include the last partial interval. The integral is at most the displayed sum plus $O_{a,\theta}(M^{-\theta}\log(2M))$. Using exponent $\eta/2$ in the sum therefore suffices. Each candidate window now requires only finitely many prime powers up to $aM^{1+\delta}$. The quantifier over arbitrarily late windows remains.

## The exact price of changing the modulus

A second calculation keeps the original centering. Define $G_N$ by using the members of $H$ at modulus $N$ with those same weights, replacing the principal linear coefficient $1+\gamma$ by $1+\gamma+\sum_{p\mid N}\log p/(p-1)$, where $\gamma$ is Euler's constant. This definition is specific to this comparison. The release [admits a principal character only at level one](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L24-L32).

At every $y\ge1$, removing the Euler factor at $p$ changes the logarithmic derivative at one by $\log p\sum_{j\ge1}\chi^*(p)^j/p^j$, using the finite part for the principal term. The removed ramp accounts for $(y/p^j-1)_+$ against the same coefficient. Subtracting leaves
$$
 G_N(y)-G(y)=\sum_{p\mid N}\log p\sum_{j\ge1}b_p(j)\min(1,y/p^j)
 =\sum_{p\mid N}\log p\left((1-w)F_p(y)+wh_p F_{p^{d_p}}(y)\right),
$$
where $F_q(y)=m+yq^{-m}/(q-1)$ for $m=\lfloor\log_q y\rfloor$. This follows by summing a geometric tail. Thus the difference is nonnegative and equals
$$
\left(\sum_{p\mid N}(1-w+wh_p/d_p)\right)\log y+O(\log N).
$$
Indeed $|F_q(y)-\log_q y|\le2$ and $1-w+wh_p<4/3$. The logarithmic order is necessary for every fixed $N>1$. The original [upper window condition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L41-L45) is unchanged between these two centered versions for fixed $N$. One way uses the sign. In the other direction use exponent $\eta/2$ and add the difference to the majorant. Its weighted integral is $O_{N,\theta}(Y^{-\theta}\log(2Y))$.

**Two failed shortcuts.** Removing the $p$-terms from the ramp alone misses a linear term. For the whole family its coefficient is strictly positive as soon as $N>1$. The sign also need not hold for an individual summand. For the quadratic character modulo 5 induced to modulus 15 the local sequence at 3 is $(-1)^j$. At $y=3$ the difference divided by $\log 3$ is $-3/4$ and at $y=9$ it is $-1/4$.

[Exact tests](analysis32.py) check the trigonometric polynomial, two signed controls and 2,300 local scale cases for the 47 primitive targets of conductors $N>1$ dividing 105. The tests compare direct character sums, the closed correction and the change under dilation. They do not verify the analytic input theorems.
