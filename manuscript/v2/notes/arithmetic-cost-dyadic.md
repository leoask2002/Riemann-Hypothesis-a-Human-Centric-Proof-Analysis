# The full dyadic group on the critical sign

Let $q\equiv3\pmod8$ and $d\equiv7\pmod {16}$ be distinct primes.
Write $D_j=\mathbb Q(\zeta_{2^{j+2}})^+$, $j\ge0$, and put

$$
E_j=D_j(\sqrt{-q},\sqrt{-d}),\quad
 L_j=E_j(i),\quad F_j=L_j^+=D_j(\sqrt q,\sqrt d).
$$

For a number field $P$, let $Z_h(P)$ denote the strict group with
coefficients $A_h=(\mathbb Q_2/\mathbb Z_2)(-h)$, unramified away from
2 and locally zero at every dyadic place. Complex conjugation $c$ acts
on both the field and the coefficient. The source uses $h\ge1$.
[Page, prime congruences and cutoff](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L10-L49);
[coefficients and strict localization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L46-L76).

**Theorem D1.**  At every layer and weight,

$$
c z=(-1)^{h+1}z\qquad
        (z\in Z_h(E_j)\ \text{or}\ z\in Z_h(L_j)).                 \tag{D1}
$$

Thus the full group equals its critical eigensubgroup over
$\mathbb Z_2$. Its intersection with the opposite eigensubgroup is
exactly its subgroup killed by two. This covers every fixed primitive
target of 2-power conductor at all sufficiently large eligible scales.
It extends the every-scale bound on the untwisted host to the augmented
host $L_j$ and determines the action on both hosts.

**Odd ordinary class numbers in the real tower.** 
Put $k=\mathbb Q(\sqrt{qd})$, $k_j=kD_j$. Recall Chevalley's formula
for the ordinary ambiguous ideal classes in a cyclic extension $V/U$
with no real place becoming complex:

$$
|\mathrm{Cl}(V)^{\mathrm{Gal}(V/U)}|
 =\frac{|\mathrm{Cl}(U)|\prod_{v\text{ finite}}e_v}
 {[V:U]\,[\mathcal O_U^\times:
       \mathcal O_U^\times\cap N_{V/U}V^\times]} .               \tag{D2}
$$

The discriminant of $k$ is $qd$, and both ramified primes have index
two. The unit $-1$ fails the local norm test at $q$: a unit norm
in a tamely ramified quadratic extension has square residue, whereas
$-1$ is a nonsquare modulo $q$. Hence the ambiguous class number in
$k/\mathbb Q$ is one. A nonzero finite 2-group acted on by a 2-group
has a nonzero fixed element, by orbit counting. Thus $k$ has odd
ordinary class number. Since $qd\equiv5\pmod8$, its unique dyadic
completion is unramified quadratic over $\mathbb Q_2$. The dyadic
place is totally ramified in $k_j/k$, with no other ramification.
Formula (D2) and orbit counting give odd ordinary class number for $k_j$.

