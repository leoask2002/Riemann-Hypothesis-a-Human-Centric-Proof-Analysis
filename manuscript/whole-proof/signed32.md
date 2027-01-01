# G14 and J14 · One ordinary class group for every weight at a given precision

**Result.** At any odd prime the entire list of strict groups killed by $p^b$, in both signs and at every positive weight, can be read from one finite ordinary class group with the primes over $p$ inverted. This includes primes dividing the host degree. The same test at two costs at most $2+\#\{v\mid2\}$ units of length per weight. In the cubic half of Case III, the first layer alone often suffices. If it fails, each further layer tests a single compatible congruence. These deductions concern the original field and coefficients. They give a reduction of the uniform estimates and no new Lean check.

## 1. Which cyclotomic layer works?

Take any of the [CM hosts and local data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L37). Write $E$ for the field, $n$ for its degree, $S$ for the places above $p$, $A=(\mathbb Q_p/\mathbb Z_p)(-h)$ with $h\ge1$, and $H$ for [the strict kernel](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L53-L78). Use the cyclotomic character $\kappa$. Take $s\ge1$ at odd $p$ and $s\ge2$ at two so that $1+p^s\mathbb Z_p$ belongs to the local cyclotomic image at **every** $v\in S$. One may take
$$
 s=v_p(n)+\begin{cases}1&p\text{ odd},\\2&p=2.\end{cases}
$$
Indeed the local image has index dividing the local degree by the cyclotomic intersection formula. The degree divides $n$ by Galoisness. Intersect with the procyclic principal subgroup starting at $1$ or $2$ digits respectively.

For $b\ge1$ form
$$
 F=E(\mu_{p^{s+b}}),\qquad
 C_F=\mathrm{Cl}(\mathcal O_F[1/p])[p^\infty],\qquad
 W_b=\operatorname{Hom}_{\operatorname{Gal}(F/E)}(C_F,A[p^b]).
$$
All the weight dependence of this construction is in the scalar on the target line. Use ordinary class groups, with no choice of regulators, no ray conditions and no semisimplicity of the relative Galois action.

At **odd** $p$ restriction induces a natural isomorphism
$$
 H[p^b]\simeq W_b. \tag{1}
$$
It respects every automorphism over $\mathbb Q$, acting on a homomorphism by inverse conjugation on the argument and the twist on the value. Thus one takes [the released signs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L107-L189) directly on this finite group. No idempotent involving $1/n$ occurs. At **two**, with $w_b=\ell W_b$, the same map gives
$$
 w_b-2-|S|\le\ell H[2^b]\le w_b+1. \tag{2}
$$
It is an isomorphism if $i\in E$. Here $\ell$ is length over $\mathbb Z_p$.

**Proof.** Put $F_\infty=E(\mu_{p^\infty})$, $\Gamma=\operatorname{Gal}(F_\infty/E)$, and let $X$ be the Galois group of the maximal abelian pro-$p$ extension of $F_\infty$ unramified everywhere and split above $p$. Work in absolute groups, imposing unramifiedness on inertia away from $p$. The coefficient action is trivial on this inertia, which lies in the absolute group of $F_\infty$. Put $U=\operatorname{Hom}_{\Gamma,\mathrm{cont}}(X,A)$.

For the global group $\Gamma$ and each local cyclotomic image $D$ the groups $H^j(-,A)$, $j=1,2$, vanish at odd primes. They vanish also at two when $i\in E$. Indeed one may take the intersection with $1+p\mathbb Z_p$ or $1+4\mathbb Z_2$ first. This open procyclic subgroup has cohomological dimension one and its generator minus one is surjective on $A$ by $h>0$. Its invariants are cyclic finite. At odd $p$ the residual quotient has order prime to $p$. At two the quotient has order at most two, so in general $H^1$ and $H^2$ each have length at most one by the cyclic cohomology formulas on the finite cyclic invariants.

By inflation–restriction the map $H\to U$ is therefore bijective at odd primes. More explicitly the obstruction to lifting belongs to $H^2(\Gamma,A)$, a lift already vanishes on inertia away from $p$, and its local classes above $p$ lie in the inflations from $H^1(D,A)$. At two the kernel has length at most one and the cokernel at most $1+|S|$ by the same argument, taking the localization map on the group of all lifts. Restricting to $2^b$-torsion costs at most one further unit in the cokernel, by the connecting map into the kernel modulo $2^b$.

