# 1. A fixed character and a uniform window

Suppose a Dirichlet $L$-function had a zero a little to the right of the critical line. How could the geometry of lattices in a sequence of auxiliary fields detect it? The zero and the lattices never appear in the same formula at the outset. There is, however, a real-valued function of one positive variable that both arguments can reach. Geometry puts a ceiling on that function over intervals. Analysis picks an order of differentiation from each interval and shows that a zero would force growth faster than the ceiling permits. The task is to keep the character, function and derivative order aligned while the auxiliary data change. [Arithmetic-to-analytic identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L41) · [Contradiction at the selected orders](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L83)

## 1.1 The statements to be explained

A Dirichlet character $\chi$ of positive modulus $N$ is a multiplicative periodic weight, extended by zero on integers sharing a prime factor with $N$. Where $\Re s>1$, its series is $L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}$. Elsewhere we use its continuation. The principal character takes the value one on the units. A primitive character has conductor equal to its modulus. We write $s=\sigma+it$ and call $\sigma=1/2$ the critical line.

**Theorem 1.1 (right-half-plane nonvanishing).** For every positive modulus and every character, the following implication holds.

\[
\Re s>\tfrac12,\qquad (\chi\ne\chi_0\ \text{or}\ s\ne1)
\quad\Longrightarrow\quad L(s,\chi)\ne0. \tag{1.1}
\]

The exception concerns one combination, the principal character at its pole. A nonprincipal character at $s=1$ is included. In the open strip $0<\Re s<1$, every zero of a primitive character has real part $1/2$, and the same holds for every Dirichlet character. These are two separately exported statements. At modulus one we recover $\zeta$. A zero of $\zeta$ away from $1$ and the negative even integers has real part $1/2$. This conclusion appears both as Mathlib's Riemann Hypothesis and as an explicit assertion about zeros. The five exports thus comprise one half-plane statement, two strip statements and two formulations for $\zeta$. [Challenge statements](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean) · [Five proof terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean)

## 1.2 Fix the quantity before varying the fields

Choose a primitive target $\psi$. Write $\Lambda$ for its cyclic level and $G_\Lambda(x)$ for the real, positively weighted combination of centered, smoothed prime-power sums attached to its retained characters. To see what is being smoothed, consider a single prime power $n$. It begins contributing when $x$ passes $n$, with multiplier $x/n-1$. Integration of this ramp gives an elementary preview of the analytic argument. When $\Re s>1$,

\[
\int_n^\infty (x/n-1)x^{-s-1}\,dx
=n^{-s}\left(\frac1{s-1}-\frac1s\right)
=\frac{n^{-s}}{s(s-1)}. \tag{1.2}
\]