In the biquadratic extension $F_j/D_j$, every inertia group at $q$
has order two, changing the sign of $\sqrt q$ and fixing $\sqrt d$.
It consequently changes the sign of $\sqrt{qd}$. The same argument
with the letters exchanged applies at $d$. Thus $F_j/k_j$ has no
ramification there. No other odd prime ramifies, the infinite places
remain real, and there is only one dyadic place of $k_j$. Consequently
the finite ramification product in (D2) is at most the degree two;
its 2-adic valuation is at most one. The ambiguous class number is odd,
and so is the ordinary class number of $F_j$. This last quadratic
step is what permits adding $i$ to the original host.
[Yu (2014, revised 2016), Theorem 1.1, proof of Chevalley's formula](https://arxiv.org/pdf/1412.1458#page=2);
[Kida (1979), Lemmas 1--3, the real dyadic layers and ambiguous classes](https://www.jstage.jst.go.jp/article/tmj1949/31/1/31_1_91/_pdf/-char/en#page=2).
For example, $j=0,q=3,d=7$ gives a real biquadratic field of
discriminant $7056$, ordinary class number one and narrow class
number two. The ordinary norm on ideals in the next step is essential.
[LMFDB, field 4.4.7056.1, ordinary and narrow class groups](https://www.lmfdb.org/NumberField/4.4.7056.1).

**Transfer from ordinary classes to twisted strict classes.** 
For every $N$, the operator $1+c$ on $\mathrm{Cl}(L_N)$ is ideal
norm to $F_N$ followed by extension. It therefore kills
$\mathrm{Cl}(L_N)[2^\infty]$. Take a class in $Z_h(L_j)$, represented
by a continuous cocycle $z$. Its image in the discrete coefficient is
finite by compactness. At each dyadic place the cocycle is a coboundary
of a single element of $A_h$. Choose $N\ge j$ large enough that the
cyclotomic action over $L_N$ fixes all values of $z$ and all these
finitely many elements. At conjugate places the transformed choices
differ only by a conjugate and a value of $z$, which are also fixed.
The restriction of $z$ is now a finite-valued character, unramified
away from 2 and split at the dyadic places. It factors through the
ordinary class group by class field theory. On this character the
operator $c$ acts by $(-1)^h$ on values and by inversion on the
2-primary ideal classes. This gives (D1) after restriction.

Restriction from $L_j$ to $L_N$ is injective on cohomology with
the divisible coefficient. Indeed its kernel is the inflation of
$H^1(G,A_h^{G_{L_N}})$, $G=\mathrm{Gal}(L_N/L_j)$.
The cyclotomic image on the twist over $L_j$ is infinite procyclic
and torsion free since $i\in L_j$ and $h\ge1$.
Its kernel fixes $L_N$. For its topological generator $u$ and
$s=|G|$, the upstairs invariants are $A_h[u^s-1]$.
On this cyclic group the kernel of multiplication by
$(u^s-1)/(u-1)$ equals the image of $u-1$, by their 2-adic
valuations. The cyclic cohomology formula gives zero, proving (D1)
on $L_j$. This finite-level argument is also the class-field
mechanism behind the cyclotomic description of the *wild kernel*.
[Validire (2009), Section 3, Schneider's identification and Theorem 3.1](https://www.numdam.org/article/JTNB_2009__21_2_439_0.pdf#page=8).

To descend to $E_j$, fix one dyadic completion and embed all the
local fields in it compatibly. Globally the intersection of $E_j$
with the full 2-power cyclotomic field is $D_j$: all three quadratic
wings over $D_j$ ramify at $q$ or $d$. At the chosen dyadic
place its completion is the compositum of $(D_j)_2$ with the unramified
quadratic field, since $-q\equiv5\pmod8$ and $-d\equiv1\pmod8$.
The local 2-power cyclotomic extension is totally ramified, so the
local cyclotomic intersection is exactly $(D_j)_2$. Adjoining $i$
enlarges both intersections to $D_j(i)$ and $(D_j)_2(i)$,
respectively. Globally this follows also by taking the fixed subspace
of both odd inertia groups in the elementary quadratic compositum over
$D_j(i)$. Thus the dyadic decomposition group of $L_j/E_j$ is
the full group of order two and $A_h^{G_{L_j}}=A_h^{G_{(L_j)_w}}$.
The global inflation kernel for restriction is injected into the local
one by the identity on the group and the coefficient invariants. A strict
class is locally zero, so restriction is injective on $Z_h(E_j)$.
Equivariance proves (D1) there as well.

**A bound for the common 2-torsion.** 
In fact $\dim_{\mathbb F_2}Z_h(L_j)[2]\le26$, hence also for $E_j$.
Here are elementary bounds independent of $q,d,j,h$.
For a quadratic extension $V/U$ of totally imaginary number fields
with $t$ ramified finite primes and $r=\dim\mathrm{Cl}(U)[2]$,
the 2-class rank upstairs is at most $2(r+t)$. Indeed let $W$
be the characters of the upstairs ordinary class group into
$\mathbb F_2$. In the inflation--restriction sequence for the
absolute groups, invariant characters have a lifting obstruction of
dimension at most one, from $H^2(C_2,\mathbb F_2)$. For those that
lift, inertia of a downstairs lift vanishes away from the $t$ primes
and at each of them factors through the relative inertia of order two.
Hence the space of possible lifts has dimension at most $r+t$;
its restriction kernel has dimension one. It follows that
$\dim W^{C_2}\le r+t$. Since $(c'-1)^2=0$ on $W$ for the relative
involution $c'$, $\dim W\le2\dim W^{C_2}$.

Start with $D_j(i)=\mathbb Q(\zeta_{2^{j+2}})$, of odd class number by
(D2) over $\mathbb Q(i)$ with a unique totally ramified prime.
The primes $q,d$ split there into at most two and four primes,
respectively. Indeed $v_2(q^2-1)=3$, $v_2(d^2-1)=4$, and repeated
squaring gives the orders modulo $2^{j+2}$, including the two initial
layers directly. First adjoin $\sqrt{-q}$, then $\sqrt{-d}$;
the only possible ramification at each step is at its indicated odd
prime, as the quadratic discriminants are $-q,-d$. The two rank bounds
are $2(0+2)=4$ and $2(4+8)=24$. There are exactly two dyadic
places of $L_j$. By the multiplication-by-two sequence, a strict
class killed by two lifts to a quadratic character; at either dyadic
place its value in local cohomology lies in the boundary subspace
$A_h^{G_w}/2$, of dimension at most one. The lifts with both local
images zero factor through the ordinary class group. Thus the rank is
at most $24+2$, as asserted. In particular the opposite-sign
subgroup on either host has order at most $2^{26}$.

**Which pages and costs does the identity cover?** 
If $\psi$ has 2-power conductor $2^a$, then for $j+2\ge a$ its
field lies in $D_j(i)$; adjoining it to $E_j$ yields $E_j$ or
$L_j$. The exact sign identity applies in both cases. For
$P=E_j$ or $L_j$, $n=[P:\mathbb Q]$, $f=2^{j+2}qd$, the
already established critical estimate now bounds the *whole*
dyadic sum, for every integer $H\ge2$:

$$
\sum_{1\le h<H}\log|Z_h(P)|
                 \ll nH^2\log(2nfH).                              \tag{D3}
$$

Indeed the left side is at most the previously priced sum of critical
log orders over all primes. That calculation uses the totally real
special value for even $m=h+1$ and the abelian CM relative special
value for odd $m$; both include the 2-part. On the release's pages
$n\ll x^{2+8\varepsilon}$, $H\le x^{401}$, and
$\log(2f)\ll_{\varepsilon} x^{\varepsilon/5}\log^2(2x)$, so (D3)
is polynomial in $x$ at every eligible scale.
[Kolster in Rognes--Weibel (2000), Appendix A, Theorem A.1 and Corollary A.3](https://sites.math.rutgers.edu/~weibel/archive/papers-dir/RognesWeibel.pdf#page=45);
[Voight (2008), Propositions 1.2--1.3, including the abelian case](https://jvoight.github.io/articles/higherrel-062618.pdf#page=3);
[Burns et al. (2019), Theorem 2.3 and Corollary 2.6](https://arxiv.org/pdf/1909.09091#page=6).

**An odd-conductor subfamily.** 
Let $U$ be a totally real abelian field of odd degree with odd ordinary
class number. Suppose $2,q,d$ are unramified and inert in $U$.
Then (D1) and (D3) also hold on $UE_j$ and $UL_j$, the latter
estimate with conductor multiple $f\,\mathrm{cond}(U)$.
Indeed $U(\sqrt{qd})/U$ ramifies at exactly two finite primes and
nowhere real. The residue degree at $q$ is odd, so $-1$ remains
a nonsquare there. The unit norm index in (D2) is divisible by two;
the ambiguous class number and the ordinary class number are odd.
The dyadic place remains unique: the quadratic unramified dyadic
extension stays quadratic after an unramified base change of odd degree.
Successively adjoining $D_j$ and then $\sqrt q$ gives odd ordinary
class number for $UF_j$, by the two ramification arguments above.
The finite-character proof now applies to $UL_j$. Passing from
$E_j,L_j$ to $UE_j,UL_j$ changes the global and local base
degrees by odd factors, leaving their 2-cyclotomic images unchanged.
The strict restriction remains injective.

For example, the real cubic field $U=\mathbb Q(\zeta_9)^+$ has
class number one; its discriminant $81$ gives Minkowski bound two,
and $2$ is inert. Both cubic targets of conductor nine are therefore
covered whenever $q,d\ne3$ and neither is $\pm1\bmod9$.
The source requires $d\equiv-1\bmod3$ on late pages, which permits
$d\equiv2,5\bmod9$. This assertion applies to eligible pairs with
the two additional residue conditions; it gives no count of such pairs.
[LMFDB, field 3.3.81.1 and its two nontrivial cubic characters](https://www.lmfdb.org/NumberField/3.3.81.1);
[Source congruences, including divisibility of $d+1$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L23-L34).

The proof gives a criterion for other fixed targets. Form the enlarged
CM tower $P_N=K_\psi L_N$. If $2^b$ kills the ordinary 2-class
groups of $P_N^+$ for all $N\ge j$, the same norm and cocycle
argument shows that $2^b(1+(-1)^h c)Z_h(P_j)=0$. In particular
the index of the critical subgroup is at most $2^{br}$, where $r$
is the 2-rank of $Z_h(P_j)$, by applying the operator and counting
its image. Restriction from $K_\psi E_j$ to $P_j$ adds at most a
factor two to this index: its global kernel is killed by two and is a
subquotient of cyclic coefficient invariants. Here $b=0$ was proved
for the specified family. For general fixed $\psi$, a uniform
estimate for real class exponents across the moving $q,d$ is an
additional condition. Ferrero--Washington gives $\mu=0$ for each
abelian cyclotomic tower and permits positive $\lambda$; Kida's
imaginary quadratic $\lambda$-formula also concerns a different
class group. The earlier general-character argument selects a favorable
window for the dyadic component. The simultaneous bounds at the
remaining coefficient primes still enter the original budget.
[Ferrero (1978), vanishing of the dyadic $\mu$-invariant](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0234/PPN235181684_0234.pdf#page=16);
[Kida (1979), imaginary quadratic cyclotomic invariants](https://www.jstage.jst.go.jp/article/tmj1949/31/1/31_1_91/_pdf/-char/en);
[Earlier selected-window calculation for arbitrary fixed targets](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3/host-dyadic.md).
