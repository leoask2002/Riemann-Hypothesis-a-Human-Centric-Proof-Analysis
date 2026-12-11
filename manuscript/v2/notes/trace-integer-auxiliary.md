# A tame auxiliary prime over the prescribed quadratic field

Take $K=\mathbb Q(\sqrt{-11})$, $\delta=\delta_{-11}$, and either
primitive cubic orientation $\psi$ from the conductor-$301$ orbit
in the preceding calculation. Set $f_0=3311=7\cdot11\cdot43$.
Let $\ell\ge5$ be a prime not dividing $f_0$, let $h>0$ be
even, and suppose $\ell-1\nmid 2h$. Let $q\nmid \ell f_0$ be a
prime with

$$
\ell\mid q-1,\qquad \delta(q)=\psi(q)=1,\qquad a=v_\ell(q-1).
$$

For example $q\equiv1\bmod \ell f_0$ suffices. Suppose the actual
level $N$ contains $602q$ as a divisor and $(N,11)=1$.
Inflate $\psi$ to $N$. At each separating mark $\sigma\in G_K$
there is a set $X$ of pairwise nonisomorphic admissible
representations with

$$
\sum_{R\in X} v_\ell\!\left(\operatorname{tr}R(\sigma)
           -[1+\Psi(\sigma)+\Psi(\sigma)^{-1}]\right)\ \ge 2a,
  \qquad \Psi=\kappa_\ell^h\psi|_{G_K}.                         \tag{Q1}
$$

Thus $V_n\le4a$ suffices for the full marked inequality at this
input. In particular the previously audited positive length $1$
at $\ell=19,\ h=6\bmod18$ is paid at every separating mark over
the original $K$, on these enlarged levels. The prime $q$ must
belong to the submitted level. Equation (Q1) makes no assertion at
$N=602$ itself. For the conductor-$301$ cubic target, the
source's Case I further excludes $13$, which divides its $B_\chi$
product. For $\ell=5$ the weight condition above is empty.
[The marked source inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L47-L57);
[Host characters and Case I](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L185-L210).

**A cusp eigenvector with prescribed tame character.** 
For $1\le i\le a$, take a primitive Dirichlet character
$\theta_i\bmod q$ of exact order $\ell^i$. For $s=1,2$, put
$\eta_s=\delta\psi^s,\quad \eta'=\eta_s\theta_i,\quad f=f_0q$.
This is an odd primitive character of squarefree conductor $f$.
Write $k=1+[sh]_{\ell-1}$, using the least nonnegative residue.
Both residues for $sh$ are nonzero even integers. Hence
$3\le k\le\ell-2$ and the character has the parity of $k$.
Work over a finite coefficient DVR $\mathcal O$ above $\ell$
containing the character values and the roots of unity for the
tame level, with maximal ideal $\mathfrak m$.

