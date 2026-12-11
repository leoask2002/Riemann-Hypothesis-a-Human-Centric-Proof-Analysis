# A uniform exceptional-weight count from Bernoulli moments

Let $E/\mathbb Q$ be abelian of degree $n$ and conductor dividing $f$. For an
odd prime $p\nmid nf$ and $h\ge1$, set $A_h=(\mathbb Q_p/\mathbb Z_p)(-h)$.
Write $Z_{p,h}(E)$ for the classes in $H^1(G_{E,S_p},A_h)$ unramified
outside $p,\infty$ and restricting to zero at every place above $p$.
Put $N_h=Z_{p,h}(E)^{c=(-1)^h}$, where $c$ acts on the cohomology
with its indicated coefficients. We bound this complementary sign at
every depth while both $E$ and $p$ vary.

**Theorem L1.** 
For $H,P\ge2$ there is a set $D\subset[1,H]\cap\mathbb Z$, common to
all odd $p\le P$ prime to $nf$, with

$$
|D|\ll\sum_{\substack{p\le P\\p\text{ odd},\,p\nmid nf}}
   \frac{np\log(2fp)}{\log p}
 \ll nP^2\log(2fP).                                                \tag{L1}
$$

For $h\notin D$, $1\le h\le H$, put $L_p=\log(2fp)$ and
$B_p=Cnp L_p/\log p$ with an absolute constant $C$. Then

$$
\begin{split}
 \log|N_h|\ \ll\ {}& n\log(2pH)\\[-2pt]
 &+npL_p\{v_p(\varphi(f))+B_p(1+\log(2H)/\log p)\}.
\end{split}                                                       \tag{L2}
$$

The count bounds the weights omitted in an upper estimate. Coincidence
with a zero of the selected annihilator gives no lower bound on the group.

**Strict classes and the sign.** 
Let $g\le n$ count the $p$-places of $E$. The finite-coefficient
strict group $U_a$ for $A_h[p^a]$ injects into $Z_{p,h}(E)[p^a]$.
The quotient has order at most $p^{(g-1)b_h}$, where
$b_h=\mathbf1_{p-1\mid h}(1+v_p(h))$.
Indeed global and local cyclotomic images are all of $\mathbb Z_p^\times$
since $E$ is unramified at $p$. Their invariants in $A_h$ are the
same subgroup $I$ of order $p^{b_h}$. Localizing finite lifts gives
an injection of the quotient into $(I/p^a I)^g/\operatorname{diag}(I/p^a I)$.

Put $K=E(\mu_{p^a})$. Restriction sends $U_a$ injectively to the
unramified additive characters on $K$ split above $p$. The kernel
inflates from $\operatorname{Gal}(K/E)$, which is also the entire local
decomposition group at every $p$-place, and local inflation is injective.
Use an unramified coefficient DVR $\mathcal O/\mathbb Z_p$ splitting
$\operatorname{Gal}(E/\mathbb Q)$. For a character $\chi$ of this group
of parity $\chi(-1)=(-1)^h$, identify the additive target with
$\mu_{p^a}$. An element $u$ of $\operatorname{Gal}(K/E)$ then acts
on the Kummer class by $u^{1+h}$: the additive equivariance gives
$u^{-h}$ on the argument, and the action on roots of unity supplies
one additional cyclotomic power on the target. The other Galois factor
acts by $\chi$. Total conjugation acts by
$\chi(-1)(-1)^{1+h}=-1$.

