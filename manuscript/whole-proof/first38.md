# Two joins hidden behind a short list of statements

## A power bound at 1161391, the endpoint at 1161392 and the later use at 1199747

The original [strict inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/NormSmulLeOneOfPrimitiveBoundedPowers.lean#L121-L229) passes to [the closed radius](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/NormSmulLeOneOfPrimitiveBoundedPowers.lean#L231-L254) by taking roots of $p$. [The exported result](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/NormSmulLeOneOfPrimitiveBoundedPowersStatement.lean#L5-L6) meets [integrality from characters](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/IsIntegralOfDivisibleCharacters.lean#L22-L116) at [dvd_mul_of_norm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/HodgeTatePoints/FarsharpA.lean#L132-L186). The integrality input bounds the powers of the **same** scaled functional whose deviation from the derivation law is controlled. The two assumptions have different sources.

**Earlier application of the dominant term.** In [Fabrizio Barroero's file](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/Polynomial/GaussNorm.lean#L1-L5), Mathlib revision 0df444a of 21 August 2026, [lines 227–272](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/Polynomial/GaussNorm.lean#L227-L272) select the first maximizing index of each weighted coefficient sequence. On the antidiagonal of their sum every other product has one strictly smaller factor. The resulting reverse inequality [proves multiplicativity and constructs the absolute value](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/Polynomial/GaussNorm.lean#L274-L289). Reversing the tie rule works in the same way. This is a constituent comparison. There is no approximate coproduct, defect estimate or divisibility conclusion in that application.

### A real parameter avoids adjoining roots

Keep the original strict lemma's algebras, nonnegative functions $N_1,N_2$ and maps $\Delta,i,j$. In particular
$$
 N_2(\Delta x)\le N_1(x),\qquad N_2(i x\cdot j z)=N_1(x)N_1(z).
$$
Assume $N_1(y^n)$ bounded, $N_2(e)\le1$ for $e=\Delta y-i y-j y$, and $|p|=1/p$. For every $n\ge1$, writing $s_p(n)$ for the base-$p$ digit sum, we obtain
$$
 N_1(y^n)\le p^{s_p(n)/(p-1)}.
$$
This includes the closed endpoint at $n=1$ without algebraic closure in the norm lemma. The separate character argument retains its field assumptions.

**Proof.** For any **real** $0<r<p^{-1/(p-1)}$ set $d_n(x)=x^n/n!$ and $t_n=r^n N_1(d_n(y))$. By counting multiples of $p^a$ in $n!$,
$$
 v_p(n!)=\sum_{a\ge1}\lfloor n/p^a\rfloor=(n-s_p(n))/(p-1).
$$
The digit identity follows by expanding $n$ in base $p$ and summing geometric series. The absolute value on rational numbers is the normalized $p$-adic one by the ultrametric inequality and Bézout for integers prime to $p$. Hence $t_n\to0$. Also $r^m N_2(d_m(e))<1$ for $m>0$ by submultiplicativity.

If any $t_n>1$, take the last maximal index $k$, with $T=t_k>1$. This allows $k=0$. Put $s=i y+j y$. Then
$$
 d_{2k}(\Delta y)=d_{2k}(s)+\sum_{m=1}^{2k} d_{2k-m}(s)d_m(e),
 \qquad d_h(s)=\sum_{a+b=h} i(d_a(y))j(d_b(y)).
$$
After weighting by $r^h$, every term in the second sum is bounded by $T^2$. At $h=2k$ exactly $(k,k)$ has that size, since every competing pair has an index greater than $k$. Thus $r^{2k}N_2(d_{2k}(s))=T^2$ by the ultrametric inequality in both directions. Every positive-defect term in the first formula has strictly smaller weighted size. Its left side has weighted size at most $t_{2k}\le T$, a contradiction. Letting $r$ increase to the real endpoint gives the stated estimate by the factorial identity. No limiting argument in either algebra is needed.

**At the original use.** With $y=D/q$ in the convolution algebra, any $c\in O$ with $|c|\le p^{-s_p(n)/(p-1)}$ gives $q^n\mid cD^{*n}(a)$ for every $a$, where the power uses convolution. Indeed the pointwise norm is bounded by the same supremum norm and $O$ is exactly the unit ball in the coefficient field. For $n=p^j$ the scalar condition is the original one for every $j$. This extension concerns divisibility. It supplies no uniform bound on lengths of cohomology groups.

### How close can the original constant be approached?

Over any allowed field, take $B_1=C[X]$, $B_2=C[U,V]$, with $iX=U$, $jX=V$ and $\Delta X=U+V$. For $0<\lambda<1$ give $X^n$ weight
$$
 w_n=\lambda^n p^{s_p(n)/(p-1)}
$$
and $U^aV^b$ weight $w_aw_b$. Use the maximum of weighted coefficient norms. Carries only lower the digit sum, so these functions are submultiplicative. Separated products have exactly the product norm. The factorial identity gives
$$
 \left|\binom{n}{a}\right|w_a w_{n-a}=w_n.
$$
Distinct total degrees cannot cancel, so $\Delta$ is isometric. For $y=X$ the defect vanishes and $w_n$ is bounded since digit sums grow at most logarithmically. As $\lambda$ increases to one, each fixed power approaches its bound. Thus a smaller universal constant fails already for zero defect. This example concerns the general norm lemma. The polynomial algebra need not be the finite Cartier dual used later.

## A finite torsion test at 1032539

The [CM argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/GroundTheory/GlobalFields/ComplexMultiplication/MainTheorem.lean#L64-L118) chooses uniformizations at factorial levels. The level witnesses differ from a fixed one by units. An infinite fiber gives a single map valid at every level by divisibility. [The consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GlobalProofs/EllipticMainTheoremCM.lean#L19-L48) retains the existence and torsion relation while discarding uniqueness.

Two Mathlib applications in the same August revision illuminate different pieces. [Peter Nelson's file](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/Order/KonigLemma.lean#L1-L5) uses [an infinite fiber over a finite zeroth level](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/Order/KonigLemma.lean#L139-L153) to start an infinite chain of compatible choices. [Andrew Yang's file](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/Invariant/Profinite.lean#L1-L5) proves [transitivity on primes in a profinite action](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/Invariant/Profinite.lean#L60-L100) by assembling a section of nonempty finite transporter sets and checking each element at a finite level. Neither argument provides elliptic uniformization or the Artin identifications. Both are constituent applications with shared infrastructure. The headers give attribution and the pinned date gives version evidence. Neither establishes independent derivation.

**Alternative deduction.** The original totally complex quadratic field and invertible fractional ideal imply that agreement at level three already fixes the unit. Indeed for $N\ge3$ two solutions to the same level condition agree on the entire target $N$-torsion, since the idèle quotient map is an additive equivalence. Writing the target ideal as $J$ and the two maps as a fixed map precomposed by units $u,v$, this means $(u-v)J/N\subset J$. Cancel $J$ to get $u-v\in N\mathcal O_K$. A nonzero difference has absolute norm at least $N^2$, whereas the complex absolute values of the two units are one, giving norm at most four. Thus $u=v$. At level two the two signs agree on torsion and this test fails. All factorial witnesses from $3!$ onward therefore coincide. Arbitrarily large levels are still needed to test arbitrary torsion, but only one of the maps ever needs to be retained.

[Exact finite checks](powers38.py) compare the binomial weights 104,328 times, test 17,426 weighted powers and 21,590 sequences with a strict excess, and check 1,342 residue comparisons on the square and hexagonal unit lattices. There are ten ordered level-two collisions across three presentations. These are checks on the proofs above, which are audit deductions carrying no historical credit.