Take the normalized holomorphic Eisenstein series $E_k(1,\eta')$.
Its $n$-th positive Fourier coefficient is
$\sum_{d\mid n}\eta'(d)d^{k-1}$, and the constant term is
$-B_{k,\eta'}/(2k)$. Since $f$ and the denominators of $B_j$
for $j\le k$ are $\ell$-units, the primitive Bernoulli
polynomial sum reduces termwise. On units $\theta_i\equiv1$;
the nonunits at $q$ still have value zero. Consequently

$$
B_{k,\eta'}\equiv
   (1-\eta_s(q)q^{k-1})B_{k,\eta_s}\equiv0\pmod{\mathfrak m}.
                                                               \tag{Q2}
$$

Indeed summing the Bernoulli polynomial over the $q$ lifts of
each residue modulo $f_0$ recovers the primitive sum for
$\eta_s$, by the multiplication formula. Deleting the multiples of
$q$ subtracts $\eta_s(q)q^{k-1}B_{k,\eta_s}$.
At a cusp represented by a matrix with lower-left entry $v$, the
primitive Eisenstein constant is zero if $f\nmid v$; if $f\mid v$
it is the constant at infinity times a root of unity. Thus every
cusp has zero constant on reduction, including every lift of infinity
to $X_1(f)$. The integral $q$-expansion principle applies on the
geometrically connected tame-level curve. Its first positive coefficient
is one, so the reduction is a nonzero cusp form. Its $T_\ell$
eigenvalue is $1\bmod\mathfrak m$.
[Billerey--Menares, §1.3 and Prop. 4](https://arxiv.org/pdf/1604.01173#page=6);
[Katz, *p-adic properties of modular schemes and modular forms*, §1 and Appendix A1](https://doi.org/10.1007/978-3-540-37802-0_3).

**Lifting with the exact character at $q$.** 
Here the diamond group has order divisible by $\ell$, so it matters
which character lifts the reduction. We give the geometric argument
in the squarefree level needed here. On the smooth proper curve
$X=X_1(f)_{\mathcal O}$, let $P$ be the full $\ell$-Sylow of
$(\mathbb Z/f)^\times$. It acts freely on geometric points, including
in residue characteristic $\ell$. A stabilizer away from the cusps
comes from automorphisms of an elliptic curve, of order dividing
$6$ or $4$ in characteristics zero and at least five. At the cusps
the tame-level labels specialize without collision. For the cusp with
denominator $v$, the widths in $\Gamma_1(f)$ and $\Gamma_0(f)$
are respectively $f/(f,v)$ and $f/(f,v^2)$; they coincide at
squarefree $f$. Equivalently $f\mid vn$ and $f\mid v^2n$
give the same translation subgroup after conjugation to that cusp.
Passing to projective groups can only introduce a factor of two,
which does not affect $P$. The quotient $X\to Y=X/P$ is
therefore a finite *\'etale* torsor under the constant group
$P$, including on the special fiber. The fine level $f>4$
avoids generic elliptic-curve automorphisms on $X$.
[Katz--Mazur, Ch. 10, cusp labels at prime-to-residue-characteristic level](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf#page=161);
[Edixhoven, *Serre's conjecture*, §1, lifting and prescribed character](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/boston.html).

Let $\mathcal H$ on $Y$ be the descent of the Hodge line, and
let $C$ be the reduced cusp divisor there. Descent of the
one-dimensional character of $P$, using its inverse on the
linearization when taking invariants, gives an integral torsion
line $\mathcal L$. Sections of
$\mathcal H^k(-C)\otimes\mathcal L$ on $Y$ are precisely
the cuspidal sections on $X$ with the prescribed $P$-character.
This identification commutes with reduction by descent along a
torsor. In particular $\mathcal L$ becomes trivial on reduction
since all the character values reduce to one. On the geometric
special fiber equivariant Kodaira--Spencer gives
$\Omega^1_Y=\mathcal H^2(-C)$. Also $\deg\mathcal H>0$,
as is seen after the finite pullback to $X$. Serre duality
identifies the dual of the first cohomology of the indicated
cuspidal line with sections of
$\mathcal H^{2-k}\otimes\mathcal L^{-1}$, of negative degree.
It vanishes. Proper cohomology and base change (or the exact
sequence for a uniformizer and Nakayama) now lift each special-fiber
cuspidal section with this character. The complementary prime-to-
$\ell$ diamonds admit their integral averaging idempotent and
commute with $P$. Projecting the lift imposes the rest of
$\eta'$ without changing the specified reduction. This argument
includes primes of $\ell$-power diamond order already at $f_0$.

The reduction of the Eisenstein series is a simultaneous eigenvector
in this space, including its unit eigenvalue at $\ell$. Apply
Deligne--Serre lifting on the fixed-character cusp lattice to obtain
an ordinary eigenform of the exact tame character $\eta'$.
Primitivity of $\eta'$ forces its newlevel to be $f$.
Multiplication by the appropriate power of the normalized
$E_{\ell-1}\equiv1\bmod\ell$ and another application of the
lifting lemma give a normalized ordinary form $F_{s,i}$ of weight
$sh+1$, with the same exact character and the same residual
arithmetic semisimplification

$$
\bar r_{s,i}^{\,ss}=1\oplus\bar\eta_s\omega_\ell^{sh}.
$$

The good-prime Hecke exponents agree modulo $\ell-1$, the
$\ell$-power term vanishes modulo $\ell$, and the $U$-operators
at the tame level simply extract coefficients. Thus the weight change
preserves ordinarity and the complete residual system used here.
[Deligne--Serre, Lemma 6.11](https://publications.ias.edu/sites/default/files/Number24.pdf).

**Two disjoint sets of trace witnesses.** 
For $s=1$ take $R_{1,i}=\operatorname{Ad}^0(r_{1,i})|_{G_K}$.
The residual ratio has order three on tame inertia at 7, ruling out
a quadratic self-twist of the two residual lines. The ordinary
weight difference is nonzero in characteristic zero. Hence the
projective closure is $\mathrm{PGL}_2$ and the adjoint is irreducible
even after quadratic restriction. The same cuspidal transfer, base
change and attachment proof as for $D=-179$ applies. At a prime
dividing $f$ the primitive nebentypus and newlevel have conductor
exponent one, so the local representation is principal series with
inertia $1,\eta'$ and zero monodromy. Over $K$ the factor
$\delta$ disappears, leaving $1,\psi\theta_i,(\psi\theta_i)^{-1}$
on inertia, through $\mu_{301q}$. At $\ell$ the crystalline
ordinary adjoint flag has weights $h,0,-h$. Both the untwisted and
powered comparisons with one cyclotomic shift are excluded on open
inertia since $h\ge2$. The same unitary principal-series and
spherical parameters as before give the rank-three common window
center $0$ in the required attachment.

For $s=2$ put $W_i=\psi\kappa_\ell^h r_{2,i}^\vee$ and
$R_{2,i}=1\oplus W_i|_{G_K}$ with the specified middle line.
The primitive twist of $F_{2,i}$ by $\psi^{-1}$ gives the
geometric attachment of $W_i\kappa_\ell^{-h}$. Its determinant
is $\det W_i=\delta\theta_i^{-1}$, factoring through
$\mu_{11q}$, hence of the precise cyclotomic weight zero.
Its tame inertial characters $\psi,\psi(\eta')^{-1}$ factor
through $\mu_{N|D|}$; its ordinary flag has weights $h,-h$.
The local principal series, norm pullback, no-link and quadratic
base-change arguments in the preceding fixed-middle-line proof
give the same universal window centered at $-1/2$. Both types
are therefore admissible despite the nontrivial characteristic-zero
ramification at $q$.
[Exact cyclotomic-weight definition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L33-L34);
[Tame inertia and ordinary flag](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L89-L114);
[Arthur--Clozel, Ch. III, quadratic base change](https://www.jstor.org/stable/j.ctt1bd6kj6);
[Gelbart--Jacquet, Thm. 9.3](https://www.numdam.org/item/ASENS_1978_4_11_4_471_0/).

Both types reduce in trace to $1+\bar\Psi+\bar\Psi^{-1}$ on
every element of $G_K$. Work over $E=\mathbb Q_\ell(\mu_3)$,
which is unramified even when the chosen cubic values are not
rational over $\mathbb Q_\ell$. At a separating $\sigma$ each
$(s,i)$ contributes at least one to the normalized valuation sum:
use one coefficient conjugate per distinct marked trace over $E$,
and apply the norm into $E$ to the nonzero difference from the
$E$-valued target. The maximal ideal of $\mathcal O_E$ is
$\ell\mathcal O_E$. Different $i$'s cannot share a conjugate
packet: the adjoint inertia has exact image order $\ell^i$ at $q$
and the type-II determinant has that same order there. The two types
cannot coincide because precisely one is irreducible over $K$.
This proves (Q1). The argument counts orbits of packets, not the
many occurrences of a single eigensystem.

For several primes $q\mid N$ meeting the displayed conditions,
let $T$ be the product of their $\ell$-primary groups of Dirichlet
characters, and $a_q=v_\ell(q-1)$. A nontrivial
$\theta\in T$ is primitive at its support. Apply the proof with
level $f_0\prod_{q\in\operatorname{supp}\theta}q$.
The right side of (Q2) picks up one Euler factor per active prime,
so it vanishes. For type I retain one representative for each nonzero
vector of local orders. For type II retain a generator of each
nontrivial cyclic subgroup of $T$. Their determinants distinguish
the subgroups even on $G_K$: restriction is injective on rational
characters of odd order, and local coefficient conjugation raises
a character to one common unit power. The resulting lower bound
on the sum is

$$
\prod_{q}(1+a_q)-1+
 \#\{\text{nontrivial cyclic subgroups of }T\}.
$$

In particular $r$ such primes with $a_q=1$ give at least
$2^r-1+(\ell^r-1)/(\ell-1)$. Quantitative availability of these
primes in the same submitted levels and an upper bound on the
full Selmer lengths are separate arithmetic requirements.
