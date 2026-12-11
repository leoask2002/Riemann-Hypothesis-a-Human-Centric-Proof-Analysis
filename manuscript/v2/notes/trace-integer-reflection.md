# The two ramified coefficient primes

Write $D_j=\mathbb Q(\zeta_{2^{j+2}})^+$ and
$E=K_\psi D_j(\sqrt{-q},\sqrt{-d})$ for the field on a source page.
Here $q\equiv3\pmod8$, $d\equiv7\pmod {16}$, and $q\mid d+1$.
Fix $p\in\{q,d\}$. Use the original strict localization group
with coefficients $A_h=(\mathbb Q_p/\mathbb Z_p)(-h)$, and denote by
$N_h$ its subgroup on which complex conjugation acts by $(-1)^h$.
This is the sign left after the critical special-value estimate.
When $p\nmid\mathrm{cond}(\psi)$, set

$$
L_a=E(\mu_{p^a}),\quad R_a=L_a^+,\quad C_a=\mathrm{Cl}(R_a)/p^a,
 \qquad r=(p-1)/2 .
$$

Here $\mathrm{Cl}$ is the ordinary ideal class group. Write $S_a=\mathbb Z/p^a$.
Choose a generator $\delta$ of $\mathrm{Gal}(L_a/E)$, with
cyclotomic value $u\in S_a^\times$. It acts on $R_a$ by restriction.
[Original page, prime sizes, field and budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L10-L43);
[strict localization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L46-L76).

**One ordinary class quotient on the actual window.** 
Fix the window parameter $J\ge1$ and $\varepsilon>0$. On every
sufficiently late permissible window put $H=\lfloor x^{401}\rfloor$.
For both moving coefficient primes, at every $a\ge1$,

$$
\bigoplus_{1\le h<H} N_h[p^a]
 \simeq \mathrm{Hom}_{S_a}\bigl(C_a/P_a(\delta)C_a,S_a\bigr),
 \qquad P_a(T)=\prod_{1\le h<H}(T-u^{-h}).                     \tag{T1}
$$

Choosing a coefficient basis gives the displayed isomorphism of groups.
Indeed the smaller window parameter is $X^{1/J}$ and $x\le X$.
Both $\log p$ are eventually at least $X^{\varepsilon/(5J)}/2$,
so $p>2H+1$ uniformly. Both primes also exceed the fixed conductor.
Every required $h$ is then nonzero modulo $r$, and all are distinct.

To see why the ramified primes admit (T1), let $s$ be the other
auxiliary prime. The field $K_\psi D_j(\sqrt{-s})$ is unramified at
$p$. Adjoining $\sqrt{-p}$ supplies exactly the quadratic subfield
of $\mathbb Q(\mu_p)$. At every $v\mid p$, the completion is the
compositum of this ramified quadratic field with an unramified field.
Since the entire $p$-cyclotomic tower is locally totally ramified,
its local intersection with $E_v$ is precisely the quadratic field:
over that quadratic subfield the complementary extension in $E_v$
is unramified. This proves the global intersection too. Thus the global
and local cyclotomic images are the full squares subgroup of
$\mathbb Z_p^\times$, and each prime has full decomposition group in
$L_a/E$. Its tame subgroup has order $r$.