It remains to identify $U[p^b]$. Restricting $W_b$ to the absolute group of $F_\infty$ is injective. A homomorphism in the kernel factors through $\operatorname{Gal}(F_\infty/F)$, which has full decomposition at each place over $p$ by the choice of $s$. The splitting condition kills it. Conversely let $z\in U[p^b]$. To see splitting **at this exact layer**, lift $z$ first over $E$ when the global and local cohomology vanishes, and in the general dyadic case first over $E(i)$. These fields lie in $F$. There a unique strict lift exists and is killed by $p^b$. Represent it by a cocycle with values in $A[p^b]$. At each place over $p$ it equals a boundary $d a_v$ in divisible coefficients, so $p^b a_v$ is invariant. The local image still contains $1+p^s\mathbb Z_p$, giving
$$
 p^{b+s+v_p(h)}a_v=0
$$
by lifting powers of $1+p^s$. Over $F$ the coefficient action is trivial to at least this precision since $\kappa\equiv1\pmod {p^{s+b}}$. Thus the restriction is a homomorphism actually zero over $p$ and unramified elsewhere. Artin reciprocity makes it a homomorphism on $C_F$. It is equivariant by uniqueness of the split homomorphism extending $z$, using the injectivity just proved without imposing equivariance. This proves (1) and (2). In particular the extra digits above $b$ account for the [delayed local primitives](arith31.md). Passing to the smallest field trivializing the finite coefficient could lose them.

## 2. The exact budget reduction

At an odd prime test a sign, or both together, against an integer allowance $D\ge0$. The full length is at most $D$ **if and only if** the corresponding length of $W_{D+1}$ is at most $D$. Indeed an element of order at least $p^{D+1}$ already gives length $D+1$ on truncation. In its absence truncation is exact. At a fixed prime one can sum over every weight against a common $D$ using the same field. At two the sufficient test is $\sum_{h<t}w_{D+1}+(t-1)\le D$ with positive weights understood. The necessary test replaces $+(t-1)$ by $-(2+|S|)(t-1)$. The difference is polynomial on [the prescribed pages](plus28.md).

For the [exterior sum](g14-signed.md) with real allowance $B$, test each prime at $b_p=1+\lfloor B/\log p\rfloor$. Apply the same weighted inequality to the resulting plus groups. This is equivalent, including finiteness, because failure to recover a whole group already exceeds $B$. Above $e^B$ the tests are residual. There is no proof here of uniform vanishing there. For $p\nmid n$ one can also take individual character components after unramified scalar extension. For $p\mid n$ keep the signed calculation on the field. This gives a direct test of the interior sum without claiming to separate characters of order divisible by $p$. No changes of host, weights or interval are made. The fields in this test can have exponentially large degree in the allowance.

## 3. In the length-one case, the first layer decides which test remains

Use [Review 29, §§1–2](arithmetic29.md) at an exterior odd prime and one residue class of $h$ modulo $p-1$. Keep its notations $\lambda=\theta\omega^h$, $\tau=\lambda^{-1}$, $L$, $O$, $Y$, $T=\gamma-1$ and $t_h=(1+p)^h-1$. Here $\langle\kappa\rangle(\gamma)=(1+p)^{-1}$. Assume $p$ does **not** split completely in $L$, and set
$$
 L_j=L\mathbb Q_j,\qquad
 A_j=(\mathrm{Cl}(L_j)[p^\infty])_\tau
$$
where $[\mathbb Q_j:\mathbb Q]=p^j$ in the cyclotomic tower. All assertions about cyclicity and length below are over $O$. For every $j\ge0$,
$$
 A_j=Y/((1+T)^{p^j}-1)Y. \tag{3}
$$
Indeed repeat the abelianization in Review 29 at $L_j$, retaining the action of $\Delta=\mathrm{Gal}(L/\mathbb Q)$. The kernel over the cyclotomic quotient in that abelianization is the module of coinvariants in (3). The local cyclotomic terms are permutation modules on the places over $p$, with trivial stabilizer action on each local quotient by abelianity. The stabilizer in $\Delta$ remains the original nontrivial decomposition subgroup since the cyclotomic layer is totally ramified of relatively prime degree. The faithful character $\tau$ kills these permutation terms and the classes of the primes over $p$. It kills the cyclotomic quotient as well. This proves (3) using ordinary class groups. At a split prime the same identification with an ordinary class component is unjustified. Use (1) instead.

Suppose $\ell A_0=1$. Then **every** $V_h$ in this progression has length exactly one unless $A_1$ is cyclic of length two. In that remaining case write $a=\ell_O Y$ allowing infinity. The module $Y$ is cyclic over $O$, and $\gamma$ acts by a scalar $u\equiv1\bmod p$ with $v_p(u-1)=1$. For any lift of that scalar,
$$
 \ell A_j=\min(a,j+1),\qquad
 \ell V_h=\min(a,v_p(u-(1+p)^h)). \tag{4}
