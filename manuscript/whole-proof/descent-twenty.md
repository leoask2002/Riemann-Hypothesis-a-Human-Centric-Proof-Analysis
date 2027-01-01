# G08 and G14 · One finite field for all the weights at an odd prime

**Result under the original field hypotheses.** Fix the field $E$, an odd prime $p$ and a positive integer $r$. All strict groups killed by $p^r$ in the weight test can be computed from a single ordinary ideal class group, with classes of primes over $p$ removed. Its field is independent of the number and divisibilities of the positive weights. The project’s plus test can use just the maximal real subfield. This changes what has to be estimated. It does not bound those class groups uniformly.

## The field and the module

Use the CM [host of level $N$](g14-signed.md#actual-inputs-and-choices) inside $\mathbb Q(\mu_N)$. The [source](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L50-L78) takes exactly the places above $p$, imposes the strict local condition and uses the negative power of the cyclotomic character. Write
$$
 A=(\mathbb Q_p/\mathbb Z_p)(-h),\quad B_s=A[p^s],\quad
 H=\ker(H^1(G_S(E),A)\to\textstyle\prod_{v\mid p}H^1(E_v,A)).
$$
Here $h\ge1$. Let $H_s$ be the analogous group for $B_s$. The quotient [kills inertia outside $S$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/ReciprocityTheory/GaloisValuations/Global.lean#L128-L145), in agreement with [the absolute description](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/GaloisCohomologyLength/ShaLenEqShaInv.lean#L22-L35). Put
$$
 j=\max(1,v_p(N)),\quad m=r+j,\quad F=E(\mu_{p^m}),\quad
 D=\operatorname{Gal}(F/E),\quad C_F=\operatorname{Cl}(F)/\langle [w]:w\mid p\rangle.
$$
Use the action on ideals and the character $\chi$ of $D$ on $p^m$-th roots. With the obvious reduction to $p^r$, restriction and reciprocity give
$$
 \boxed{H[p^r]\ \simeq\ \operatorname{Hom}_D(C_F,\mathbb Z/p^r(-h)).} \tag{1}
$$
All class groups below are finite. No finiteness of $H$ is assumed in (1).

### 1. Lifting the local primitives

Let $b=v_p(h)$ and $s=m+b$. For every $v\mid p$ the local cyclotomic image contains $1+p^j\mathbb Z_p$. Indeed $E_v$ is inside the compositum of the level $p^{v_p(N)}$ cyclotomic extension of $\mathbb Q_p$ and an unramified extension. The $p$-power tower is totally ramified. Hence by lifting the exponent, $p^{j+b}$ kills $A^{G_{E_v}}$.

The natural map $H_s\to H$ is injective. If a class becomes $da$ globally, its local primitive in $B_s$ differs from $a$ by a local invariant, so $a\in B_s$. Conversely a class of $H[p^r]$ admits a $B_r$-valued representative by divisibility of $A$. At each place its local primitive $a_v$ satisfies $p^ra_v\in A^{G_{E_v}}$, so $a_v\in B_s$. This proves $H_s[p^r]\simeq H[p^r]$. Using $H_r$ in place of $H_s$ without checking local invariants would repeat the [low-level error](kummer-nineteen.md#exactly-when-the-map-loses-information).

### 2. Descent even when the extension degree is divisible by p

The group over $F$ acts trivially on $B_s$, since raising a unit congruent to 1 modulo $p^m$ to the power $-h$ gives 1 modulo $p^s$. For any subgroup $D_0$ of $D$,
$$
 H^1(D_0,B_s)=H^2(D_0,B_s)=0.
$$
For the trivial subgroup this is immediate. Otherwise the subgroup is cyclic. Choose a generator and a unit lift $z$ acting as $a=z^{-h}$. If $a-1$ is a unit, invariants and the quotient by $a-1$ are zero. If $a\equiv1\bmod p$, separate the subgroup of order prime to $p$. It acts trivially, and its positive cohomology vanishes by averaging. It remains to check the cyclic $p$-part. If nontrivial, its generator lifts to a unit $u$ with $d=v_p(u-1)<m$. Its order modulo $p^m$ is $n=p^{m-d}$. With $a'=u^{-h}$,
$$
 v_p(a'-1)=d+b,\qquad v_p(1+a'+\cdots+(a')^{n-1})=m-d.
$$
The sum of these valuations is $s$. On a cyclic module of order $p^s$ the image of either operator therefore equals the kernel of the other. These are exactly the two cyclic cohomology tests. This proof uses the actual character action. Dividing by $|D|$ would generally be invalid.

Since $F/E$ is unramified off $p$, the kernel of $G_S(E)\to D$ is $G_{S_F}(F)$ with $S_F$ the places over $p$. Indeed the same absolute inertia subgroups outside $p$ generate the closed normal subgroup for both fields, taking all extensions of each place. Inflation–restriction gives a global isomorphism on degree one and local injections by the same calculation for decomposition subgroups. Restricting a global class is therefore a strict test in both directions. Equivariance transports splitting at a chosen place to all its conjugates.

### 3. Reading the class group

Over $F$ the class is now a homomorphism. It is unramified away from $p$ and zero on the decomposition groups at $p$. By global class field theory this is precisely a homomorphism out of $C_F$. The CM fields have no real place to add. Take $D$-invariants and then $p^r$-torsion. The latter just restricts the image to $B_r$, proving (1). The argument uses the usual existence and reciprocity theorem for the Hilbert class field and the cyclic cohomology formulas. It is a mathematical deduction, without a new Lean build.

## How to test a sign and sum the weights

Write $J$ for genuine complex conjugation. It commutes with $D$. On the right of (1) the twisted action is precomposition by $J$ times $(-1)^h$. Thus the [project’s signs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PartsSign.lean#L74-L90) select the **untwisted** plus and minus parts of $C_F/p^r$. The plus part identifies with $C_{F^+}/p^r$ by extending ideals and taking norms. These maps preserve the subgroups generated by primes above $p$. Their composites are multiplication by 2 and $1+J$, respectively. Since $p$ is odd this gives the claimed isomorphism and $D$ acts through restriction on $F^+$. Here $F^+$ denotes the fixed field of $J$. Since $E$ is CM, $J\notin D$ and $D\simeq\operatorname{Gal}(F^+/E^+)$.

Write $D=\Delta\times P$ with $|\Delta|=e$ prime to $p$, and $\gamma$ a generator of the cyclic $p$-group $P$, allowing $\gamma=1$. Write $M=C_F/p^r$, or use either sign throughout. Let $M_a$ be the summand for $\chi^a|_\Delta$ with indices modulo $e$. These $e$ distinct characters split over $\mathbb Z/p^r$ since $e\mid p-1$. The idempotents divide only by $e$. Then
$$
 \ell H[p^r]=\ell\left(M_{-h}/(\gamma-\chi(\gamma)^{-h})M_{-h}\right) \tag{2}
$$
with the corresponding sign on the left when selected. Equivariance first selects the tame summand and then imposes the single displayed relation. Taking the dual into $\mathbb Z/p^r$ preserves length on finite modules, by cyclic decomposition.

For $t-1=qe+d$, $0\le d<e$, use the same field for every $1\le h<t$. Writing $H_h$ for the group at weight $h$ gives
$$
 \sum_{h=1}^{t-1}\ell H_h[p^r]\le q\ell M+\sum_{i=1}^{d}\ell M_{-i}
 \le\left\lceil(t-1)/e\right\rceil\ell M. \tag{3}
$$
If the smaller field at $r=1$ is preferable, multiplication by $p^{i-1}$ embeds $H_h[p^i]/H_h[p^{i-1}]$ in $H_h[p]$. Thus $r$ times the exact level-one sum is another upper bound.

**Vanishing.** The endomorphism in (2) is nilpotent modulo $p$, since its reduction is $\gamma-1$ and $P$ is a $p$-group. A power sends $M$ into $pM$, hence a further power is zero. Its cokernel vanishes exactly when $M_{-h}=0$. A nonzero $p$-primary torsion group has nonzero $p$-torsion. The groups here are torsion since continuous cocycles from compact groups into discrete modules have finite image. Consequently it suffices to test $r=1$ for vanishing, even before proving finiteness. If $t-1\ge e$, all residues occur. All the plus groups vanish exactly when $p$ does not divide $|C_{(E(\mu_{p^{j+1}}))^+}|$.

**An even smaller field in the tail.** Suppose every local tame image has order not dividing $h$. Then all local and global invariants in $A$ vanish. Thus $H_r=H[p^r]$ by the first argument. One may take $F=E(\mu_{p^r})$ directly. Its tame subgroup, globally and locally, has zero invariants on $B_r$ and order prime to $p$, so all its cohomology vanishes, including degree zero. Inflation–restriction for this normal subgroup gives the required vanishings for the whole quotient. This applies simultaneously if $p\nmid N$ and $p\ge t+1$, since $1\le h\le t-1<p-1$. For vanishing in that range inspect just $E(\mu_p)$ and the specified character summands.

**Return to the original test.** For [the weighted inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/GaloisCohomologyLength/ShaLenEqShaInv.lean#L75-L84) with budget $B\ge0$, choose $r=1+\lfloor B/\log p\rfloor$ in (2) at each odd prime. Combine with the [dyadic test](kummer-nineteen.md#the-budget-and-the-sources) and retain every finite set of primes. A singleton test bounds the length at each weight by $r-1$. A full group of length at least $r$ would contain a finite subgroup of length $r$, necessarily killed by $p^r$. This follows by taking a composition series in a sufficiently large finitely generated subgroup, which is finite. If their lengths were bounded, one of maximum length would contain every other by taking sums. Hence the test is exact including finiteness. The primes beyond $\exp B$ require vanishing. A separate bound on class groups at finitely many primes cannot discharge that condition.

## At two

Use $j=\max(2,v_2(N))$, $m=r+j$, $s=m+v_2(h)$. The local annihilation argument still works. For **even** $h$ use the compositum $E\mathbb Q(\mu_{2^m})^+$, where the plus on the cyclotomic factor means the real subfield. The character is insensitive to sign and the quotient embeds in the cyclic principal units modulo $2^m$. The previous cyclic calculation applies with $d\ge2$. This gives (1) for even weights with the modified field. No decomposition into conjugation signs is made at two.

For **odd** $h$ the full field works if $-1$ is absent from the global dyadic cyclotomic image, for example when $i\in E$. The reduction modulo $2^m$ still excludes $-1$ because the image contains $1+2^j\mathbb Z_2$. Projection modulo sign is then injective. A nontrivial cyclic subgroup generator has lift $\pm u$ with $u\equiv1\bmod4$ and order $2^{m-d}$ modulo sign for $d=v_2(u-1)$. The order is even, so the valuation of the generator action raised to this order minus one is $s$. Thus the sum of the valuations of the two cyclic operators is again $s$.

Without that exclusion restriction can lose a genuine strict class. In [the discriminant −68 example](kummer-nineteen.md#a-failure-on-the-original-field-family) the class at odd weight takes the principal generator to $1/2$. The full level $r+j$ lies at least one layer higher than the base dyadic level, so the restriction of this cocycle there is zero. This disproves general injectivity of the proposed map at two. The abstract group orders need not have been distinguished.

[Four arithmetic examples and an infinite family](quadratic-twenty.md) · [Historical applications](sources-twenty.md) · [Finite verification](descent-twenty.py)
