# G08 · Correcting the strict kernel at the level actually tested

**Every positive level works with a correction.** The correction has a computable form in terms of local invariant groups and a restricted cup-product map. The uncorrected map can have both a kernel and a cokernel on the same original field. The [earlier test](g08-signed.md) avoids computing it by moving to a higher level. This gives a choice between two conditional tests. Neither proves the required arithmetic estimates.

## At a fixed eligible field

Retain the [original field and window](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L19-L37), all choices of local data and $1\le h<t$. Use the notation of [the finite-level comparison](g08-signed.md#the-comparison-at-a-fixed-field). Here $G=G_S$ for the places over $p$, $A=(\mathbb Q_p/\mathbb Z_p)(-h)$, $B_r=A[p^r]$, $R=\mathbb Z/p^r$ and $T_r=R(h+1)$ for $r\ge1$. Write $H,H_r$ for the strict degree-one kernels with $A,B_r$, and $K_r$ for the strict degree-two kernel with $T_r$. Write $\ell$ for length over $\mathbb Z_p$, and put
$$
 a=\ell A^G,\qquad c_v=\ell A^{D_v},\qquad d_r=\min(r,a),\qquad u_v=\min(r,c_v).
$$
All invariant groups here are finite by the open cyclotomic image and $h>0$, as in the earlier local bound. Each is the unique subgroup of its order in $A$. The CM hypothesis permits the dyadic case. Retain [finite normalized Poitou–Tate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/GaloisCohomology₂/PoitouTateNormalised.lean#L12-L29), with the actual [restriction maps and cup order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/GaloisCohomology₂/PoitouTateNineTermTransgressionZeroApply.lean#L108-L142). It supplies [exactness and both finite dualities](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/PublishedTheorems/GaloisCohomology₂/PoitouTateNineTermTransgressionZeroApply.lean#L150-L175) for **both** twists. Use the [bridge to the duality statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/PoitouTateDualityOfNormalised.lean#L223-L226) and then the [specialization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LengthEqLengthInvariantsOfTorsionLevels.lean#L517-L525) with $e=-h-1$ for $B_r$, and $e=h$ for $T_r$. The twist dual of $B_r$ is $T_r$ by evaluation on the rank-one basis. Applying exactness only at $T_r$ would put the wrong module in the middle of the next calculation.

Inside $H^1(D_v,B_r)$ let $U_v$ be the image of $A^{D_v}/p^r A^{D_v}$ under the Kummer boundary. Its length is $u_v$. With basis $1/p^r$ a generator is
$$
 g\longmapsto \frac{\chi_p(g)^{-h}-1}{p^{c_v}}\pmod {p^r}.
$$
Indeed $1/p^{r+c_v}$ lifts the invariant $1/p^{c_v}$ under multiplication by $p^r$. At $c_v=0$ the representative is a coboundary. Computing such a representative may still require the character modulo $p^{r+c_v}$.

Write $U=\bigoplus_v U_v$, $X=\operatorname{loc}_1^{-1}U$ in $H^1(G,B_r)$ and $\beta=\operatorname{tr}_1|_U$ valued in $\operatorname{Hom}_R(H^1(G,T_r),R)$. Then
$$
 0\to H_r\to X\to\ker\beta\to0,\qquad
 0\to A^G/p^r A^G\to X\to H[p^r]\to0. \tag{1}
$$
The first row is exact at the right because $\ker\beta=U\cap\operatorname{im}\operatorname{loc}_1$. For the second row use $0\to B_r\to A\xrightarrow{p^r} A\to0$ globally and locally. Every class killed by $p^r$ lifts globally. Strictness says precisely that the restrictions of a lift lie in the local boundary images. The ambiguity among lifts is the global boundary image, contained in $X$. Since $|H_r|=|K_r|$ by finite duality and $U$ is finite, both rows have finite length. Thus
$$
 \boxed{\ell H[p^r]=\ell K_r+\sum_v u_v-\ell\operatorname{im}\beta-d_r.} \tag{2}
$$
With [local finiteness and duality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LengthEqLengthInvariantsOfTorsionLevels.lean#L265-L276) one can instead use
$$
 \ell H[p^r]=\ell H^2(G,T_r)-\ell\operatorname{im}\beta. \tag{3}
$$
Indeed the local degree-two lengths sum to $\sum_v u_v$. At $T_r$ the last arrow is onto the dual of $B_r^G$, of length $d_r$, and its kernel is the image of degree-two restriction. Dual length is preserved on finite $R$-modules by decomposition into cyclic summands. This proves (3), including finiteness on the right.

**Small certificates.** Evaluating the restricted pairing on any list of classes of $H^1(G,T_r)$ gives a lower bound for $\ell\operatorname{im}\beta$ and hence an upper bound in (2). Some list of at most the number of places over $p$ gives equality. In fact the test functionals lie in $\operatorname{Hom}_R(U,R)\subset R^{\#S}$ by evaluation on the displayed generators. The entire image of the map from global test classes into this module is generated by at most $\#S$ elements. Lift its preimage to $\mathbb Z_p^{\#S}$ and use the submodule theorem over a PID. Choose preimages of generators among the global test classes. The resulting evaluation map on $U$ has exactly the kernel of $\beta$. This proves existence, with no algorithm assumed for finding the classes.

## Exactly when the map loses information

Let $c_*=\min_v c_v$ and $b_r=\max(0,a-\max(0,c_*-r))$. The length of the image of the global boundary in $U$ is $b_r$. Indeed the localization is induced by the inclusions of $A^G$ into all $A^{D_v}$ followed by quotient by $p^r A^{D_v}$. The intersection of these latter subgroups has length $\max(0,c_*-r)$. Intersect once more with $A^G$. By (1) the natural map $H_r\to H[p^r]$ therefore has
$$
 \ell\ker=d_r-b_r,\qquad \ell\operatorname{coker}=\sum_v u_v-\ell\operatorname{im}\beta-b_r.
$$
In particular matching total orders cannot establish that this map is an isomorphism. This refines the eventual injectivity used in the [torsion filtration argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LengthEqLengthInvariantsOfTorsionLevels.lean#L462-L475).

At odd $p$, split both rows of (1) by the [two projections](g08-signed.md#which-sign-remains). The kernel of $\beta$ is stable as an intersection, without any extra assertion about equivariance of the chosen invariant maps. For either sign take the lengths of $H_r$ and $\ker\beta$ in that sign and add. Subtract $d_r$ only for the project’s plus part, since on the global boundary genuine conjugation acts by $(-1)^h$. No individual sign identification with $K_r$ is used.

## Effect on G14

Assume the [exterior hypotheses](g14-signed.md#exact-exterior-reduction), including the host of conductor $N$, the fixed set $P$ and auxiliary primes $q,d>2t+1$. For odd $p\notin P$:

* If $p\mid N$, then $p=q$ or $d$. Inertia in the host has order at most two by the square condition at that prime. Local cyclotomic image modulo $p$ contains the squares. Since $0<h<(p-1)/2$, every $c_v$ is zero.
* Otherwise the completions are unramified at $p$, so the totally ramified cyclotomic tower gives full local image and hence full global image. Unless $p-1\mid h$ all $c_v=a=0$. For multiples of $p-1$, all $c_v=a=1+v_p(h)$ by lifting the exponent at $1+p$.

Thus the natural map is injective throughout this exterior. A correction can occur only on **even weights with $p-1\mid h$**, a subset of the exceptional set $p-1\mid2h$. On those weights the global boundary is diagonal. If $g$ is the number of places over $p$ and $o$ the number of their orbits under conjugation,
$$
 0\le\ell H[p^r]-\ell K_r\le(g-1)d_r,\qquad
 0\le\ell H[p^r]^+-\ell H_r^+\le(o-1)d_r.
$$
Indeed the cokernel embeds in $U$ modulo the diagonal. The invariant groups equal $A^G$ at all these places, so changing lifts by elements of $G$ does nothing to them. Conjugation acts on the local Kummer groups by permutation times $(-1)^h$. The plus part has one copy per orbit before quotient. In fact $g\ge4$ and $o\ge2$ here. The host contains the independent quadratic fields from $\sqrt2,\sqrt{-q},\sqrt{-d}$ by the real dyadic and square conditions. Thus its Galois group has an elementary abelian quotient of rank at least three. At the unramified prime the decomposition group is cyclic. Adding conjugation to it gives at most two generators, and the two indices count places and orbits respectively. The diagonal lies in $\ker\beta$. The test functionals thus descend to a free module of rank $g-1$ over $\mathbb Z/p^{d_r}$, since a diagonal vector of ones extends to a basis. The same generator argument gives at most $g-1$ tests for the total, $o-1$ on plus and $g-o$ on minus. For these last bounds restrict the functionals to the projected domains. No sign claim on the test classes is required. With $k=\lfloor(t-1)/(p-1)\rfloor$, summing the plus bound over weights costs at most
$$
 (o-1)\left(k+\sum_{j=1}^{r-1}\lfloor k/p^j\rfloor\right)
$$
in length, by counting multiples of $p^j$ in $1,\ldots,k$. Multiply by $\log p$ for the weighted bound. This controls the difference only.

## A failure on the original field family

Use the [discriminant $-68$ family](dyadic-cost.md#two-tests-with-the-prescribed-residues), with page $m-2\ge2$ and any eligible distinct $q,d$ prime to 68. Take $p=2$, $h$ odd. The field is
$$
 E=\mathbb Q(\zeta_{2^m})^+(\sqrt{-17},\sqrt{-q},\sqrt{-d}).
$$
The cyclotomic image is $\Gamma=\{\pm1\}\times P_m$, $P_m=1+2^m\mathbb Z_2$. Every nontrivial product of radicals has odd valuation at an odd prime unramified in the tower. At two, $17$ and $-d$ are squares and $-q$ generates the unramified quadratic extension. Thus the completions contain the full level $m$ field and meet the full tower precisely there. Every local image is $P_m$. Consequently $a=1$, $c_v=m$. The cyclotomic tower is allowed in $G_S$. Inflation from its image is injective on degree one since the coefficients already factor through the image, also locally.

For $1\le r<m$, $P_m$ acts trivially on $B_r$. The strict subgroup inflated from $\Gamma$ is exactly $H^1(C_2,B_r)=B_r/2B_r$, of order two, by requiring zero restriction to $P_m$. The generator is the coboundary of $1/2^{r+1}$ in $A$, so it maps to zero. In fact (1) gives kernel length one for the **entire** map.

In the other direction, normalize an $A$-valued cocycle on $\Gamma$ to be zero on $-1$, using divisibility by 2. Commuting with $-1$ forces the remaining values into $A[2]$. The remaining coboundaries preserving normalization vanish. Thus $H^1(\Gamma,A)=\operatorname{Hom}_{\rm cont}(P_m,A[2])$, of order two. Its nonzero element $z$ sends the generator $1+2^m$ to $1/2$. Locally it equals the coboundary of $1/2^{m+1}$, since $h$ is odd. It is strict.

There is **no** strict lift of $z$ in $B_r$ for $r<m$, even using the full global group. Such a representative would be $z+db$ with $2^rb\in A^G=A[2]$, so $b$ would be fixed locally. The restriction would still be nonzero, although every local $B_r$-coboundary is zero. At $r=m$ subtract the global coboundary of $1/2^{m+1}$ to get a strict $B_m$-valued lift. This gives simultaneous noninjectivity and nonsurjectivity at all lower levels. The order-two comparison concerns only the inflated subgroups. No equality of total orders or success on a real window is inferred.

## The budget and the sources

For the [original weighted test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L17) at budget $B\ge0$ use (2) at $r_p=1+\lfloor B/\log p\rfloor$, or the single common level $1+\lfloor B/\log2\rfloor$, in place of each length. This is equivalent including finiteness. Necessity follows by inclusion. Conversely the singleton bound forces each tested length below $r_p$. If the full length were at least $r_p$, there would be a finite submodule of length $r_p$, killed by $p^{r_p}$, as in [the earlier proof](g08-signed.md#the-comparison-at-a-fixed-field). Then the whole module is already seen. Keep every finite set of primes and all choices of data. The saving in level costs the additional local tests. Neither test disposes of the infinite tail.

[Three earlier applications](kummer-nineteen-uses.csv) address different parts of this argument. The dated items are the authors’ TeX at the archived versions. The [Kundu–Müller](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182340/provenance.json#L2-L22), [Burungale–Castella–Grossi–Skinner](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/151520/provenance.json#L2-L22) and [Zhang](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/169248/provenance.json#L2-L22) records give the archive dates and hashes, checked against the underlying source files. We use the source lines rather than edited problem statements. The first proof actually uses vanishing of the local boundaries. The second substitutes a dual localization cokernel into a strict order calculation. The third uses a strict dual kernel for the dimension with character $\theta$. We use it only under local nontriviality of $\theta^{-1}\omega_p$, which also kills the global invariants. Replacing $\theta$ by $\theta^{-1}$ changes the splitting character, so the same class-group field cannot simply be reused. None supplies this full bound or independent provenance. [Finite controls](kummer-nineteen.py) test the deductions separately.