$$
The scalar is only needed modulo the indicated power.

To prove this, $Y$ has one generator $y$ over $O[[T]]$ by compact Nakayama. Write $py=Tg(T)y$. If $g(0)$ is a nonunit, $p-t_hg(t_h)$ has valuation exactly one. This forces length one since the residual quotient is nonzero. Otherwise $TY=pY$, so $Y/pY$ has dimension one. Compact Nakayama over $O$ gives cyclicity, also by lifting the generator successively modulo powers of $p$ on every finite quotient. If $Y$ has length one the conclusion is immediate. Otherwise $TY=pY$ gives the stated scalar valuation and (4) follows by lifting powers and [the specialization](arithmetic29.md). Conversely if $A_1$ is cyclic of length two then $Y/pY$ has dimension one. Indeed $A_1/pA_1=Y/(p,T^p)Y$ and a cyclic power series module modulo $p$ of dimension at least two still has dimension at least two after imposing $T^p=0$. Thus $Y$ is cyclic over $O$ and the bottom length forces $TY=pY$.

In particular to have length at least $b\ge2$ one needs $A_{b-1}$ cyclic of length $b$ with the actual action of $\gamma$ equal to multiplication by $(1+p)^h$. These conditions suffice. For each $b$ the surviving weights lie in a single residue class modulo $p^{b-1}$ or the set is empty. Intersect with the prescribed class modulo $p-1$. The two congruences leave at most one weight below $t$ as soon as $(p-1)p^{b-1}\ge t$. Already the first layer selects the only possible residue modulo $p$ at which length can exceed one.

For [Case III with odd part three](arithmetic29.md), on the half residue $p-1\mid2h$, $p-1\nmid h$, one has $L=K_\theta(\sqrt p)$. Ramification supplies the nonsplitting condition. At sufficiently large $p\equiv5\bmod12$ the components vanish, and at $p\equiv1\bmod12$ at most one has positive bottom length, necessarily one. Thus **a length above $D\ge1$ occurs exactly when the corresponding $A_D$ is cyclic of length $D+1$ with that scalar action** for this bottom component. One may take $D=\lfloor(pNh)^C/\log p\rfloor$ for [the individual estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L60-L69). No effective exclusion of such growth is known from these tests. For a warning, the abstract modules $O/p^a$ with $u=1+p$ have identical $A_j$ and action through any fixed $j<a$ but length $a$ at $h=1$. For a prescribed weight prime to $p$ use its power of $1+p$ instead.

## 4. An earlier application at J14

Anwesh Ray, [arXiv:2609.03954v1](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/209329/provenance.json#L2-L22), uses [cyclotomic specialization](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/209329/source0.tex#L797-L831) to get [one finite set of exceptional twists](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/209329/source0.tex#L1116-L1160). A positive-rank kernel for $T-a$ contains a vector without $p$-torsion, so its annihilator is precisely $(T-a)$ by evaluation. Each of the finitely many character components has finitely many associated primes. The scalar powers for different weights are distinct. In [the general linear group application](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/209329/source0.tex#L2124-L2160) Ray chooses all ordered cocharacter differences outside that same set, while maintaining the required parity and distinctness. Each new coordinate avoids only finitely many linear constraints within an infinite progression.

Compare the release's [exception selection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Exc.lean#L7-L42) and [use for the fixed odd layer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/PartB.lean#L50-L85). Ray treats rational obstruction over a fixed prime using a module allowing ramification there. Even $O/p^a$ in the last example has no positive-rank kernel at any weight. The comparison does not bound finite lengths for the strict group or furnish one interval controlling consecutive prescribed weights. It is a constituent application. The cited cohomological inputs and the full deformation argument have not been reverified.

## 5. Finite checks

[The program](signed32.py) tests a semidirect product with cyclic normal group generated by $x$, procyclic generator $\gamma$ and two local sections generated by $\gamma$ and $x\gamma^{p^z}$. On the finite layer the second splitting relation is a geometric sum. Its length depends on the local index $p^z$. All 1,944 comparisons agree with the equivariant calculation and dropping a layer from that splitting test loses classes in 930. The test with one fewer layer is a comparison of relations, including cases where more precision than that layer supplies would be needed for the coefficient.

There are 16,300 scalar comparisons of (4), 60 pairs with identical initial layers and different final lengths, 18 noncyclic first layers checked on 108 weights and 86 dyadic cyclic cohomology checks. The two-dimensional examples enumerate images of the operators for $T$ with rows $(0,1),(p,dp)$ over $\mathbb Z/p^a$. These are tests of the deductions on modules. They do not exhibit new number fields or verify the class field theory inputs.
