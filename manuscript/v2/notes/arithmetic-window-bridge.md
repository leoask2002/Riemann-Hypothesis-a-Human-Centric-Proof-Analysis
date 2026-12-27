# Pooling the Tate twists on each moving arithmetic field

On every eligible moving field the sum over all positive weights $h<H$ of the logarithmic orders of the strict groups killed by $p$ is $O(n(H+p)\log(2fp))$, where $n$ is the field degree and $f$ is a conductor multiple. This replaces a separate cost of $O(np\log(2fp))$ for each weight. Uniformly over the auxiliary primes, the resulting finite layers cost $o(B/x^2)$ up to a prime frontier larger by an asymptotic factor $x^{200.5}$. The estimate comes from summing tame character dimensions before estimating a class number. Higher elementary divisors and primes beyond the frontier still enter the original budget $B$.

## 1. One residual cohomology space for all weights

Fix a primitive target character $\psi$ of conductor $M$, $0<\varepsilon<1/52$, and a sufficiently late eligible scale $x$. For the dyadic index $j$ and the actual auxiliary pair $q,d$, write

$$
E=\mathbb Q(\zeta_{2^{j+2}})^+ K_\psi(\sqrt{-q},\sqrt{-d}),
\qquad n=[E:\mathbb Q],\quad f=2^{j+2}Mqd .
$$

Every field admitted by the fixed-subgroup predicate is isomorphic over $\mathbb Q$ to this field. Its degree and conductor satisfy $n\ll_\psi x^{2+8\varepsilon}$ and $\log(2f)\ll_{\psi,\varepsilon} x^{\varepsilon/5}\log^2(2x)$. For a coefficient prime $p$, let $S_p$ consist of its places, with archimedean places understood in global cohomology. Let $Z_{p,h}(E)$ be the classes in $H^1(G_{E,S_p},(\mathbb Q_p/\mathbb Z_p)(-h))$ restricting to zero above $p$. Each such group is finite and its logarithmic order is the length in the release times $\log p$. Here $1\le h<H$, with $H=\lfloor x^{401}\rfloor$ in the strongest source premise. [Pinned field, cutoff and quantifiers](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L10-L43) · [Strict local conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L50-L78) · [Finite groups and finite support at fixed field and weight](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-3/all-prime-depth.md)

Put $U=E(\mu_p)$, $m=[U:E]$, $\Delta=\operatorname{Gal}(U/E)$, and let $\omega:\Delta\hookrightarrow\mathbb F_p^\times$ denote the cyclotomic character. At $p=2$ take $U=E$ and $m=1$. At every prime put $V=H^1(G_{U,S_p},\mathbb F_p)$ with trivial coefficients and its natural conjugation action of $\Delta$.

**Proposition 1.** For any nonnegative integer depths $b_h$, one has

$$
\sum_{h=1}^{H-1}\log |Z_{p,h}(E)[p^{b_h}]|
 \ \le\
 \max_{r\bmod m}\left(\sum_{\substack{1\le h<H\\h\equiv r\bmod m}} b_h\right)\log |V|.
\tag{1}
$$

Indeed multiplication by $p$ on the divisible coefficient group gives a surjection from finite-coefficient $H^1(G_{E,S_p},\mathbb F_p(-h))$ onto the $p$-torsion of divisible-coefficient $H^1$. Taking the inverse image of $Z_{p,h}(E)[p]$ makes the latter a quotient of a subspace. Inflation–restriction for the prime-to-$p$ group $\Delta$ identifies the finite-coefficient space with $(V\otimes\omega^{-h})^\Delta$. Both $H^1$ and $H^2$ of $\Delta$ vanish on these coefficients by averaging. This uses $U/E$ unramified at all finite places away from $p$, including when $p=q$ or $p=d$. Thus the strict group's residual rank is at most $\dim V^{\omega^h}$. The conjugation action here is on cohomology; the inverse sign sometimes used for the corresponding class group comes from duality.