For a representing radical $\alpha$, unramifiedness gives
$(\alpha)=J^{p^a}$. The ideal-class map has unit kernel before the
local conditions. Every minus unit class is represented by a root of
unity, since $u/\bar u$ has absolute value one at every embedding,
and two is invertible. At a $p$-place of $K$ the $p$-power roots
are exactly $\mu_{p^a}$, since the base is unramified and the next
cyclotomic level has ramification degree $p$. Local splitting forces
the radical to be a $p^a$-th power there, killing this kernel. All maps
of finite modules retain their injections after flat scalar extension.
This proves the required access to an *odd ideal component*;
no plus-class annihilation or ordinary Iwasawa characteristic ideal has
been assumed. Compare [Gras (1998), Kummer reflection with splitting conditions](https://www.numdam.org/item/JTNB_1998__10_2_399_0/), and the
[finite-coefficient reflection calculation, Sections 2--4](reflected-prime.md).

Let $d\mid f$ be the primitive conductor of $\chi$. Descend to
$E_\chi(\mu_{p^a})$, with $E_\chi=E^{\ker\chi}$, by the norm:
extension after norm acts by $|\ker\chi|$, a unit at $p$.
Extend the descended class to $\mathbb Q(\mu_{dp^a})$. Its norm back
is multiplication by an integer dividing $\varphi(d)$. Thus an
annihilator evaluated after extension kills the original image after
multiplication by that degree, even if $p\mid\varphi(d)$.
Choose $k=1+dp$, $m=dp^a$, and $\omega=\chi^{-1}$. The integral
Stickelberger element $(k-\sigma_k)\theta_m$ has coefficient
$\lfloor ku/m\rfloor$ at $\sigma_u^{-1}$. On the extended ideal it acts by

$$
s_a=\sum_{1\le u<m,\ (u,m)=1}
        \left\lfloor ku/m\right\rfloor\,\omega(u)\,u^{-1-h}
                        \pmod {p^a}.                              \tag{L3}
$$

This uses the classical integral annihilation theorem for the full
cyclotomic class group.
[Sharifi, Theorem 4.5.6 and its Stickelberger ideal](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch04.html);
[Washington (1997), Theorem 6.10](https://doi.org/10.1007/978-1-4612-1934-7).

**An integral series on each weight progression.** 
For the residue class $u\bmod m$, subtract $(k-1)/2$ from its
floor coefficient to get $c_{a,u}$. The sum of these coefficients
over its $p$ lifts is exactly $c_{a,u}$, since their uncorrected sum
is $\lfloor ku/m\rfloor+(k-1)(p-1)/2$.
The coefficients therefore give a bounded measure $\nu$ on
$(\mathbb Z/d)^\times\times\mathbb Z_p^\times$. The subtracted
constant vanishes in (L3) modulo $p^a$ by pairing $u,-u$.
For $2\le j\le p$ with $\chi(-1)=(-1)^j$, put

$$
F_{\chi,j}(T)=\int \omega(u)u^{j-1}
    (1+T)^{-\log(u^{p-1})/\log(1+p)}\,d\nu(u)\ \in\mathcal O[[T]].
$$

Here $\omega$ uses the first coordinate and the powers use the second.
The exponent is in $\mathbb Z_p$, so all binomial coefficients are
integral. For $h=-j+(p-1)z$ this series evaluated at $T=(1+p)^z-1$
reduces to (L3) at every level. The $p-1$ choices of $j$ represent
all weight progressions. Historical interpolation of these special values
goes back to [Kubota and Leopoldt (1964), pp. 328--339](https://doi.org/10.1515/crll.1964.214-215.328).

The value at $T=0$ has an algebraic formula with the smoothing factor
and the omitted Euler factor both retained:

$$
F_{\chi,j}(0)=
 \frac{k^j-\omega(k)^{-1}}{j k^{j-1}}
       (1-\omega(p)p^{j-1}) B_{j,\omega},\quad
 B_{j,\omega}=d^{j-1}\sum_{b=1}^{d}\omega(b)B_j(b/d).             \tag{L4}
$$

To verify it, multiply the least positive representatives $u\bmod m$
by $k$ and write $[ku]_m=ku-m\lfloor ku/m\rfloor$.
In $\sum\omega(u)[ku]_m^j$ this permutation contributes
$\omega(k)^{-1}\sum\omega(u)u^j$. Expand the power, divide by $m$
and let $a$ tend to infinity $p$-adically. Terms of binomial degree
at least two vanish. The constant removed in defining $\nu$ has
zero limit against the odd function $\omega(u)u^{j-1}$.
Without removing multiples of $p$, the normalized power sum tends to
$B_{j,\omega}$ by summing $j$-th powers in each progression modulo $d$
with the Bernoulli polynomial identity. Deleting those multiples
introduces exactly $1-\omega(p)p^{j-1}$. The matching parity and
$j\ge2$ give $B_{j,\omega}\ne0$ by the primitive functional equation
and the Euler product at $j$, also for the trivial character.
Both other factors are nonzero.
[Dirichlet Euler product and functional equation,
equations 25.15.2 and 25.15.5](https://dlmf.nist.gov/25.15).

As a numerical check, at $d=1,p=5,j=4,k=6$ the value is
$(6^4-1)(1-5^3)(-1/30)/(4\cdot6^3)=8029/1296$.
Its residues modulo $5,25,125$ are $4,24,74$, respectively.
They can be obtained without Bernoulli numbers by summing
$\lfloor6u/5^a\rfloor u^3$ over the units below $5^a$.

**Costs on the progression of trivial tame inertia.** 
Let $A_{\chi,j}=v_p(F_{\chi,j}(0))$. It is a nonnegative integer.
Multiplication of (L4) by $j k^{j-1}d(j+1)!$ makes it an algebraic
integer: the single $d$ clears the possible $d^{-1}$ in the
Bernoulli polynomial, and von Staudt--Clausen clears all Bernoulli
denominators with $(j+1)!$. Under every embedding the positive part
of the logarithm of its absolute value is $O(j\log(2fp))$.
Indeed $j\le p$, $k\le2fp$, and $|B_j(t)|\ll j!$ on $[0,1]$
by the Fourier series. Take norms over each conjugacy orbit of characters.
The sum of the valuations over *all* conjugates at the fixed
$p$-adic embedding equals the valuation of the norm. The denominators
were cleared by an integer, so this bounds the sum of the original
nonnegative valuations. There are at most $n$ characters at each $j$.
Consequently, for every fixed $2\le j\le p$,

$$
\sum_{\chi(-1)=(-1)^j} A_{\chi,j}
       \ll nj\log(2fp)/\log p.                                    \tag{L5}
$$

[Bernoulli polynomial Fourier series](https://dlmf.nist.gov/24.8);
[von Staudt--Clausen denominator formula](https://dlmf.nist.gov/24.10).

In the restricted power series $F_{\chi,j}(pV)$, the coefficient of
$V^i$ has valuation at least $i$. The minimum coefficient valuation
$\mu$ is at most $A_{\chi,j}$, and the largest index attaining it is
$l\le\mu$. One-variable Weierstrass preparation factors the series
as $p^\mu$ times a unit of absolute value one throughout the closed
unit disk and a monic degree-$l$ polynomial with integral roots in a
splitting field.
[Bosch, G\"untzer and Remmert
(1984), Section 5.2, strictly convergent power series](https://link.springer.com/book/9783540125464).
For each root remove one weight from the finite progression up to $H$
whose $v_h=((1+p)^z-1)/p$ is closest to that root, skipping empty
progressions. For different weights on a progression,
$v_p(v_h-v_{h'})=v_p(z-z')\le\log(2H)/\log p$.
The ultrametric inequality now gives at every remaining weight

$$
v_p\big(F_{\chi,j}(pv_h)\big)
      \le A_{\chi,j}\{1+\log(2H)/\log p\}.                         \tag{L6}
$$

In particular, for $p-1\mid h$ choose $j=p-1$. The number of
omitted indices for this entire progression, summing over all even
$\chi$, is $O(npL_p/\log p)$. This progression is precisely the
one for which the weight-zero descent below has a local correction.

Finally the sum of the residual $\mathcal O$-dimensions of the
components of $N_h[p]\otimes\mathcal O$, times $\log p$, is
$O(np\log(2fp))$. At depth one the injection to unramified
characters bounds the finite strict contribution by the class number
of $E(\mu_p)$. Its degree is at most $np$, and its discriminant
is at most $(fp)^{np}$ by the conductor--discriminant formula.
For any number field of degree $L$ and discriminant $D_0$, Minkowski
represents each ideal class by an ideal of norm $\le\sqrt{|D_0|}$.
The count of those ideals is $\le |D_0|\zeta(2)^L$ by the Euler
product at 2. The local discrepancy at depth one costs at most $n\log p$.
At any finite depth each component of $U_a$ has generator rank at
most the corresponding residual dimension since it embeds in
$N_h[p^a]$ on this sign. Its exponent valuation is bounded by (L6)
plus $v_p\varphi(f)$, by (L3) and norm after extension. Add lengths
over the integral idempotents, restore the single local discrepancy,
and take the union over $a$. This proves (L2) for $p-1\mid h$.
Using every $j$ in (L5) would give a self-contained exceptional
count $O(np^2 L_p/\log p)$ per prime across all progressions.

**The remaining progressions require only one class group.** 
Here we use the weight-zero calculation (M2) in the companion section
*Moving characters and the class group at weight zero*. Let
$F=E(\mu_p)$, and let $X$ be the split unramified Iwasawa module
over $F_\infty=E(\mu_{p^\infty})$. Write $T=\gamma-1$, with
$\kappa(\gamma)=1+p$. Over $F_\infty$ the coefficient line is trivial.
For $h>0$, the global and the local inflation errors vanish because
$(1+p)^{-h}-1$ acts surjectively on the divisible coefficient group.
Thus restriction bounds the strict lengths by the lengths of the
components of $X/(T-s_h)X$, $s_h=(1+p)^{-h}-1$, with tame
inertia character $\omega_p^{-h}$ on the module, where $\omega_p$
is the Teichm\"uller character. This applies to all components over $E$:
after splitting $\operatorname{Gal}(E/\mathbb Q)$ one sums their
lengths. Each component $\beta$ of $\operatorname{Gal}(F/\mathbb Q)$
specifies exactly one weight progression by restriction to inertia.
If $p-1\nmid h$, that restriction is nontrivial, including when its
order is two.

At $T=0$ (M2) identifies $X_\beta/TX_\beta$ with the corresponding
component of the $p$-primary ideal class group of $\mathcal O_F[1/p]$.
Indeed inertia acts trivially on both the global and the $p$-local
untwisted cyclotomic inflation errors, so the nontrivial projector kills
them. A full-size presentation minor of $X_\beta$ specializes at zero
with valuation equal to this class-group length $l_\beta$. Apply
the same restricted-disk factorization and closest-weight removal
to this minor at $s_h/p$: at most $l_\beta$ weights are omitted,
and at the others the specialized length is at most
$l_\beta(1+\log(2H)/\log p)$. This bounds the entire module including
finite submodules. Since $\sum_\beta l_\beta\le
\log_p|\operatorname{Cl}(F)[p^\infty]|\ll npL_p/\log p$ by
the preceding Minkowski estimate, it yields (L2) also here, and
summing these omissions together with the $j=p-1$ omissions proves
(L1). All these arguments hold at $p=3$ as well.
[Validire (2009), Section 3, strict kernels and cyclotomic descent](https://www.numdam.org/article/JTNB_2009__21_2_439_0.pdf#page=8).

**On the actual moving field.** 
The source selects $E=K_\psi D_j(\sqrt{-q},\sqrt{-d})$ and
$H=\lfloor x^{401}\rfloor$, with $n\ll_\psi x^{2+8\varepsilon}$ and
$\log(2f)\ll_{\psi,\varepsilon}x^{\varepsilon/5}\log^2(2x)$.
Choose $P=x^\theta$, $0<\varepsilon<1/52$. On *each* such
field the set (L1) has size
$O_{\psi,\varepsilon,\theta}
(x^{2+2\theta+(41/5)\varepsilon}\log^2(2x))$.
It has at most $x^{203}$ elements at $\theta=100$ for large $x$.
Even $\theta=199$ gives a power saving relative to $H$.
Outside it, summing (L2) over all $h\le H$ and $p\le P$ coprime
to $2nf$ costs only a polynomial in $x$. The opposite sign over
all primes and weights already costs $O(n(H+1)^2\log(2fn(H+1)))$.
Thus the full strict contribution on the indicated slots is
$o(\exp(x^\varepsilon/2)/x^C)$ for every fixed $C$.
In the source quantifiers the outer scale is $X$, the starting scale
is $X^{1/J}$ for fixed $J$, and $x\le X$. The lower bound
$\log q\ge\tfrac12(X^{1/J})^{\varepsilon/5}$ and $q\mid d+1$
put both auxiliary primes above $x^\theta$ eventually for fixed $\theta$.
Since $D_j$
is a 2-extension, only primes dividing $2M[K_\psi:\mathbb Q]$ need
be excluded in this range, with $M$ the conductor of $\psi$.
The exceptional set depends on the field and the cutoff. The discarded
weights, larger coefficient primes and any remaining fixed exclusions
still need a simultaneous estimate for G08/G14.
[Released moving fields and quantifiers](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L10-L47);
[critical-sign estimate, equation (1)](real-character-torsion.md).

**Corollary L2 (a growing cutoff at every permitted weight).** 
Fix a primitive target $\psi$ of odd conductor $M$,
$0<\varepsilon<1/52$, $A\ge1$, and let $p_K$ specify its source
comparison field $K=\mathbb Q(\sqrt{-p_K})$. At arbitrarily large
$Y$, one eligible pair on $[Y,Y^A]$ satisfies the full marked
inequality over this $K$, simultaneously for all admitted
$\lambda=\psi^b\nu_2^u$, $u=0,1$, where $\nu_2$ cuts out $\sqrt2$;
all eligible Case I primes

$$
5\le p\le c\sqrt{(\log\log Y)(\log\log\log Y)},\qquad
       p\nmid M p_K\operatorname{ord}\psi;
$$

and all $1\le h\le Y^{401A}$ with the required parity and $p-1\nmid2h$.
The positive $c$ depends only on the fixed data. For even $M$ the
same holds for any fixed subfamily admitting a single unit
$a\bmod\operatorname{lcm}(8,M,p_K)$ with $a\equiv3\bmod8$
and $\delta_{-p_K}(a)\lambda^2(a)=1$ for all its members.
At $M=301$ the designated field is $\mathbb Q(\sqrt{-11})$;
both inherited cubic orientations and their fixed $\sqrt2$ twists
are included at every eligible $p\notin\{2,3,7,11,13,43\}$.

Use the fixed CM field $E_0=K_\psi(\sqrt2,i)$. Its degree divides
$4\operatorname{ord}\psi$ and only primes dividing $2M$ can ramify.
Restriction of each marked target's
strict group is injective at the stated primes and untwists the finite
character there. Extra local conditions can only decrease length. Use
the previously constructed witnesses with capacity at least
$\exp(Y^{\varepsilon/20})/p$ per separating mark at every such
$p\le Y^{\varepsilon/20}$. The original-level construction and the
single residue condition for simultaneous auxiliary prime selection are in
[the fixed-character proof at odd and even conductors](trace-integer-general.md), extending
[the marked amplification, (10) and Corollaries 8--9](trace-integer-amplification.md).

Starting at $Y_0$, put $L=\log\log Y_0$, $P_0=\sqrt{L\log L}$,
$\eta=\varepsilon/100$, and choose a fixed $D_0>401A/\eta$.
Let $R$ be the ceiling of the right side of (L1) for $E_0,P_0$,
with its absolute constant. Define $Y_i=Y_0^{D_0^i}$ for $0\le i\le R$,
and apply (L1) once at $W_*=\lfloor Y_R^{401A}\rfloor$.
One of the $R+1$ disjoint intervals $(Y_i^\eta,Y_i^{401A}]$ contains
no omitted index. For fixed $E_0$ each summand in the first bound of
(L1) is $O_{E_0}(p)$. Chebyshev's bound gives
$\sum_{p\le P_0}p\ll P_0^2/\log(2P_0)$, hence $R=O_{E_0}(L)$
when the first bound is used. It follows that
$\log\log Y_R=L+R\log D_0=O(L)$ and
$\log W_*=(\log Y_0)^{O(1)}$.
Set $Y=Y_i$. Then $P_0\ge c\sqrt{(\log\log Y)(\log\log\log Y)}$
for a fixed positive $c$. The nonexceptional
complementary-sign bound per slot is polynomial in $P_0,\log W_*$;
the total critical-sign cost on $E_0$ at the selected $Y$ is
polynomial in $Y$. Both are within the witness capacity. For the
remaining $h\le Y^\eta$, the fixed-field integral cell estimate gives
$\log |K_{2h}(\mathcal O_{E_0})|\le
\exp(C_{E_0}(h+1)^2\log(2h+2))=\exp(o(Y^{\varepsilon/20}))$.
The odd-prime integral comparison bounds the strict length by this
quantity divided by $\log p$, again within capacity. All constants
come from $E_0$, the fixed parameters and the absolute estimates
above. This gives a rate for the earlier cofinal diagonal. The witness
statement is confined to the indicated characters and comparison field.