For any $r\nmid h$, the global and all local invariants of $A_h$
vanish. Multiplication by $p^a$ identifies the strict group killed by
$p^a$ with the finite-coefficient strict group for $V=A_h[p^a]$.
In the finite group $\mathrm{Gal}(L_a/E)$ some central tame element
acts on $V$ by a scalar whose difference from one is a unit. Its
action on group cohomology is the identity on cohomology when the
coefficient and conjugation actions are taken together. Since the
group is abelian, the unit difference forces its cohomology to vanish.
Global and local inflation--restriction therefore identify the strict
group with equivariant unramified characters over $L_a$ split above
$p$. The coefficients there are trivial. Every prime above $p$
is fixed by the tame subgroup, so every equivariant character to this
nontrivial tame line already vanishes on its ideal class. Thus ordinary
class groups suffice. On the noncritical sign the untwisted character
is invariant under $c$; norm and ideal extension identify the plus
part with the ordinary $p$-class group of $R_a$, since two is a unit.
Equivariance amounts to $f(\delta m)=u^{-h}f(m)$. This proves the
single-weight formula. The linear factors in (T1) have distinct roots
modulo $p$, so the Chinese remainder theorem, tensored with $C_a$
over $S_a[T]$, gives the assertion. This uses the earlier
product-polynomial construction at two ramified primes, at level $a$
instead of the general correction level $a+1$.
[Validire (2009), Section 3, split class modules and Schneider's comparison](https://www.numdam.org/article/JTNB_2009__21_2_439_0.pdf#page=8);
[Jaulent--Michel, Theorem 3, finite twists and logarithmic classes](https://arxiv.org/pdf/0801.0919#page=7);
[Earlier product quotient for exterior coefficient primes](odd-weight-quotient.md).

For a proposed allowance $B_p\ge0$ at this prime, set
$a=1+\lfloor B_p/\log p\rfloor$. Then the bound on the full sum
$\sum_{h<H,\,h\ge1}\log|N_h|\le B_p$ holds if and only if
$\log|C_a/P_a(\delta)C_a|\le B_p$. In fact a group with a cyclic
factor of order at least $p^a$ already costs $a\log p>B_p$ at that
depth. If the cut passes, every summand has been computed in full.
The field degree grows with $p^a$; a Minkowski bound for its entire
class number does not provide this estimate.

**What happens at the trivial tame character?** 
There is an exact answer for $p=q$ on the untwisted host
$E=D_j(\sqrt{-q},\sqrt{-d})$, now at every layer and every positive
weight without any size restriction. Put

$$
R=D_j\,\mathbb Q(\mu_q)^+(\sqrt{qd}),\qquad
 C=\mathrm{Cl}(R)[q^\infty],\qquad
 \Delta=\mathrm{Gal}(E(\mu_q)/E).
$$

The order of $\Delta$ is $r$, and $\omega$ denotes its
Teichm\"uller character. The $\omega^{-h}$-part $C_{\omega^{-h}}$
uses the action on ideal classes. For $1\le a\le1+v_q(h)$,

$$
N_h[q^a]\simeq
 \mathrm{Hom}\bigl(C_{\omega^{-h}},\mathbb Z/q^a\bigr).
                                                                    \tag{T2}
$$

In particular, $N_h=0$ for every positive $h$ if and only if
$q\nmid |\mathrm{Cl}(R)|$. If the selected component has exponent
$q^e$ and $v_q(h)\ge e$, (T2) at $a=e+1$ identifies the
*entire* group with its dual class-group component.

Here is the local step that includes the trivial residue. The prime
$q$ is inert in $D_j$, since $v_2(q^2-1)=3$ gives order $2^j$
in $(\mathbb Z/2^{j+2})^\times/\{\pm1\}$. It splits in
$\mathbb Q(\sqrt{-d})$ because $-d\equiv1\bmod q$. Thus $E$
has two places over $q$, exchanged by $c$. The local and global
invariants of $A_h$ are the same cyclic group $I$. Lift a strict
class killed by $q^a$ to finite coefficients and apply the integral
sign projector $(1+(-1)^hc)/2$. The two local restrictions are
boundaries from $(I/q^a I)^2$, with $c$ acting by signed interchange,
the sign on values being $(-1)^h$. On the noncritical sign such a
pair is diagonal. Subtract the corresponding global boundary. The lift
is now locally zero, and a global boundary which is locally zero is
itself zero, by equality of invariants. This proves exact finite
strict comparison on this sign for all residues.

The tame extension $E(\mu_q)/E$ has degree prime to $q$, so descent
of strict finite cohomology is exact by averaging. Over its top field
the cyclotomic image is $1+q\mathbb Z_q$; its $h$-th power
acts trivially modulo $q^a$ in the stated range. In the real field
$R$ there is just one prime $\mathfrak q$ above $q$. Indeed
$D_j$ is inert there, $\mathbb Q(\mu_q)^+$ is totally ramified
of odd degree $r$, and $\sqrt{qd}$ adds a ramified quadratic since
$qd$ has odd valuation after the first two factors. The principal
generator $(1-\zeta_q)(1-\zeta_q^{-1})$ of the real cyclotomic prime
generates $\mathfrak q^2$ in $R$. Inverting this prime therefore
does not change its $q$-class group. Norm and extension as above
give (T2), including the trivial tame component. The $r$ Teichm\"uller
components exhaust $C$, proving the criterion across a full period.

**Two fields with opposite answers.** 
Take $q=3$ and $d=23$ or $503$. Both pairs satisfy the original
prime congruences and $q\mid d+1$. Here $r=1$. At $j=0$ the
real fields are $\mathbb Q(\sqrt{69})$ and
$\mathbb Q(\sqrt{1509})$, of ordinary class numbers one and three.
At $j=1$, adjoining $\sqrt2$ gives the same 3-primary class groups:
the third quadratic subfields have discriminants $552,12072$ and
ordinary class number two in both cases. For a biquadratic extension,
the odd-primary class group is the sum of its three nontrivial character
components, each identified by norm and transfer with the corresponding
quadratic class group, since the rational class group is trivial.
Thus on the $d=23$ hosts at $j=0,1$, $N_h=0$ for *all*
weights. On the $d=503$ hosts at these layers, $N_h[3]$ has order
three at *every* weight, and $N_h\simeq\mathbb Z/3$ whenever
$3\mid h$, by (T2) at depth two. Indeed $N_h[3]\ne0$ for every
$j\ge0$ for this pair, since extension followed by norm multiplies
ideal classes at the base by $2^j$. For scale estimates, a fixed
$q=3$ is an example of the algebraic family; late windows require the
auxiliary primes to grow.
[LMFDB, discriminant 69](https://www.lmfdb.org/NumberField/2.2.69.1);
[LMFDB, discriminant 1509](https://www.lmfdb.org/NumberField/2.2.1509.1).

The four small calculations also have an integer replay. Enumerate
primitive integral triples $(A,B,C)$ of discriminant $D$ with
$0<B<\sqrt D$ and $|\sqrt D-2|A||<B$. Advance to
$(C,B',(B'^2-D)/(4C))$, where $B'$ is the largest integer below
$\sqrt D$ congruent to $-B\bmod 2|C|$. The numbers of reduced
triples and proper cycles, in the discriminant order above, are
$(8,2)$, $(32,6)$, $(16,4)$, and $(88,4)$. The cycle counts are narrow class
numbers. No norm $-1$ unit exists, by reduction at the ramified prime
3, so the ordinary class numbers are half those counts.
[Buchmann--Vollmer (2007), Chapter 6, reduction of indefinite forms](https://doi.org/10.1007/978-3-540-46368-9).

Finally, $R/\mathbb Q(\mu_q)^+$ has 2-power degree, so the ordinary
$q$-class group of the latter field injects into $C$. A zero answer
for the complete tame period would therefore include the corresponding
Kummer--Vandiver assertion and would also have to control the new
classes exemplified by $d=503$. Herbrand--Ribet detects irregular
Bernoulli indices on the *odd* cyclotomic class components. The
ordinary real field in (T2) is a plus component. The original late
cutoff samples only the indicated $H-1<r$ tame residues, and its
budget allows nonzero groups. Neither blanket vanishing nor a proof of
Vandiver follows from that budget. An effective upper bound for (T1)
at the required depths remains open here.
[Ribet (1976), theorem on the odd cyclotomic components](https://math.berkeley.edu/~ribet/Articles/invent_34.pdf);
[Hart--Harvey--Ong (2016), Kummer--Vandiver verification for primes below $2^{31}$](https://arxiv.org/abs/1605.02398).