For a finite abelian $p$-group $Z$, each layer $Z[p^{i+1}]/Z[p^i]$ injects into $Z[p]$ by multiplication by $p^i$. Therefore $\log|Z[p^b]|\le b\log|Z[p]|$ also at depths exceeding the exponent. Sum by residues $h\bmod m$. All $m$ characters of $\Delta$ split over $\mathbb F_p$ and the sum of their eigenspace dimensions is $\dim V$. This proves (1). The proof makes no lift of a strict class satisfy finite-coefficient local vanishing. Distinct weights may have different local boundary kernels. [Earlier use of distinct twists of one cyclotomic module, Jordan–Klagsbrun–Poonen–Skinner–Zaytman, §§2 and 5](https://msp.org/tunis/2020/2-2/tunis-v2-n2-p02-p.pdf)

For the size of $V$, identify $\mathbb F_p$ with $\mu_p$ as a $G_U$-module. Only cardinality is used in this identification. By Kummer theory,

$$
0\longrightarrow \mathcal O_U[1/p]^\times/
                   (\mathcal O_U[1/p]^\times)^p
\longrightarrow H^1(G_{U,S_p},\mu_p)
\longrightarrow \mathrm{Cl}(\mathcal O_U[1/p])[p]\longrightarrow 0 .
$$

In the radical description the valuations outside $p$ must be multiples of $p$, which gives exactly the displayed ideal-class term. The degree of $U$ is $D=nm$ and $U$ is totally imaginary. With $s$ places over $p$, the dimension of the unit quotient is $r_2-1+s+1=D/2+s$; the last dimension is the cyclic root-of-unity contribution. In particular it is at most $2D$. In fact $s\le n$, since $\mathbb Q(\mu_p)$ has one place above $p$ of local degree $p-1$. The abelian field $U$ has conductor dividing $fp$ and $|\operatorname{disc} U|\le(fp)^D$. Minkowski's bound supplies an integral ideal of norm at most $2^D(fp)^{D/2}$ in each ordinary class. The number of ideals with norm at most $Y$ is at most $Y^2\zeta(2)^D$ by its Euler product. The localized class group is a quotient of the ordinary one, hence

$$
\log|V|\ll nm\log(2fp).
\tag{2}
$$

The same reasoning works for $p=2$ because $E$ is totally imaginary. [Kummer exact sequence](https://stacks.math.columbia.edu/tag/03PK) · [Class-number and discriminant calculation on the original fields](remaining-prime-depths.md)

Putting all $b_h=1$ in (1) yields the following full-field aggregate, with an absolute implied constant:

$$
\sum_{1\le h<H}\log|Z_{p,h}(E)[p]|
 \ll n\,m\left\lceil\frac{H-1}{m}\right\rceil\log(2fp)
 \ll n(H+p)\log(2fp).
\tag{3}
$$

For $p\nmid 2Mqd$ one has $m=p-1$, because the host is unramified at $p$. At $p=q$ or $d$, $m=(p-1)/2$ on every sufficiently late page. Only the corresponding quadratic factor ramifies there and has ramification index two. It is also the unique quadratic subfield of $\mathbb Q(\mu_p)$, since $p\equiv3\bmod4$. The intersection cannot be bigger, since it is totally ramified over $\mathbb Q$ at $p$. At odd $p\mid M$ the intersection can be retained exactly as $m=(p-1)/[E\cap\mathbb Q(\mu_p):\mathbb Q]$. Its index cancels in (3). This also explains why adjoining the full $p$-power tower is unnecessary for (1). A sparse set of weights occupying each residue at most once can be estimated at residual depth for a single cost $\log|V|$, independently of the ambient $H$.

For odd $p$ there is an independent check with a smaller residual module. Theorem 2.5 of Jordan et al. describes $K_{2h}(\mathcal O_E)/p$ as the $\omega^{-h}$ eigenspace of

$$
C=\mathrm{Cl}(\mathcal O_U[1/p])/p
       \ \oplus\ \mathrm{Br}(\mathcal O_U[1/p])[p].
$$

The Pontryagin dual of the original strict group is a subgroup of $K_{2h}(\mathcal O_E)\{p\}$. For finite abelian $p$-groups, the rank of a subgroup is at most the rank of the whole group, as seen on $p$-torsion. Thus $\dim Z_{p,h}(E)[p]\le\dim C^{\omega^{-h}}$. Corollary 4.2 gives the Brauer term as the sum-zero subspace of the permutation module on the $s$ places over $p$, of dimension $s-1$. The previous class-number bound proves (3) again. Moreover, every absent eigenspace of this finite $C$ eliminates the corresponding weights from the entire tail at $p$, at all depths. The test is valid also at ramified primes. A nonzero eigenspace gives an upper bound on the rank, with the exponent still to be bounded. [Jordan et al., Theorem 2.5 and Corollary 4.2](https://arxiv.org/pdf/1703.00108#page=5) · [Wild-kernel comparison](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-1/arithmetic.md)

## 2. A uniformly affordable range and the residual common-window test

Set $t=x^\varepsilon,\ B=\exp(t/2),\ L=B/x^5$, and $r_p=\lfloor L/[p(p+H)]\rfloor$. Let $V_{\rm vis}$ denote the sum of the logarithmic orders through depths $r_p$ over all primes and all $1\le h<H$. Equations (1)–(3) give, uniformly in the choice of pair and field,

$$
\begin{aligned}
 V_{\rm vis}
 &\ll nL\sum_{p\le\sqrt L}\frac{\log(2fp)}p\\
 &\ll n L\log(2f\sqrt L)(1+\log\sqrt L)\\
 &\ll_{\psi,\varepsilon} Bx^{-3+10\varepsilon}=o(B/x^2).
\end{aligned}
\tag{4}
$$

The second line only uses the elementary integer harmonic sum. Both log factors are $O_{\psi,\varepsilon}(t)$ on eligible pages. At a fixed prime the layer bound is applied at precisely $r_p$; the deep cyclic summands remain in the image of multiplication by $p^{r_p}$.

The previous depth was $\lfloor B/(x^{406}p^2)\rfloor$. Before rounding, the ratio of new to previous depth is $x^{401}p/(p+H)$. For $H\le x^{401}$ at sufficiently large $x$ this exceeds one at every prime. The new prime frontier is the positive root of $p(p+H)=L$, asymptotic to $\sqrt B/x^{5/2}$. The previous frontier was $\sqrt B/x^{203}$, so the ratio is asymptotic to $x^{200.5}$. The coefficient $1/4$ of $x^\varepsilon$ in the log of the frontier stays the same. The improvement concerns the growing polynomial factor and every layer below the new boundary. [Previous pointwise-in-weight range](remaining-prime-depths.md)

Define the tail on the same field by

$$
T(E,H,x)=\sum_p\sum_{1\le h<H}\log |p^{r_p}Z_{p,h}(E)|.
\tag{5}
$$

For each summand the kernel–image formula gives total cost $V_{\rm vis}+T$ exactly. Finite support at fixed $E,h$ justifies the unrestricted prime sum, or one can take suprema over the finite prime sets in the statement. Thus (4) isolates the sufficient bound $T\le B/2$ at all sufficiently large scales. In the strongest premise the same admissible pair, fixed before interval selection, must pass at every real $x\in[W,W^2]$ on its selected pages.

For the weaker window record actually consumed, put $a=a_e=(c2^{e-1})^{1/(2+8\varepsilon)}$, $b=b_e=2^{1/(2+8\varepsilon)}a$ on a fixed cell, and use $H=\lfloor b^{400}\rfloor$, $x=a$ in (4)–(5). If the fraction of candidate pairs with $T(E,H,a)\le B(a)/2$ on the associated field exceeds the analytic failure probability $\eta_e\ll a^{-\varepsilon}\log^4(2a)$ under the sequential pair sampler, some pair passes both tests. That pair supplies the cohomology estimate for the whole cell by monotonicity. Late consecutive successful cells covering the required power intervals would supply this window input. This derives the test for the smaller residual $T$; the fraction condition and the block selection are still hypotheses. G13 additionally asks for pointwise trace valuations at the separating marks. None occur in (1), and a bound on aggregate cardinality alone cannot produce a witness at a specified mark. [Same-field interval criterion and sampler](common-field-pages.md) · [Exact marked comparison and current fixed-datum subcase](arithmetic-supply.md)

## 3. An auxiliary-pair-independent necessary condition over the rationals

Specialize $\psi=1$. Then $E/\mathbb Q$ has 2-power degree. For every odd $p$, restriction identifies $Z_{p,h}(\mathbb Q)$ with $Z_{p,h}(E)^{\operatorname{Gal}(E/\mathbb Q)}$. Restriction preserves both strict local conditions. Conversely the norm of a strict class is strict, by local restriction–corestriction, including at the primes ramifying in $E/\mathbb Q$ away from $p$: unramified cohomology classes transfer to unramified classes there by the inertia double-coset formula. Applying restriction after norm to an invariant multiplies it by $[E:\mathbb Q]$, a $p$-adic unit. This proves the equality for the original divisible-coefficient groups.

Over $\mathbb Q$ there is a single $p$-adic place. Its full $p$-adic cyclotomic image equals the global image $\mathbb Z_p^\times$, by local total ramification. Hence for $A=(\mathbb Q_p/\mathbb Z_p)(-h)$ the map $A^{G_\mathbb Q}\to A^{G_{\mathbb Q_p}}$ is the identity on the same subgroup. Poitou–Tate and local duality now give zero image for integral $H^2(\mathbb Z[1/p],\mathbb Z_p(h+1))$ in local $H^2$. Its entire group is the Pontryagin dual of $Z_{p,h}(\mathbb Q)$. There is no odd-primary correction at the real place. Étale comparison and localization identify this integral $H^2$ with $K_{2h}(\mathbb Z)\{p\}$: the relevant positive-degree finite-field terms have no $p$-primary part. This reasoning also covers $p-1\mid h$, when the two divisible-coefficient invariant groups can both be nonzero. [Kolster–Movahhedi, pp. 35–38](https://www.numdam.org/article/AIF_2000__50_1_35_0.pdf) · [Quillen–Lichtenbaum formulation, Theorem 2.1](https://msp.org/tunis/2020/2-2/tunis-v2-n2-p02-p.pdf) · [Complete local correction](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-1/arithmetic.md)

Write $|C|_{\rm odd}$ for the odd part of a finite group's order and $M_0(N)=\sum_{k=1}^N\log|K_{4k}(\mathbb Z)|_{\rm odd}$. For every successful source interval $[W,W^2]$ with cutoff exponent $401$,

$$
M_0(N)\ \le\ \exp\!\left(\tfrac12(2N+1)^{\varepsilon/401}\right)
 \quad\text{for all integers }N\text{ with }W^{401}\le2N+1\le W^{802}.
\tag{6}
$$

Indeed choose $x=(2N+1)^{1/401}$. The original cutoff is exactly $2N+1$, so every positive even $h=2k$ through $2N$ is included. Restriction and the equality of the orders just established bound the indicated sum by the whole host cost. With admissible pairs available at arbitrarily late scales and $\varepsilon$ arbitrarily small, (6) in particular forces $\liminf_{N\to\infty}\log\log(3+M_0(N))/\log N=0$. Each successful interval constrains all the displayed $N$ together. [Nonvacuity of the prime-pair conditions](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3/host-pairs.md)

The stronger quantifier in the source gives two additional restrictions. For a fixed $\varepsilon$ and an admissible page selection, its $J$ must work for every sufficiently large outer $X$, and an admissible pair exists at every such $X^{1/J}$. The selected $W$ then obeys $X^{1/J}\le W\le X^{1/2}$, so $J\ge2$. Every sufficiently late interval $[s-\log J,s]$ in the variable $\log\log x$, where $s=\log\log X$, contains a full good segment $[\log\log W,\log\log W+\log2]$. In particular the good segments have lower uniform density at least $\log2/\log J$ in that coordinate, by partition into adjacent intervals of length $\log J$. The change to $\log\log(x^{401})$ adds only $\log401$.

There is also an all-integer estimate with a $J$-dependent loss. Set $u=(2N+1)^{1/401}$, use $X=u^{J/2}$, and select such a $W$. Then $\sqrt u\le W\le u^{J/4}$ and $W^2\ge u$. Evaluate the host at $x=\max(W,u)$, where every $h=2k$ through $2N$ is allowed. For all sufficiently large $N$,

$$
M_0(N)\le \exp\!\left(\tfrac12(2N+1)^{(\varepsilon/401)\max(1,J/4)}\right).
\tag{7}
$$

When $2\le J\le4$ the exponent agrees with (6) for every late integer. The source leaves $J$ dependent on $\varepsilon$, so (7) alone gives no arbitrarily small exponent uniformly across all integers.

There is an unconditional all-depth subcase. For every odd $p<2^{31}$, the even-character part of the $p$-class group of $\mathbb Q(\mu_p)$ vanishes by the verified Kummer–Vandiver range. Jordan et al., Theorem 5.1, identify $K_{2h}(\mathbb Z)/p$ with the $\omega^{-h}$ component of the class group modulo $p$. For even $h>0$ this is zero, hence the entire finite $p$-primary group is zero. Its invariant summand on every trivial-target host accordingly vanishes at every depth, throughout every eligible interval. The same argument works at any odd prime satisfying Vandiver. Soulé's Theorem 2 and Lemma 2 bound the part of $K_m(\mathbb Z)$ away from primes up to $2m+2$, with $\log k(m)\le m^{20m^4}$ for $m\ge6$. The later literature also records global K-theory bounds modulo small primes. These upper bounds have different growth in $m$ from (6); their size does not prove an incompatibility with (6), and the necessary condition is compatible with $M_0=0$. The unresolved quantitative problem includes large-prime support and deep elementary divisors. [Hart–Harvey–Ong, verified range](https://arxiv.org/abs/1605.02398) · [Jordan et al., Theorem 5.1](https://msp.org/tunis/2020/2-2/tunis-v2-n2-p02-p.pdf) · [Kurihara, Corollary 1.5](https://www.numdam.org/item/CM_1992__81_2_223_0.pdf) · [Soulé, Theorem 2 and Lemma 2](https://arxiv.org/pdf/math/9812171#page=9) · [Emery, 2024, introduction and scope](https://doi.org/10.1007/s00229-024-01598-4)

For comparison, Soulé's subsequent Proposition 4(iv) over $\mathbb Q$ gives $\log\log k(m)\le8m^4\log m$ at $m\ge9$; the product in his Theorem 3 ranges over sufficiently large primes at each weight. This improves the earlier constants but does not supply (6). [Soulé, 2003, Theorem 3 and Proposition 4(iv)](https://ems.press/content/book-chapter-files/27335#page=19)

Equations (1)–(7) are retrospective deductions from the stated historical inputs and the release's field and cutoff. The accompanying exact calculation checks 3,072 finite character profiles and cutoffs, 27 integer depth probes and 357 logarithmic interval choices. The profiles are abstract finite groups. Internal checks include a second proof of (3) for odd primes. Independent refereeing and a formal verification of these deductions remain outstanding. The marked comparison in G13, the full arithmetic and shared-window estimates in G08, G14 and G17, and all five independent end-to-end reconstructions remain open.