Multiplication by the von Mangoldt and character weights and summation introduce the logarithmic derivative of $L$. Thus a zero can be visible through a sum that was defined on the prime side. Centering and the positive family weights matter when this observation is continued into the strip. The analytic chapter specifies their role. The arithmetic chapters have a prior obligation. Their changing fields must always bound this particular $G_\Lambda$. [Transform of the smoothed sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L116) · [Centering at modulus one](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiModOne.lean#L115)

**Interface 1.2 (the arithmetic window).** Given a putative zero with $1/2<\beta=\Re\rho<1$, choose $1/2<\theta<\beta$. Choose $\varepsilon>0$ below the construction's admissibility ceiling with $1/2+9\varepsilon\le\theta$. With these choices fixed, the common estimate needed below is

\[
\forall T\ge1\quad \exists Y\ge T\quad \forall x\in[Y,Y^{3/2}],
\qquad G_\Lambda(x)\le x^{1/2+9\varepsilon}\le x^\theta . \tag{1.3}
\]

An arithmetic host is the auxiliary field together with the data on which both estimates can be evaluated at a given scale. Its index may depend on $x$. The family of hosts is chosen after $\varepsilon$, and the analytic sum stays fixed. If the window consisted of a single good point, its complement could carry most of a moment integral. If the ceiling bounded a different character sum at each point, its integral would no longer be a derivative of the required transform. Both distinctions are used in the proof. [Choice of parameters](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L68) · [Window production](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L20)

{{figure:01-one-zero-1.svg}}

## 1.3 What each half borrows

Alpöge identifies Stepanov's use of multiplicity over function fields as an ancestor of the lift-chain construction. Over the integers the replacement must do two jobs at once. Each lift should strengthen a divisibility constraint while the size of the lattice data remains affordable. The resulting competition explains the square-root choice of chain length. The comparison with Stepanov guides the search. The divisibility and size inequalities for the chosen host give the deduction. [Alpöge, announcement, p. 1](https://alpo.ge/remark.pdf) · [Formal divisibility bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132)

On the analytic side there is a comparable distinction between an ancestor and a sufficient input. Kaczorowski and Pintz obtain signed oscillations on late power intervals under their hypotheses. Schlage-Puchta detects an excursion of large absolute size in intervals of this form from a suitable zero of $\zeta$. A large negative value is compatible with (1.3). The sign is precisely what the project's moment inequality must resolve. A third use of “window”, in pair correlation of zeros, restricts a statistic on the zero side. The variable in (1.3) is the scale of a prime sum. [Kaczorowski and Pintz, Theorem 1](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf) · [Schlage-Puchta, Theorem 3](https://arxiv.org/abs/1912.00853) · [Alpöge and Furman, pair correlation](https://arxiv.org/abs/2608.13637)

Chapters 2 and 3 first construct the left side of (1.3) and its bound. Chapters 4 and 5 apply the analytic criterion, descend to the conductor, and follow a zero through the functional equation. For background, we assume familiarity with Dirichlet series, finite characters and meromorphic functions. Each deeper theorem is introduced by the part of its conclusion used here. Appendices D and E prove the arithmetic, geometric and analytic steps that connect those results. Appendix F locates their full source proofs inside the PDF.

## 1.4 Evidence for the result

The formal reference throughout is the release at revision 40e56ba. The Lean FRO and Mathlib Initiative issued a joint assessment of classical RH on 21 November 2026. Andrew Sutherland's verification record of 24 November documents independent kernel replay and comparisons of all five exported statements with the challenge. These checks concern the formal artifact. The prose below derives the headline conclusions using stated specialist results. This edition also carries the project and library sources in an electronic appendix to the PDF. Robin Zhang's historical note and the ordinary-zeta working paper hosted by Michael Rubinstein provide complementary prose accounts. The latter explicitly imports a main arithmetic inequality, a particularly important distinction for readers following the geometric chapters. [Joint assessment](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland, verification and statement comparisons](https://math.mit.edu/~drew/grh/) · [Zhang, historical note](https://www.ihes.fr/~rzhang/files/GRH%20note.pdf) · [Ordinary-zeta working paper, version 2](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)

## 1.5 The quantifiers behind the reduction

Write $\mathcal W_\theta(G)$ when for each $T\ge1$ there is a $Y\ge T$ such that $G(x)\le x^\theta$ for all $x\in[Y,Y^{3/2}]$. This predicate has only one function argument. The arithmetic assertion permits variation in the host that proves it. The analytic assertion uses the fixed function in the predicate. Putting the two statements side by side gives the logical content of the reduction.

**Lemma 1.3 (choice of the loss).** Suppose $\beta\in(1/2,1)$ and $\varepsilon_0>0$ is a ceiling for the construction at the fixed level. There exist $\theta,\varepsilon$ for which
\[
0<\varepsilon<\varepsilon_0,\qquad
\tfrac12+9\varepsilon<\theta<\beta .
\]
**Proof.** Put $\theta=(\beta+1/2)/2$ and $\varepsilon=\min\{\varepsilon_0/2,(\theta-1/2)/18\}$. Both entries in the minimum are positive, and $9\varepsilon\le(\theta-1/2)/2<\theta-1/2$. Thus an arbitrarily small gap above the critical line still allows a positive loss. The ceiling can depend on the level. Uniformity in the level is unnecessary because the primitive character was fixed before the argument began. $\square$

**Lemma 1.4 (joining estimates).** Fix $G,\theta$ and a family of admissible hosts. Assume that for each $T$ there is a window beyond $T$, and for every $x$ on that window some host $i$ satisfies $P(x,i)$ and $Q(x,i)$. Suppose also that $P(x,i)\land Q(x,i)$ implies $G(x)\le x^\theta$. Then $\mathcal W_\theta(G)$ holds.

**Proof.** Prescribe $T$, select its window, and take any $x$ on it. Apply the implication at the common witness $i$ selected for that $x$. Its conclusion mentions neither $i$ nor any choice of a new function. Universal introduction in $x$ and then in $T$ gives the claim. For comparison, take two hosts $a,b$, let $P$ hold only at $a$ and $Q$ only at $b$. Their two separate existence assertions are then true while the joint assertion fails. Chapters 2 and 3 establish the joint hypothesis of this lemma. $\square$

**Proposition 1.5 (conditional exclusion).** Assume the arithmetic window and the one-sided analytic criterion of Chapter 4 for the retained family of every primitive character. Then no primitive $L$-function has a zero with real part strictly between $1/2$ and $1$.

**Proof.** Fix such a zero and choose the parameters of Lemma 1.3. The arithmetic estimate gives $\mathcal W_\theta(G_\Lambda)$. The analytic identification is an identity of functions on $[1,\infty)$, so the same predicate holds for the transform input $G_F$. The criterion excludes a retained zero with real part greater than $\theta$. The original character is retained and its zero has real part $\beta>\theta$, a contradiction. Chapter 5 adds the half-plane boundary, imprimitive characters and the zeta exceptions. $\square$

There are now two mathematical obligations. The first is existence of the common witness and its quantitative bound. The second is the analytic criterion for a signed sum on these intervals. The proofs of G1–G8 and of the analytic criterion discharge them in that order.
