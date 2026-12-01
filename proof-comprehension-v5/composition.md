# 6. Composition of the proof

We return to the question that opened the manuscript. How can auxiliary fields whose discriminants, characters and local data vary exclude a zero of one fixed function? The two halves of the argument eliminate their auxiliary choices in opposite orders. Arithmetic eliminates the host before passing its conclusion to analysis. Analysis makes the isolated-pole estimate valid for every sufficiently large derivative order before it selects the order supplied by a window. This final chapter writes out the composition and tests the two sign-sensitive operations on finite examples.

## 6.1 Two projections that keep different information

**Lemma 6.1 (averaging over a subgroup).** Let $A$ be a finite abelian group and $H\subseteq A$ a subgroup. For a complex function on $A$, put
\[
(P_H f)(a)=|H|^{-1}\sum_{h\in H}f(a+h).
\]
Then $P_H$ is a projection onto the functions constant on cosets of $H$. On any character $\eta$, its eigenvalue is one if $\eta|_H=1$, and zero otherwise.

**Proof.** Translation by an element of $H$ permutes the summands, so $P_Hf$ is constant on each coset. For a coset-constant function the average reproduces its value, giving $P_H^2=P_H$. For a character factor out $\eta(a)$. If its restriction is trivial, every remaining term equals one. Otherwise some $h_0\in H$ has $\eta(h_0)\ne1$. Translation by $h_0$ multiplies the sum by $\eta(h_0)$ while preserving the sum, which must therefore vanish. $\square$

In $A=\mathbb Z/8\mathbb Z$, take $H=\{0,4\}$ and $\eta_j(a)=\exp(2\pi ija/8)$. The multiplier is $(1+(-1)^j)/2$. A target sum supported at $j=0,4$ is preserved. So are the unwanted characters at $j=2,6$. The main geometric comparison must add an independent bound for exactly this kind of remainder. No improvement in the orthogonality identity would eliminate a character already trivial on $H$.

{{figure:fourier-survivors.svg}}

**Lemma 6.2 (a one-sided estimate for a signed moment).** Let $\mu$ be a positive measure, let $g$ be integrable and real-valued, and let $v$ be a measurable complex function with $|v|=1$ almost everywhere. Then
\[
\left|\int vg\,d\mu\right|+\int g\,d\mu
\le 2\int \max(g,0)\,d\mu .
\]

**Proof.** The integral triangle inequality bounds the first term by $\int|g|\,d\mu$. Pointwise $|g|+g=2\max(g,0)$. Integrating proves the assertion even when the signed term on the left is negative. $\square$

For equality take the two-point space $\{0,1\}$ with counting measure, $g(0)=1$, $g(1)=-M$, $M\ge0$, and $v(j)=(-1)^j$. The twisted integral is $1+M$ while the untwisted one is $1-M$. Their combination is exactly two. Either an absolute bound on both integrals or an upper bound on the twisted magnitude alone would lose the feature that makes arbitrarily negative excursions harmless. The actual moment measure in Chapter 4 has density proportional to $u^k e^{-\sigma u}$. The same inequality applies once the required integrability has been proved.

{{figure:signed-two-atom.svg}}

## 6.2 The end-to-end deduction

**Theorem 6.3 (classical RH and the three Dirichlet assertions).** For every positive modulus $N$, $L(s,\chi)$ has no zero in $\Re s>1/2$ for every pair satisfying $\chi\ne\chi_0$ or $s\ne1$. Every zero in $0<\Re s<1$ of a primitive or imprimitive Dirichlet $L$-function lies on the critical line. Every zero of $\zeta$ away from the pole and the negative even integers lies on that line.

**Proof.** Start with a primitive $\psi$ and a proposed zero $\rho$ in the open strip on the right. Fix its cyclic level, set $\beta=\Re\rho$, and choose $\theta,\varepsilon$ as in Lemma 1.3 with the ceiling for that level. The arithmetic construction in Chapter 2 supplies the admissible data over common late scale intervals. Matching periods, passing to the same grid and host, bounding the denominator and balancing the length of the lift chain in Chapter 3 give the one-sided inequality for that host. Subgroup averaging and the estimate for extra surviving characters return it to $G_\Lambda$. Enlarging the starting threshold pays for the fixed constants. The exponent $1/2+9\varepsilon$ is below $\theta$, giving (1.3).

The retained family contains $\psi$, and its positive coefficient preserves a nonzero pole contribution. The signed-moment estimate of Chapter 4 bounds the contribution on the chosen window, with the tails controlled outside. The separated-pole expansion gives a lower estimate at every sufficiently large order for the same signed comparison. In particular it applies to the window-selected orders. Appendix E derives the incompatible rates. This excludes the alleged primitive zero. The boundary argument gives right-side nonvanishing at and beyond real part one with the stated exception.

For a general character, pass to its primitive conductor. Each extra Euler factor is nonzero in positive real part. This gives (1.1). If a zero in the open strip lies left of the critical line, passage to the conductor preserves it, and the functional equation sends it to $1-s$ for the inverse primitive character. That point lies strictly to the right in the strip, contradicting (1.1). Zeros exactly on the critical line satisfy the asserted equality.

Finally specialize (1.1) to modulus one. The value $\zeta(0)=-1/2$ disposes of zero as an argument. For an alleged nontrivial zero $s$ on the left, apply the functional equation at $t=1-s$. Its zeta factor is nonzero by (1.1), and its gamma and exponential factors are nonzero there. A vanishing cosine forces $t$ to be an odd integer and $s$ an even integer. The range $\Re s<1/2$, the value at zero and the exclusions of the negative even integers eliminate all such cases. Chapter 5 verifies the factors and the pole exception. $\square$

The theorem is one mathematical deduction with five public statements in the formal release. The half-plane statement is exported once, the strip result twice with different domains, and the zeta result twice in equivalent formulations. The following is a concordance with the actual names in the release.

| Public declaration | Mathematical statement obtained |
| --- | --- |
| LFunction_ne_zero_of_half_lt_re | Right-half-plane nonvanishing for every positive modulus with the joint exception. |
| LFunction_eq_zero_re_of_isPrimitive | Critical-line assertion in the open strip for primitive characters. |
| LFunction_eq_zero_re | Critical-line assertion in the open strip for all characters. |
| riemannHypothesis | Mathlib's Riemann Hypothesis. |
| riemannZeta_eq_zero_re | Explicit location of the nontrivial zeta zeros. |

The arithmetic theorems used in this deduction have additional hypotheses in their own settings. Appendix B states seven particularly consequential instances. Appendix D proves the geometric and arithmetic implications at the precision needed here, and Appendix E derives the analytic contradiction and endpoint formulas. The electronic appendix includes the formal sources in which the remaining imported results are developed. The distinction matters when checking a proof by hand: proving a comparison from a specialist theorem and proving the specialist theorem itself are separate tasks. [Definitions of the public statements](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean#L3) · [Public proof terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4)
