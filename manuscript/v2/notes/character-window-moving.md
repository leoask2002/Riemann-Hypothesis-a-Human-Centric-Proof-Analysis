# Moving characters and the class group at weight zero

The character of $\sqrt{-q}$ or $\sqrt{-d}$ changes when a new
pair of primes is selected. Nevertheless one class number of the
*current* field bounds how many weights can escape the marked
comparison. This bound counts all the tame character components
together and includes finite submodules of the Iwasawa module.

**A bound on the exceptional weights.** 
Let $E/\mathbb Q$ be abelian of degree $n$ and conductor dividing
$f$. Let $\ell\ge5$ be a prime not dividing $nf$.
Let $\lambda$ run over the finite characters cut out by $E$.
For $1\le h\le W$, impose $\ell-1\nmid 2h$ and the source's
parity and admission conditions. Put

$$
F=E(\mu_\ell),\qquad C=\mathrm{Cl}(\mathcal O_F[1/\ell])[\ell^\infty],
 \qquad L_\ell=\log_\ell |C| .
$$

There is a single set $D_\ell(W)$ of at most $L_\ell$ integers in
$[1,W]$ such that, for every $\lambda$ and every remaining weight,

$$
V_{\ell,h,\lambda}
          \ \le\ L_\ell\bigl(1+\lfloor\log_\ell W\rfloor\bigr),
 \qquad
        L_\ell\ \ll\ \frac{n(\ell-1)\log(2f\ell)}{\log\ell}.       \tag{M1}
$$

The first inequality applies to lengths of arbitrary depth. The
exceptional indices can depend on $\ell,E,W$. In particular, a new
pair $(q,d)$ can have different exceptional indices.

