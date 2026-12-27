# Testing the missing sign with higher circular units

Let $E$ be the abelian CM field on a prescribed arithmetic page, $p$ an
odd coefficient prime, and $m=h+1\ge2$. Put

$$
T_E(m)=H^2(\mathcal O_E[1/p],\mathbb Z_p(m)),\qquad
  A_E(m)=T_E(m)^{c=(-1)^{m-1}},
$$

where $c$ denotes complex conjugation including its action on the twist.
The integral comparison identifies $T_E(m)$ with the $p$-part of
$K_{2m-2}(\mathcal O_E)$. By global duality the strict group is dual to
the kernel of localization in $T_E(m)$. Taking a sign is exact at odd
$p$, and the dual of a sign has the same sign. Thus $|A_E(m)|$ bounds
the strict summand left after the critical special-value estimate. The
earlier all-prime comparison prices the other sign even at 2.
[Page field and simultaneous weights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L10-L47);
[Kolster--Movahhedi, strict localization sequence](https://www.numdam.org/article/AIF_2000__50_1_35_0.pdf#page=4);
[Burns et al., (2.2) and Remark 2.5(iii)](https://arxiv.org/pdf/1909.09091#page=6).

**Moving both parities to one totally real computation.** 
Set $L=E(\mu_p)$, $F=L^+$. For any $a\ge1$, odd $r\ge3$ and
$m\ge2$ with $m\equiv r\pmod {p^{a-1}}$, there is an injection
of finite groups

$$
A_E(m)/p^a \ \hookrightarrow\
        H^2(\mathcal O_F[1/p],\mathbb Z_p(r))/p^a .                \tag{R1}
$$

The isomorphisms of coefficient lines in this assertion require a choice
of generator. The order bound is independent of that choice.

Indeed $[L:E]\mid p-1$, and $L=F(\mu_p)$ since $L/F$ is quadratic
and $\mu_p$ is nonreal. Both extensions are unramified away from $p$
at finite places. On the integer rings with $p$ inverted the first is
therefore a finite \'etale cover of degree prime to $p$; restriction
is split injective. On $G_L$ the cyclotomic image lies in
$1+p\mathbb Z_p$. Its $(r-m)$-th power is trivial modulo $p^a$,
so a choice of basis identifies the coefficient systems
$\mathbb Z/p^a(m)$ and $\mathbb Z/p^a(r)$ over $L$. Under this
identification the two actions of $c$ differ by $(-1)^{r-m}$.
The indicated eigenspace at $m$ becomes the invariant one at $r$,
since $(-1)^{m-1+r-m}=1$. Quadratic descent identifies those
invariants with cohomology over $F$.
Here reduction of integral $H^2$ modulo $p^a$ gives the full
finite-coefficient $H^2$: the $p$-cohomological dimension of the
relevant $S$-ramified Galois groups is at most two, and the finite
cohomology groups satisfy the Mittag--Leffler condition. This proves
(R1), allowing $p$ to divide $[E:\mathbb Q]$.
[Huber--Kings, Theorem 1.4.1 and the global cohomology used there](https://arxiv.org/pdf/math/0101071#page=13);
[Neukirch--Schmidt--Wingberg, *Cohomology of Number Fields*, Prop. 8.3.18](https://doi.org/10.1007/978-3-540-37889-1).

**An upper bound from a finite matrix.** 
Fix an odd $r\ge3$ and put $d=[F:\mathbb Q]$. Let
$\Lambda=H^1(\mathcal O_F[1/p],\mathbb Z_p(r))$ and let
$C_F(r)\subset\Lambda$ be the group of higher circular units,
including those from lower conductors. The module $\Lambda$ is free
of $\mathbb Z_p$-rank $d$, and

$$
|H^2(\mathcal O_F[1/p],\mathbb Z_p(r))|
                    =[\Lambda:C_F(r)].                            \tag{R2}
$$

These statements use the total index over the real abelian field. No
integral decomposition by individual Dirichlet characters is needed.
[Beliaeva--Belliard, Lemma 1.1 and Prop. 3.2](https://arxiv.org/pdf/0912.0819#page=4);
[Def. 2.4 and Thm. 2.5, after Kolster--Nguyen Quang Do--Fleckinger](https://arxiv.org/pdf/0912.0819#page=7).

Choose $d$ circular classes $z_j$, allowing Galois conjugates.
At computational depth $u$, evaluate them using $d$ finite-field
coordinates from one or more split auxiliary primes. One can choose
$\ell\equiv1\bmod f_0p^u$ with $u\ge v_p(\mathrm{cond}(F))$,
where $f_0$ is the prime-to-$p$ part of that conductor. A coordinate
of the reduction map, after choosing local generators, is a homomorphism
$\Lambda\to\mathbb Z/p^u$. Let $M$ be the resulting $d\times d$
matrix of evaluations. The entries of its circular columns are computed
by modular powers, products and discrete logarithms.
[Beliaeva--Belliard, (11)--(12)](https://arxiv.org/pdf/0912.0819#page=13);
[Props. 7.2--7.3 and Thm. 7.4](https://arxiv.org/pdf/0912.0819#page=20).

If $\det M$ has valuation $b<u$, then

$$
\boxed{\quad |A_E(m)|\le p^b\quad
      \text{for every }m\ge2\text{ with }m\equiv r\bmod p^b .\quad} \tag{R3}
$$

To see the direction, choose a basis of $\Lambda$, write $X$ for
the integral matrix of the $z_j$, and lift the matrix of the evaluations
on this basis to $Y$ over $\mathbb Z_p$. As $M\equiv YX\bmod p^u$,

$$
v_p(\det X)\le v_p(\det Y)+v_p(\det X)=b .
$$

Thus $[\Lambda:C_F(r)]\le[\Lambda:\sum\mathbb Z_p z_j]\le p^b$.
Use (R1) with $a=b+1$. A finite abelian $p$-group containing an
element of order at least $p^a$ has quotient modulo $p^a$ of order
at least $p^a$, by its invariant factors. The bound $p^b<p^a$
therefore controls its full order. This last step explains why the
conclusion includes arbitrary primary depth. The class of tested $m$
contains both even and odd integers. A unit determinant covers all weights.

For a given page one can keep a finite table of such triples $(p,r,b)$.
For each weight covered at $p$, its noncritical cost is bounded by the
least $b\log p$ among the matching rows. One row covers at most
$\lceil(H-1)/p^b\rceil$ of the $H-1$ weights $2\le m\le H$.
Its total charge on that row's covered set is at most
$\lceil(H-1)/p^b\rceil\, b\log p$. Coverage refers to the same $E$
in every match.

**Existence of a certificate for each fixed odd prime and weight.** 
Let $p^s=|A_L(m)|$ for $L=E(\mu_p)$, and choose odd $r\ge3$
congruent to $m\bmod p^s$. Applying the proof of (R1) over $L$
itself gives an isomorphism at depth $s+1$. Hence
$|H^2(\mathcal O_F[1/p],\mathbb Z_p(r))|=p^s$, by the same
invariant-factor argument. We show that a finite matrix as in (R3)
can attain $b=s$. Take $u>\max(s,v_p(\mathrm{cond}(F)))$.
Every nonzero element of $\Lambda/p^u$ is detected by at least
one reduction at a rational prime completely split in
$D=\mathbb Q(\mu_{f_0p^u})$. Indeed the element injects into
finite-coefficient $H^1$, then restricts injectively to $D$:
in inflation--restriction the kernel lies in
$H^1(\mathrm{Gal}(D/F),\mathbb Z/p^u(r))=0$. Central complex
conjugation acts on the coefficient line by $-1$ since $r$ is
odd, and its inner action on group cohomology is the identity.
Over $D$ the coefficient action is trivial. A nonzero class gives a
nonzero homomorphism to the finite coefficient line. Apply Chebotarev
to the normal closure over $\mathbb Q$ of its kernel field, choosing
a Frobenius element acting trivially on $D$ and nontrivially under
that homomorphism. At a place above the resulting rational prime its
reduction is nonzero. This is the split-prime detection argument of
[Beliaeva--Belliard, §5](https://arxiv.org/pdf/0912.0819#page=14).

Finitely many coordinates jointly detect the finite module
$\Lambda/p^u$. Their matrix on a basis has full column rank
modulo $p$: a primitive vector sent into $p$ times the target
would, after multiplication by $p^{u-1}$, give a nonzero kernel
element. Select $d$ rows with unit determinant. Among a set of
circular generators and their conjugates, select $d$ columns whose
determinant on $\Lambda$ has valuation $s$. Such a minor exists
by the elementary divisor theorem and (R2). These rows and columns
give the claimed certificate. Enumeration of odd $r$, depths, split
primes and minors therefore terminates at each fixed $(E,p,m)$
when a tested minor satisfies (R3) for that $m$. This existence
argument supplies no estimate on $s$, on the auxiliary primes, or
on how many coefficient primes must be tested across a moving page.

**A matrix of half the original field degree.** 
For $p\nmid [E:\mathbb Q]$ one can remove the cost of enlargement to
$L$ altogether. Write $\Delta=\mathrm{Gal}(L/E)$, $d_0=|\Delta|$,
and $\omega:\Delta\hookrightarrow\mathbb Z_p^\times$ for the
Teichm\"uller lift of its action on $\mu_p$. Restriction embeds
$\Delta$ into $\mathrm{Gal}(F/\mathbb Q)$ since $c$ acts
nontrivially on $E$. For $j\bmod d_0$ let $e_j$ be the
integral projector onto $\omega^j$ for this subgroup. At the
finite-coefficient comparison in (R1), the action of each
$\delta\in\Delta$ is multiplied by $\omega(\delta)^{r-m}$:
the principal-unit part of any lift's cyclotomic character disappears
modulo $p^a$ on taking the $(r-m)$-th power. Finite \'etale
descent to $E$ therefore identifies $A_E(m)/p^a$ exactly with
$e_{r-m} H^2(\mathcal O_F[1/p],\mathbb Z_p(r))/p^a$.

Here $p\nmid [F:\mathbb Q]$, so the characterwise index identity
in the [remark after
Beliaeva--Belliard, Thm. 2.5](https://arxiv.org/pdf/0912.0819#page=8) applies. Summing over the
$p$-adic character orbits restricting to $\omega^j$ gives
$|e_j H^2|=[e_j\Lambda:e_jC_F(r)]$.
The full rational $H^1$ is the regular representation by their
Prop. 3.2. Consequently $e_j\Lambda$ has rank
$[F:\mathbb Q]/d_0=[E:\mathbb Q]/2$, independent of $p$.
Use columns $e_jz$ and restrict the evaluation rows to this summand.
A minor of valuation $b<u$ now bounds $|A_E(m)|\le p^b$ whenever
$m\equiv r\bmod p^b$ and $m\equiv r-j\bmod d_0$.
The preceding existence proof, applied to this summand with
$s=\log_p|A_E(m)|$ and $j=r-m\bmod d_0$, yields an attainable
certificate with $b=s$ at each fixed input. Since the page extensions
of the fixed target field $k$ have power-of-two degree, this
smaller matrix is available at every odd $p\nmid[k:\mathbb Q]$.
The full-lattice bound (R3) still applies to odd divisors of that degree.

**A conductor-five calculation.** 
Let $k=\mathbb Q(\zeta_5)$, the field cut out by a primitive quartic
character of conductor five, and take $p=5$.
In (R1) with $E=k$ the real field is $F=\mathbb Q(\sqrt5)$.
At $r=3,\ u=1,\ \ell=11$ choose the primitive root $2\bmod11$
and let $\xi=2^2=4\bmod11$. The subgroup for the norm
$\mathbb Q(\zeta_5)/F$ is $\{1,4\}$; use lifts $t=1,2$ for
the two embeddings below. The two coordinates of the top circular class,
up to the choice of the one-dimensional twist bases, are

$$
u_t=\prod_{i\in\{1,4\}}(1-\xi^{ti})^{\,i^2}\pmod {11},
 \qquad (u_1,u_2)=(6,10).
$$

Indeed $2^9=6$ and $2^5=10\bmod11$, so the additive coordinate
vector modulo fifth powers is $(4,0)$ in $\mathbb F_5^2$.
The nontrivial conjugation of $F/\mathbb Q$ exchanges the two primes
over 11 and gives isomorphisms on their residue lines. Its column has
support on the other coordinate. The determinant is a unit. Thus
$A_k(m)=0$ for every $m\ge2$. On each page for this quartic target
$[E:k]$ is a power of two; the noncritical strict classes inherited
from $k$ consequently contribute zero at 5 in every weight. The
calculation does not price the new classes over $E$.
One can check this example without circular units. The Minkowski bound
$(4!/4^4)(4/\pi)^2\sqrt{125}<2$ gives class number one for $k$.
Its unique prime over 5 and its complex archimedean places give
$\mathrm{Br}(\mathcal O_k[1/5])[5]=0$ by reciprocity for the
Brauer group. The Kummer sequence then gives
$H^2(\mathcal O_k[1/5],\mu_5)=0$. All twists modulo 5 are
isomorphic over $k$, so in this field even the full $T_k(m)$
vanishes for every $m\ge2$.

**What the historical identities determine.** 
Huber--Kings identify Soul\'e's cyclotomic element as a generator of
the *determinant of the cohomology complex* in the appropriate
Iwasawa parity. Its specialization carries the finite $H^2$ factor.
An archimedean determinant of circular elements alone gives
$\mathrm{covol}(C)=[\Lambda:C]\,\mathrm{covol}(\Lambda)$.
It bounds the full regulator from above, whereas an upper bound on
the torsion order from the leading zeta value needs a lower bound
on that regulator. Finite-field determinants in (R3) bound the index
in the required direction. The cited finite-field existence theorem
works character by character; its statement supplies neither a common
small auxiliary prime nor a valuation $b$ at the cost of the moving
window. The dyadic integral comparison remains the one in the earlier
regulator chapter. A uniform set of affordable rows for the residual
opposite-sign groups across fields, weights and coefficient primes,
or the corresponding lower bounds for integral regulators, is still
required for G08/G14.
[Huber--Kings, Soul\'e norm relations, Lemma 3.1.5](https://arxiv.org/pdf/math/0101071#page=22);
[Thm. 4.4.1](https://arxiv.org/pdf/math/0101071#page=36);
[Beliaeva--Belliard, Thm. 5.2](https://arxiv.org/pdf/0912.0819#page=14);
[Burns et al., Cor. 2.6, including dyadic normalization](https://arxiv.org/pdf/1909.09091#page=7).
