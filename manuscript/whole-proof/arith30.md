# G13 · Choosing the split primes before seeing the points

**Result under the Case I inputs.** For fixed $K,N,\ell$ one finite list of split primes detects the exact depth of trace agreement of every two-sided point with its target **and between any two points for one character and weight**. The list works simultaneously for all eligible weights. Its construction uses two successive elementary abelian extensions. [Review 25](depth-twenty-five.md) obtained stabilization by choosing primes after the systems and their minima were known. Here no depth, system, deformation mark or coefficient field enters the choice.

This is a new mathematical deduction in the reconstruction. It carries no historical credit. The source is the 20 November 2026 mirror at `40e56bab026552e089d7afcfeff08d2defb9c005`. The comparison enters [the assignment of points to representations and the use of isomorphism](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FOneCharU.lean#L48-L74), within [the Case I proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49-L54) consumed by [the window argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/WindowBoundOfLiteratureLevel.lean#L25-L29).

## Which primes to take

Retain [the hypotheses and notation of Review 22](arithmetic-twenty-two.md). Thus $K$ is imaginary quadratic of absolute discriminant $D$, $\ell\ge5$ is unramified in $K$, $\ell-1\nmid2e$, and $\Psi=\kappa^e\psi$ on $G_K$ with $\kappa$ cyclotomic. The $\ell$-component of the level $N$ character $\psi$ has square one. Put
$$
 m=\operatorname{lcm}(ND,\ell),\qquad F_0=K(\mu_m).
$$
For $j=0,1$, let $F_{j+1}$ be the maximal elementary abelian $\ell$-extension of $F_j$ unramified away from $\ell$. Each is finite. By Kummer theory the classes defining this extension in $F_j^\times/F_j^{\times\ell}$ are precisely those with valuations divisible by $\ell$ away from $\ell$, since $\mu_\ell\subset F_j$. Dividing their divisors outside $\ell$ by $\ell$ gives a surjection to $\mathrm{Cl}(\mathcal O_{F_j}[1/\ell])[\ell]$ with kernel the units of that ring modulo $\ell$th powers. In particular
$$
 r=\dim_{\mathbb F_\ell}\operatorname{Gal}(F_1/F_0)
 =[F_0:\mathbb Q]/2+\#\{w\mid\ell\text{ in }F_0\}
 +\dim_{\mathbb F_\ell}\mathrm{Cl}(\mathcal O_{F_0}[1/\ell])[\ell].
$$
This uses the unit theorem including the root-of-unity contribution. Both extensions are Galois over $K$ by their definitions.

In $G=\operatorname{Gal}(F_2/K)$ lift a basis of $\operatorname{Gal}(F_1/F_0)$ to $u_1,\ldots,u_r$ fixing $F_0$. Choose representatives $a$ for $\operatorname{Gal}(F_0/K)$. Take one degree-one place of $K$ above a rational prime $b\ge7$, $b\nmid ND\ell$, with inverse Frobenius conjugate in $G$ to each
$$
 u_{i_1}\cdots u_{i_j}a,\qquad 0\le j\le3.
$$
[Degree-one Chebotarev](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ChebotarevDegreeOne.lean#L17-L64) supplies such split primes, with finite exclusions. This requires at most $[F_0:K]\,(1+r+r^2+r^3)$ places. For $D=3,N=14,\ell=11$ in [the earlier example](arithmetic-twenty-two.md), the cyclotomic degree over $\mathbb Q$ is 120, with two primes above 11. Even putting the class contribution equal to zero for illustration gives a bound of 14,534,100. This is a finiteness argument. It gives no small bound on the norms of the places.

## Why the release hypotheses suffice

Fix one weight and character. Compare the representations $R,R'$ on $G_K$ of two points, or a point and $\Delta=\operatorname{diag}(\Psi,1,\Psi^{-1})$.

* They are continuous and [reduce to the diagonal data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/IsPtOf.lean#L124-L145). Over $F_0$ the residual characters are trivial.
* At every prime away from $\ell$, [the level condition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L87-L92) makes inertia [diagonal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L33-L35) with characters [trivial on elements fixing the required roots of unity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L66-L67). The levels are [$N$ in type I](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AfStmt.lean#L29-L32) and [$ND$ for the rational two-dimensional representation in type II](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/AutomorphyDescent/AutNewformW.lean#L14-L21), where one then restricts to $K$ and adds the trivial line. Thus even inertia at primes dividing $ND$ away from $\ell$ acts trivially after passing to $F_0$. The same follows for $\Delta$ from its definition.
* Take $t$ in inertia above $\ell$ with $\kappa(t)$ primitive modulo $\ell$, possible since $K$ is unramified there. Then $\bar\Psi(t)^2\ne1$ by the local square condition and $\ell-1\nmid2e$. By [the point inertia theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/PtIneL.lean#L80-L86) both characteristic polynomials at $t$ agree exactly with that of $\Delta(t)$. In particular there are three common eigenvalues with pairwise unit differences. This $t$ need not be the deformation mark.

## Why words of length three suffice

Write $f=\mathrm{tr}\,R-\mathrm{tr}\,R'$. If $f$ is nonzero, compactness gives $d=\min_g v_\ell(f(g))>0$, possibly fractional. Divide by a value attaining the minimum and reduce to get a continuous nonzero class function $L$ with values in $\overline{\mathbb F}_\ell$. We show that its values at the specified words determine it.

First diagonalize $R(t),R'(t)$ separately with the eigenvalues in the same order. Each coordinate projector is given on both sides by the same integral Lagrange polynomial in $t$ of degree two. Consider a closed walk of indices $i_1,\ldots,i_k,i_1$. The product
$$
 R(g_1)_{i_1i_2}\cdots R(g_k)_{i_ki_1}
$$
is the trace with the corresponding projectors inserted before each factor. Hence the two such products differ by valuation at least $d$, by expanding the projectors. Each product is integral by the same expansion. For a walk with an off-diagonal edge each product has positive valuation, by comparing separately to $\Delta$ modulo the maximal ideal. These statements extend by multilinearity to factors $R(h)-1$ in place of $R(g)$. For $h$ fixing $F_0$, a diagonal loop consisting of this factor also has positive valuation.

Now take four such factors followed by $R(g)$ for arbitrary $g$. Every term of the trace is a closed walk with five edges on three vertices. Split it into simple cycles by cutting at repeated vertices. Each cycle has at most three edges, so at least two cycles contain one of the four distinguished factors. Their individual products have positive valuation on both sides. Taking the difference of products cycle by cycle therefore improves the bound to **strictly greater than $d$**. This proves, extending $L$ linearly,
$$
 L((h_1-1)(h_2-1)(h_3-1)(h_4-1)g)=0
 \qquad(h_i\text{ fixing }F_0).
$$

Work over $K$ inside the maximal extension of $F_0$ unramified away from $\ell$, which is Galois over $K$ by invariance. Let $H$ denote its group over $F_0$ and $I$ the ideal generated by $h-1$ for $h\in H$ in the group algebra over $\mathbb F_\ell$ of the group over $K$. Normality lets us move any intervening group elements to the right. The formula gives $L(I^4)=0$. One may work in a finite quotient through which the locally constant $L$ factors. This avoids any completion issue.

For a group $B$ write $\Phi(B)=\overline{B^\ell[B,B]}$. For elements of $\Phi(H)$ the difference from 1 is in $I^2$ in every finite quotient, by the power and commutator identities. Applying the same identities again gives $I^4$ for $\Phi(\Phi(H))$. Its fixed field is $F_2$, so $L$ factors through $G$. In $\mathbb F_\ell[G]$ use the image ideal, still denoted $I$. Each $h-1$ modulo $I^2$ is a linear combination of $u_i-1$, since this map is additive on $H$ and kills $\Phi(H)$. Substituting successively in degrees one through three shows that the listed words span the group algebra modulo $I^4$. Consequently at least one listed inverse Frobenius has trace difference of valuation exactly $d$. The argument also proves that equality at every listed place implies equality on $G_K$.

**A smaller test in type II.** For two type II points or one such point against the target, cancel the common trivial line. At $t$ the two remaining eigenvalues are the nontrivial ones. The same projector argument applies because the residual trace after subtracting 1 is the trace of the two outer characters. A simple cycle now has at most two edges, so three distinguished factors suffice. Use $I^3$ and words of length at most two. The same two fields $F_1,F_2$ work since $I^4\subset I^3$. Keep the cubic test for mixed comparisons.

## Using the finite test at the original hosts

Keep the two small auxiliary primes of [Review 22](arithmetic-twenty-two.md) whenever different from $\ell$. For the primes $\ell$ dividing its integer $P$ add the list above, independently of the points. Require common system labels on this finite set only. For $\ell\nmid P$ the small probes already exclude every point by positive residual depth and the original product bound. The lists for $\ell\mid P$ can all be fixed before varying the requested set of coefficient primes. A list for fixed $K,N,\ell$ also serves every eligible $e<t$ at that host.

Within one character, equal labels imply equal traces on $G_K$ by the test, hence isomorphism by characteristic-zero semisimplicity and Brauer–Nesbitt. Here we retain type I irreducibility and the irreducible restriction plus trivial line in [Review 22](arithmetic-twenty-two.md). [The point comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FOneCharU.lean#L58-L65) now identifies the representatives. Across characters the empty words run over every coset of $F_0/K$, so equal data imply equal residual target traces everywhere. The characters coincide or are inverse after the residual cyclotomic twist, since two proper subgroups cannot cover a group. The distinct inverse requires $\ell\mid N$ and $\ell\equiv1\pmod4$, impossible [on the Case I hosts](depth-twenty-five.md). Thus injectivity requires no isomorphism criterion for all the counted systems.

Keep the finite, coefficient-conjugation-stable label set and the small-prime integrality and size bounds from Review 22. For a label $s$ and candidate character $\chi\in H'_\ell$ of Review 25, compute
$$
 D_{s\chi}=\min_{w\mid b\ \mathrm{listed}}
 v_\ell\big(t_{ws}-1-b^e\chi(b)-(b^e\chi(b))^{-1}\big)
$$
including the available small primes. The trace convention and separation estimate of [Review 25](depth-twenty-five.md) make every listed difference nonzero. Keep only positive candidates. Divide the differences by a minimizing entry and reduce. Require these values to extend, on the corresponding inverse Frobenius classes in $G$, to a linear functional on
$$
 \mathbb F_\ell[G]\big/\big(I^4+\operatorname{span}\{xy-yx:x,y\in G\}
 +\operatorname{span}\{g:g\text{ in inertia above }\ell\}\big)
$$
with values in $\overline{\mathbb F}_\ell$. This is a vector space quotient. Every actual assignment passes, since $L$ is a class function and the point and target agree on inertia. This tests more than positive depth. For example, if any sampled place whose inverse Frobenius in $G$ lies in inertia above $\ell$ attains the minimum, its nonzero normalized value excludes this candidate. This remains true even when every difference is divisible by a high power of $\ell$.

Set $v_\ell(P_{\rm test})=\sum_s\max_{\chi\ \mathrm{passing}}D_{s\chi}$ with empty maximum zero, omitting ineligible primes as above. This gives an integer dividing $P$. Indeed, on an inertia orbit of labels of size $a$, the values for each label lie in a local field of ramification index dividing $a$, since the inertia stabilizer fixes the data and prime-to-$\ell$ roots. The linear test is invariant under simultaneous coefficient conjugation and change of minimizing entry. Thus the common maximum contributes an integer over the orbit. The two small primes bound it above as in Review 25. There is no claimed ordering with the all-place integer of that review for labels lacking a representation.

At a selected point the minimum is exact. [The common linear combination in the model](depth-twenty-five.md) therefore gives
$$
 \sum_{\psi\in h.X}\left\lceil Vn_\ell(e,\psi)/2\right\rceil
 \le v_\ell(P_{\rm test})\le v_\ell(P).
$$
The original logarithmic bound uses just the small primes, regardless of the sizes of the extra probes. This reduces the matching required in this conditional proof of [CountI](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L58). It retains the marked model, rigidity, mixed-weight length estimate and finite label counts. The derivation uses data preceding the two projected statements. Its additional number-theoretic inputs are Kummer theory, the unit theorem, finite class groups and degree-one Chebotarev. No Lean verification of the variant is asserted.

**Joint use.** [The four-count implication](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/HVCore.lean#L18-L22) still needs the other cases and signed estimates. The auxiliary fields here vary with the coefficient prime and are used inside Case I only. They do not replace the field in [the common host conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13-L29). The [last arithmetic specialization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L125-L135) still uses the very field whose characters enter the analytic bound. This leaves the G08, G14 and G17 reconstruction requirements and the overlapping checks in force.

## Why the first layer alone can miss the depth

Here is an algebraic countertest for the comparison argument. Take $U=1+E_{12}$, $V=1+E_{23}$, $W=1+\ell^d E_{31}$ with $d\ge1$ integral. Let $H$ be the closed group they generate and adjoin $T=\operatorname{diag}(z,1,z^{-1})$ with $z$ a primitive Teichmüller unit. This normalizes $H$. Compare the given representation with the diagonal representation killing $H$ and retaining $T$. Conjugation by $\operatorname{diag}(\pi^2,\pi,1)$ with $\pi^3=\ell$ makes the three generators identity modulo the maximal ideal. The full representation is irreducible by the distinct eigenvalues of $T$ and the cycle of three transvections.

On $H$, the coordinates $h_{12},h_{23},h_{31}/\ell^d$ reduced modulo $\ell$ are additive, since all lower entries are divisible by $\ell^d$ and the diagonal is 1 modulo $\ell^d$. They give a basis of coordinates on $H/\Phi(H)$ by the three generators. Every first-layer class has a representative $U^aW^cV^bT^j$ with **exactly the target trace**. But $UVWT^j$ differs from the target by $\ell^d z^j$. No word of length at most two in the three letters followed by $T^j$ detects a difference. Reduction modulo $\ell^d$ gives upper triangular matrices with the target diagonal, so the depth is exactly $d$. In the two-dimensional version take $U=1+E_{12}$ and $V=1+\ell^d E_{21}$ with the outer torus entries. The word $UV$ gives depth $d$ while each single letter is invisible. This tests the algebraic inference only and makes no assertion that such a group occurs at a host.

[Reproducible checks](arith30.py) at 5, 7 and 11 cover 15 cases, including pairs of points closer to one another than to the diagonal. They verify 4,000 short traces, 79,340 first-layer representatives counting torus powers, 77,760 fourth differences and 10,935 length-six reconstructions from short words. They also verify the two-dimensional threshold in 60 comparisons. They do not construct the number fields or verify an automorphic assignment.