Let $F_\infty=E(\mu_{\ell^\infty})$,
$\Delta=\mathrm{Gal}(F/\mathbb Q)$, and
$\Gamma=\mathrm{Gal}(F_\infty/F)$.
The group over $\mathbb Q$ is $\Delta\times\Gamma$, taking the
Teichm\"uller lift for its finite cyclotomic factor. Indeed $E$ is
unramified at $\ell$ and disjoint from the cyclotomic
$\ell$-power tower. Take a generator $\gamma$ with
$\kappa(\gamma)=u=1+\ell$. Write $X$ for the maximal abelian
pro-$\ell$ unramified Galois group over $F_\infty$ in which all
places above $\ell$ split. As a quotient of the usual unramified
Iwasawa module it is finitely generated over
$\mathbb Z_\ell[[T]]$, $T=\gamma-1$. Finite generation suffices.
Let $\mathcal O$ be a finite unramified coefficient DVR containing
the values of the characters of $\Delta$. For each such character
$\beta$, write $X_\beta=e_\beta(X\otimes\mathcal O)$ for the
component where $\Delta$ acts as $\beta$. The idempotents are
integral since $\ell\nmid|\Delta|$.
[Validire, §3, cyclotomic modules and strict kernels](https://www.numdam.org/article/JTNB_2009__21_2_439_0.pdf#page=8);
[Kolster--Movahhedi, localization and cyclotomic descent](https://www.numdam.org/article/AIF_2000__50_1_35_0.pdf#page=4).

**Two specializations and the local correction.** 
Set $\beta=\omega^{-h}\lambda^{-1}$, where
$\omega$ is the Teichm\"uller character. On tame inertia at $\ell$,
$\beta=\omega^{-h}\ne1$, since $\lambda$ is unramified there.
Restriction of the source's strict rational classes to $F$ is
injective by restriction--corestriction. The finite twist dies
there. Over $F_\infty$ the coefficient line is trivial; equivariance
of its homomorphisms out of $X$ requires
$g(\delta x)=\beta(\delta)g(x)$ and
$g(\gamma x)=u^{-h}g(x)$. In the global inflation--restriction
sequence and at all places above $\ell$, the cyclotomic $H^1$
term vanishes: multiplication by $u^{-h}-1\ne0$ is onto on the
divisible line. Away from $\ell$ the cyclotomic tower is unramified.
Consequently the length in question is bounded by the
$\mathcal O$-length of $X_\beta/(T-s_h)X_\beta$, where
$s_h=u^{-h}-1$. Taking only the source's restriction image can
only lower this bound. Its length normalization is preserved under
extension of coefficient DVRs. The source's extra-level version
agrees at prime-to-$\ell$ character order.
[Comparison of the original lengths](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/VLe.lean#L9-L12).

At $T=0$, the procyclotomic twist is trivial and its $H^1$
does *not* vanish. We claim the precise identification

$$
X_\beta/TX_\beta \simeq e_\beta(C\otimes\mathcal O)
        \quad\hbox{if }\beta|_{I_\ell}\ne1.                       \tag{M2}
$$

To check it, first use trivial divisible coefficients
$\mathbb Q_\ell/\mathbb Z_\ell$ over $F$.
Global inflation--restriction for the groups unramified outside
$\ell$ surjects onto the $\Gamma$-invariants upstairs
because $H^2(\Gamma,-)=0$. Its kernel is the character group
of $\Gamma$. A class upstairs that splits at $\ell$ lifts to a
class downstairs whose local restrictions are inflated from the
local tower groups $\Gamma_v$. The kernel and the possible local
errors thus lie in $\operatorname{Hom}(\Gamma,\mathbb Q_\ell/\mathbb
Z_\ell)$ and in the sum over $v\mid\ell$ of the analogous
$\Gamma_v$-character groups. The subgroup $I_\ell\subset\Delta$
acts trivially on both: it fixes each $v$ since $F/\mathbb Q$
is abelian, conjugation on the cyclotomic tower groups is trivial,
and the coefficients here are trivial. Projecting onto any
nontrivial inertia component kills both errors. The downstairs strict
group is the dual of $C$ by class field theory. Taking duals,
with inverse character in the dual component, proves (M2).
In particular $T=0$ gives a finite quotient on each branch used.
This argument requires neither finiteness of the whole unprojected
coinvariant group nor vanishing of its local correction.
[Milne, Class Field Theory, Ch. V, unramified reciprocity](https://jmilne.org/math/CourseNotes/CFT.pdf#page=156).

**An integral minor controls the full specialization.** 
Put $L_\beta=\operatorname{length}_{\mathcal O}
 e_\beta(C\otimes\mathcal O)$. The finitely generated module
$X_\beta$ is finitely presented over the Noetherian ring
$\mathcal O[[T]]$. At $T=0$ the full-size presentation minors
generate $(\ell^{L_\beta})$ by (M2) and Smith normal form.
Choose one minor $g(T)$ achieving this valuation. At every $s_h$
at which $g(s_h)\ne0$, the specialized module is finite and its
length is at most $v_\ell(g(s_h))$. This uses a presentation of
the entire module, so a finite torsion submodule is included.
If the module is zero use $g=1$. By Weierstrass preparation,

$$
g(T)=\ell^\mu U(T)\prod_i(T-\alpha_i),\qquad
    \mu+\sum_i v_\ell(\alpha_i)=L_\beta .
$$

Here $U$ is a unit, every root has positive valuation, and no
root equals zero since $g(0)\ne0$. Roots are counted with their
multiplicities. At most $L_\beta$ roots have valuation at least
one. Every other root costs exactly its anchor valuation at every
$s_h$, since $v_\ell(s_h)\ge1$.

For each root of valuation at least one remove one weight in its
branch up to $W$ maximizing $v_\ell(s_h-\alpha_i)$, allowing
infinity; an empty branch costs nothing. At any other weight in
that branch, comparison with its removed weight $k$ gives

$$
v_\ell(s_h-\alpha_i)\le v_\ell(s_h-s_k)
             =1+v_\ell(h-k)\le 1+\lfloor\log_\ell W\rfloor .
$$

The equality follows from the binomial theorem for $u=1+\ell$.
This removes every specialized zero of the chosen minor; an
exceptional index need not be a pole of the full module or even
have positive length. A character $\beta$ fixes $h\bmod(\ell-1)$
on inertia and then fixes $\lambda$ on $\Delta$.
Thus the union of all removed weights has size at most
$\sum_\beta L_\beta\le L_\ell$, since
$\operatorname{length}_{\mathcal O}(C\otimes\mathcal O)
=\log_\ell|C|$. The valuation bound proves (M1). For the size
estimate, $[F:\mathbb Q]=n(\ell-1)$ and every conductor occurring
in its discriminant divides $f\ell$. Minkowski gives in each
ideal class an integral ideal of norm at most
$2^{[F:\mathbb Q]}(f\ell)^{[F:\mathbb Q]/2}$.
The number of ideals of norm at most $B$ is at most
$B^2\zeta(2)^{[F:\mathbb Q]}$. This gives the stated absolute
constant.

There is a sharper estimate for the total scalar cost. Set
$J=\lceil W/(\ell-1)\rceil$. The weights of a fixed branch are
in one progression modulo $\ell-1$ of length at most $J$.
For a root of valuation at least one, index the progression by
consecutive integers. If the removed closest index is $j_0$,
the sum of the extra valuations $v_\ell(h-k)$ at the remaining
indices is at most the valuation of
$(j_0-1)!(J-j_0)!$, hence at most $J/(\ell-1)$.
Imposing further weight conditions only deletes nonnegative terms.
The other roots and the constant $\mu$ cost at most their anchor
values at each index. Summing the minor bounds over the distinct
branches gives

$$
\sum_{\substack{1\le h\le W\\h\notin D_\ell(W)}}\
     \sum_{\lambda\ {\rm eligible}}V_{\ell,h,\lambda}
    \ \le\ J\!\left(1+\frac1{\ell-1}\right)L_\ell .
$$

Thus the sum in logarithmic units is $O(n(W+\ell)\log(2f\ell))$
on the moving field, outside the same exceptional weights.

**Literal moving-level payment.** 
On a pair selected as in the preceding trace comparison for an
odd fixed $M$, let $P=Y^{\varepsilon/20}$ and
$W=\lfloor Y^{401A}\rfloor$. Take all admitted products of powers
of the fixed target with any of the quadratic characters of
$\sqrt2,\sqrt{-q},\sqrt{-d}$. The common field they cut out has
$n\le8\operatorname{ord}\chi$ and $f\mid8Mqd$. Their squares
are unchanged by these twists. The type-II seed of the earlier
construction therefore still works at every eligible Case I prime
$5\le\ell\le P$, with the parity of the actual $\lambda$.
In the corner $\lambda\kappa^h r^\vee$ the quadratic factor at
$q$, if present, multiplies both inertial characters. It is fixed
by coefficient conjugation and can be cancelled after the trivial
middle line is removed. The count gives capacity at least
$\ell^{\lfloor P/\log\ell\rfloor}+1\ge\exp(P)/P$ at each
separating mark over the designated $K$, using only the literal
source level. The newforms twisted by these characters have the
required individual inertia; their classical conductor can increase.

Take the union of (M1) over $5\le\ell\le P$ in Case I. Apart from
at most $O(nP^2\log(2fP))$ integers in $[1,W]$, the full
marked inequality now holds for all of these moving twists and
all these primes simultaneously. Indeed $\log(2fP)\ll_{M,A}
Y^{\varepsilon/5}\log^2(2Y)$, so the right side of (M1) is
polynomial in $Y$, strictly below $\exp(P)/P$ for large $Y$.
The exceptional count is $o(W)$ with the displayed power saving.
These bounds on the rational lengths also apply when $E$ includes
the entire moving real dyadic layer: insert its actual $n,f$ in
(M1), for primes not dividing $nf$. A polynomial degree and a
polynomial log conductor still cost less than the same exponential
capacity. For dyadic characters of higher order, a construction
admitting the witnesses at the comparison level is a separate input.

**Why stabilization at $d$ cannot supply a new literal-level corner.** 
For the small eligible primes, the prescribed pair has
$d\equiv-1\bmod\ell$, $d\parallel N$, and $d\nmid p_K$.
Consider a type-II corner which has the desired residual
semisimplification on all of $G_K$. Since $K/\mathbb Q$ is
unramified at $d$, its inertia is already the full rational
inertia there. The two residual characters at $d$ are the
same scalar $\bar\lambda|_{I_d}$: every host character has at
most quadratic inertia at this prime, and $\kappa$ is unramified.
The source requires inertia in characteristic zero to be diagonal
with two characters factoring through $\mu_{Np_K}$. Their orders
on $I_d$ divide $d-1$, prime to $\ell$. Reduction is injective
on these roots of unity, so both equal $\lambda|_{I_d}$ already
in characteristic zero. Twisting off this scalar leaves trivial
inertia and zero monodromy. Local compatibility and the newform
conductor then force the primitive system of the untwisted corner
to be unramified at $d$. A genuinely $d$-new Steinberg
stabilization has nonzero monodromy and fails this admission test.
The obstruction concerns a globally matched residual corner; it
does not exclude different witnesses chosen separately at each mark.
[Diagonal inertia in the archived level](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L89-L92);
[Carayol, local compatibility, pp. 409--414](https://www.numdam.org/item/ASENS_1986_4_19_3_409_0/).

The exceptional indices in (M1) remain a genuine limitation of
the estimate. For instance the cyclic module
$\mathbb Z_\ell[[T]]/(T-s_k-\ell^b)$, with $\ell\nmid k$
and $b>1$, has anchor length one and length $b$ at weight
$k$. This example tests the algebraic inference; it asserts no
occurrence of this module for a number field.
