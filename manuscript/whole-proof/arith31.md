# G08, J09, J12 and G14 · When two consecutive levels settle a strict kernel

**Result.** After an explicit local cutoff, equal strict orders at consecutive levels certify the full group. One can stop separately on either odd sign. Before that cutoff, even a long string of trivial strict groups can give the wrong answer. On the conductor 341 character of [Review 29](arithmetic29.md), we find exactly where the first nonzero level occurs and verify it a second way by finite class field theory.

These are mathematical deductions. They supply a stopping rule for the arithmetic test, with the all-prime tail still required. They add no Lean declaration or whole historical witness.

## 1. Keep the local primitives

Fix an [eligible field, window and local data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L37). Use the [same positive weights and finite duality inputs](g08-signed.md) including the CM condition at two. Write $1\le h<t$, $S=\{v\mid p\}$, $G=G_{E,S}$, $A=(\mathbb Q_p/\mathbb Z_p)(-h)$, $A_r=A[p^r]$. Let $H$ and $H_r$ be the degree-one strict kernels for $A$ and $A_r$, respectively, requiring zero restriction in cohomology at each $D_v$. Put $H_0=0$, $P_r=\operatorname{im}(H_r\to H)$. Use $\ell$ for $p$-length. At positive finite levels the [duality input](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LengthEqLengthInvariantsOfTorsionLevels.lean#L517-L525) allows the strict degree-two order for $\mathbb Z/p^r(h+1)$ in place of $|H_r|$ for total lengths.

Set $a=\ell A^G$, $c_v=\ell A^{D_v}$ and $c=\max_v c_v$. These are finite by [local annihilation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LengthEqLengthInvariantsOfTorsionLevels.lean#L399-L418) as used in [the filtration argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LengthEqLengthInvariantsOfTorsionLevels.lean#L488-L510). The [common bound](g08-signed.md) $2+\lfloor\log_2([E:\mathbb Q]\cdot(t-1))\rfloor$ suffices in place of $c$ for stopping. Retain the actual lengths for the following identity.

For either coefficient $M$, let $D(M)$ consist of continuous cocycles $z$ and elements $m_v\in M$ with $z|_{D_v}=d m_v$, modulo the pairs $(d b,(b)_v)$ for $b\in M$. Forgetting the primitives gives
$$
 0\to C(M)=\left(\bigoplus_{v\in S}M^{D_v}\right)/\operatorname{diag} M^G
 \to D(M)\to H(M)\to0.
$$
Indeed after removing a global boundary the remaining primitives are invariant. The remaining simultaneous changes are exactly by global invariants. The place set is [nonempty](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/LengthEqLengthInvariantsOfTorsionLevels.lean#L420-L434).

Write $D=D(A)$ and $C=C(A)$. Then $D(A_r)\simeq D[p^r]$. If a finite pair becomes a simultaneous boundary in $A$, any one primitive shows the witnessing $b$ belongs to $A_r$. Conversely, if $p^r(z,(m_v))=(d b,(b)_v)$, choose $b'$ with $p^r b'=b$ in $A$ and subtract $(d b',(b')_v)$. The entire remaining pair lies in $A_r$. In particular
$$
 f(r)=\ell H_r+\sum_v\min(r,c_v)-\min(r,a)=\ell D[p^r].
 \tag{1}
$$
Here $D$ is $p$-primary by compactness of the source and discreteness of $A$. Its first differences in (1) are nonnegative and nonincreasing, since multiplication by $p$ embeds $D[p^{r+1}]/D[p^r]$ into $D[p^r]/D[p^{r-1}]$ for $r\ge1$. Thus even before the cutoff, equality $f(r+1)=f(r)$ certifies $D=D[p^r]$ and $\ell H=f(r)-\ell C$.

The [cup-product correction](kummer-nineteen.md) answers a different question, the length of $H[p^r]$. Here the finite image satisfies $\ell P_r=f(r)-\ell C[p^r]$. The embedded group $C(A_r)$ can be smaller than $C[p^r]$, accounting for a kernel of $H_r\to H$.

## 2. A stopping test for each component

For $r\ge c$, $C(A_r)=C=C[p^r]$, so $H_r\simeq P_r$. For every $j\ge0$,
$$
 P_{r+j}=\{x\in H:p^j x\in P_r\},\qquad
 P_{r+j}/P_r=(H/P_r)[p^j]. \tag{2}
$$
One inclusion follows by multiplying a lift in $D[p^{r+j}]$. For the converse choose any lift of $x$ in $D$. Its $p^j$ multiple differs from a lift in $D[p^r]$ by an element of $C$, killed by $p^r$. Thus the original lift is killed by $p^{r+j}$.

Consequently **$|H_{r+1}|=|H_r|$ iff $P_r=H$**. Every nonzero $p$-primary quotient contains an element of order $p$. The first differences from $r$ onwards recover the successive torsion layers of $H/P_r$. This sharpens the two inclusions of the [one-level test](g08-signed.md). The images are stable under field symmetries, since conjugation permutes the places and preserves boundary conditions. Thus (2) holds after every integral idempotent acting on these groups. In particular use the [two twisted signs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L107-L189) at odd $p$ directly on degree one. We need no sign identification from equality of total orders and take no half-projector at two.

**Reuse across weights.** Hold $E,p$ fixed. If $h'$ agrees with $h$ modulo the exponent of $(\mathbb Z/p^{r+1})^\times$, the twisted coefficients and local tests through $r+1$ agree. Thus a stop transfers whenever $r$ bounds the two local cutoffs. In fact if $c(h)\le r$, the absence of any local invariant of order $p^{r+1}$ gives the same bound for $h'$. Under the common identification the two full groups are then both isomorphic to the level-$r$ group. This also respects odd signs.

**Work for a finite budget.** Fix any finite list of prime and weight pairs in the weighted inequality, with budget $B\ge0$. Start at each cutoff and let $L$ be the weighted sum of those initial lengths. Reject if $L>B$. Otherwise move one active pair at a time by one level. Retire it on equality. Each increase spends at least $\log p$ of the remaining budget. Stop on the first overspend or when all retire. For $m$ initial pairs this needs at most
$$
 m+\left\lfloor(B-L)/\log 2\right\rfloor
$$
additional level evaluations. A final overspend uses one evaluation but leaves at least one pair unretired. Termination includes infinite groups and requires no prior finiteness assertion.

For the full quantifier take the finite primes $p\le\max(e^B,1+[E:\mathbb Q]\cdot(t-1))$ and separately require $H_1=0$ at every remaining prime and weight. Indeed the local cyclotomic image modulo $p$ has index at most $[E:\mathbb Q]$, so its order exceeds $h$ in that tail and $c=0$. By (2) vanishing there is equivalent to the zero contribution required by $\log p>B$. This equivalence supplies no uniform vanishing theorem. The support and arithmetic estimates in the original proof remain essential.

## 3. A delayed first contribution on the original family

Choose $\chi$ quadratic of conductor $341$, $p=13$, $h=12\cdot13^{b-1}$ with $b\ge2$. Take any [eligible host with the size conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L179-L215) and $t>h$. As in [the earlier calculation](arithmetic29.md), the inflated quadratic character $\theta$ lies in exterior II. The field $E$ contains $L=\mathbb Q(\sqrt{341})$, has degree a power of two and is unramified at 13. This follows from the fixed-field description by the dyadic real part and the three quadratic conditions, since the two added primes exceed $2t+1$. Thus $a=c_v=b$ everywhere over 13 by the full cyclotomic image and the valuation of $(1+13)^h-1$.

For both finite and divisible coefficients, restriction identifies the strict group over $L$ with the $\operatorname{Gal}(E/L)$-invariants over $E$. Indeed apply inflation–restriction to absolute groups. The positive cohomology of each finite quotient of order prime to 13 vanishes by averaging. The same injectivity on decomposition groups above 13 and on inertia away from 13 detects precisely the required local conditions. The coefficients are unramified away from 13 in both fields. Projection to the nontrivial quadratic part over $L$ therefore selects the $\theta$-component over $E$, in the plus sign by parity.

For $0\le r\le b$ the finite module over $L$ is trivial as a Galois representation. Thus $H_r(L)$ consists of characters of the class group with the primes above 13 inverted. It is zero by class number one. We next verify directly that $H(L)$ has order 13, independently of the tower specialization in Review 29.

For $s=1,2$ take $R=\mathbb Z/13^s$. By the [finite Kummer comparison](kummer-nineteen.md), $H(L)[13^s]$ consists of $R$-valued characters unramified away from 13 whose restrictions at the two split places are multiples of
$$
 g\longmapsto(\kappa(g)^{-h}-1)/13^b\bmod 13^s,
$$
modulo the common global multiple. Here $\kappa$ is the cyclotomic character. Under local reciprocity at either copy of $\mathbb Q_{13}$ this is the normalized logarithm $\log_{13}(x)/13$ times the same unit, up to convention. Indeed the Teichmüller part disappears, $\log_{13}(13)=0$, and the exponential terms of degree at least two vanish after dividing by $13^b$ modulo $13^s$ since $s\le b$. The linear coefficient is $\pm h/13^{b-1}$. Each local map is onto.

By global class field theory and triviality of the class group, a pair of such restrictions extends uniquely precisely when its sum vanishes on diagonal $S$-units. This follows by quotienting ideles by units away from $S$ and by the global field. The quotient of the remaining two local factors by the diagonal $S$-units suffices, since the $S$-class group vanishes and the infinite factors admit no nontrivial odd-primary character.

The normalized logarithms of those units span $13\mathbb Z_{13}(1,-1)$. For detail, the Minkowski bound is below ten, $2,3,7$ are inert and $5$ is principal by $(19+\sqrt{341})/2$. The fundamental unit $\epsilon=(277+15\sqrt{341})/2$ is obtained by testing $x^2-341y^2=\pm4$ for $1\le y\le15$ as in Review 29. Together with $-1$, $\pi=(17+\sqrt{341})/2$ and its conjugate of norm $-13$ this generates the $S$-units. At roots $615,1582\bmod 13^3$ the twelfth powers of $\epsilon$ are $2029,170$. The unit coordinate of $\pi$ has twelfth power $1860$. All three differ from one by exactly valuation two. The norms force opposite logarithms.

Hence the coefficient pair $(u,v)\in R^2$ must satisfy $13(u-v)=0$. Quotient by the diagonal gives precisely $R[13]$, with conjugation acting by negation. Both $s=1$ and $s=2$ give order 13, proving the asserted order of the whole divisible-coefficient strict kernel. Applying (2) at $r=b$ now yields
$$
 \ell H_r(E)^\theta=
 \begin{cases}0&0\le r\le b,\\1&r\ge b+1.\end{cases}
$$
The equality at $b-1,b$ fails as a stopping test. The exponent $b$ can be as large as the chosen window permits. This example concerns the selected component. It asserts no vanishing of the other characters and assumes an eligible host, without deriving a new window existence theorem.

## 4. Earlier uses and exclusions

The [application rows](applications31-uses.csv) use the archived TeX as retrieved 5 October 2026. Both are constituent comparisons to control by local fixed terms. Independence remains unverified.

* Francesco Zerman, arXiv 2507.04980v2, uses [Nekovář's exact sequence](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/181141/source0.tex#L1494-L1498) and [residual vanishing plus Nakayama](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/181141/source0.tex#L1500-L1515) to identify extended and ordinary Greenberg groups for the lattice and its divisible dual. This deletes the local invariant correction under a hypothesis that fails in Section 3.
* Katharina Müller and Anwesh Ray, arXiv 2409.15056v2, use the [local Kummer row](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/165677/source0.tex#L411-L413) to [deduce finiteness away from $p$ and preserve corank at $p$](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/165677/source0.tex#L414-L418). They retain the finite quotient of fixed points at the residual level. We exclude the [subsequent global comparison as printed](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/165677/source0.tex#L429-L439). The upper middle term displays base $\mathbb Q$ and the lower one $\mathbb Q_{\rm cyc}$. Inflation–restriction with vanishing invariants identifies the former with the invariant part upstairs. For the asserted full middle isomorphism one may instead put both groups over $\mathbb Q_{\rm cyc}$ and use Kummer there. The given pro-$p$ argument ensures $E(\mathbb Q_{\rm cyc})[p]=0$, since any nonzero such space would contain a nonzero fixed vector.

Neither application carries out (2) across signed weights or the all-prime bound. The [finite checks](arith31.py) test the group argument and the arithmetic inputs separately.
