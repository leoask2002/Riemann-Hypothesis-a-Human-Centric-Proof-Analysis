# Which Frobenius traces have to pay for the cohomology?

On a host $E$ the quantity $\mathrm{VVle}(E,t,B)$ bounds the full
length, including every power of a coefficient prime. With
$Z_{\ell,h}$ the kernel in $H^1(E,(\mathbb Q_\ell/\mathbb Z_\ell)(-h))$
given by triviality on inertia away from $\ell$ and on the local groups
above $\ell$, it requires finite lengths and

$$
\sum_{\ell\in S}\sum_{1\le h<t}\log|Z_{\ell,h}|\le B
       \quad\hbox{for every finite set $S$ of primes}.
$$

The archive itself proves independence of the chosen closure and local
places. On a CM host it combines three bounds: the dyadic length times
$\log 2$, then the odd-prime minus and plus lengths for complex
conjugation. Its window takes $t=\lfloor x^{401}\rfloor$ and
$B=\exp(x^\varepsilon/2)$; the bounds must hold on the same interval.
[Full budget and window quantifiers](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12-L49);
[choice independence](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/GaloisCohomologyLength/ShaLenEqShaInv.lean#L75-L89);
[the three bounds applied on the chosen page](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/AdmissibleOfPageN.lean#L100-L129).

At the top of this source chain *vwin\_of\_row* takes the
Galois-representation row for regular algebraic polarized cusp pairs.
It passes that row both as the field of the
*OpenImageCondition* record and as the Galois input to the
automorphic construction. The latter assembles local representation
theory, base change, cohomology and CM inputs, then passes through the
separate count arguments. In particular the externally recognizable
representation row and the resulting numerical bound are different
statements. Calling the assembled package a literature hypothesis
does not identify the numerical bound with a published theorem.
[Row at the entry point](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L1-L5);
[assembly of the four input families](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TopMainZj.lean#L55-L74);
[entry into the separate counts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/WindowBoundOfLiteratureLevel.lean#L25-L34).

**The source of the marked witnesses.** 
One input, called Count I, sums normalized lengths $V_{\ell,\psi}$
at a fixed weight $h$ for characters modulo a host level $N$.
These are strict one-character lengths over $\mathbb Q$.
Fix a kernel $H\subset(\mathbb Z/N)^\times$ and take its orbit
of characters, of size at most $\varphi([(\mathbb Z/N)^\times:H])$.
The comparison field $K$ is imaginary quadratic. For a separating
mark $g\in G_K$ the source requires distinct admissible systems with

$$
V_{\ell,\psi}\ \le\
 2\sum_{\rho\in X}v_\ell\bigl(\operatorname{tr}\rho(g)-
              (1+\Psi(g)+\Psi(g)^{-1})\bigr),\qquad
 \Psi=\kappa_\ell^h\psi,\quad v_\ell(\ell)=1 .                 \tag{AC1}
$$

The characteristic-zero representations have rank three, either a
cuspidal unitary system or a modular rank-two constituent with an
additional trivial line. The weight, level and ordinary local
conditions determine admission.
[Count I and its quantifiers](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L58);
[admissibility, the orbit integer and the marked comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L27-L59).

The released construction chooses a marked universal deformation ring,
a graded model and a distinguished point. A map built from Selmer
classes bounds their length by the model length, the weight $-1$
cotangent length at that point. Finiteness of the weight-zero algebra
and rigidity hypotheses bound this cotangent length by the trace
valuations at finitely many characteristic-zero points. The proof
identifies each surviving point with an admissible representation
and removes isomorphic repetitions. This is the origin of $X$.
The final assembly explicitly uses Kato input, two rigidity assertions
and automorphy. Historical precedents include Wiles's comparison of
congruence and cotangent modules and Bella\"iche--Chenevier's
reducibility ideals and extension groups. These provide the methods.
Neither cited theorem supplies the displayed moving-host inequality
for this marked deformation problem.
[Selmer to cotangent](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/VlenLe.lean#L52-L67);
[cotangent to characteristic-zero points](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/ModelUpper.lean#L103-L119);
[point witnesses, distinctness and hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FOneCharU.lean#L32-L76);
[Wiles (1995), §2](https://annals.math.princeton.edu/1995/141-3/p01);
[Bella\"iche--Chenevier (2009), §1.5](https://www.numdam.org/item/AST_2009__324__R1_0/).

**A weaker sufficient condition for Count I.** 
For a rational prime $p\nmid30N|\operatorname{disc}K|$ choose one
place $w\mid p$, and use the inverse Frobenius at $w$. For fixed
$K,N,h,H,w$ the orbit integer $D_p\ne0$ is independent of $\ell$.
For constants $c,A$ depending only on $K$, it satisfies

$$
\log|D_p|\le c\,\varphi([(\mathbb Z/N)^\times:H])
                    [N(h+1)]^A\log p .                        \tag{AC2}
$$

For every odd $\ell\ne p$ its valuation dominates the sum of the
normalized trace valuations for any chosen distinct admissible family
in each orbit slot. This integer can be obtained by clearing the
denominators of the full product of Frobenius trace differences:
purity separates the target at the good prime, algebraicity and
conjugation yield integrality, and a dimension bound controls the
number of factors. The archived consumer calls (AC1) at this inverse
Frobenius only. The next theorem uses two good rational primes so that
the coefficient prime equal to the first can use the second.
[choice of the mark, orbit transport and product](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L130-L172);
[two-prime summation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGSumLog.lean#L37-L73);
[earlier reconstruction of the orbit integer and polynomial size](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-1/trace.md).

Let $\mathcal P$ be any finite set of such rational primes and let
$a_p\ge0$. Say that $p$ pays for $(\ell,\psi)$ if $p\ne\ell$
and some admissible list at its chosen inverse Frobenius satisfies
(AC1). Assume the lengths are finite. If for every positive length
in the test one has $\sum_{p\ {\rm paying}\ (\ell,\psi)}a_p\ge1$,
then

$$
\sum_{\ell\in S}\log\ell\sum_{\psi\in{\rm orb}_\ell(H)}V_{\ell,\psi}
 \ \le\ 2\sum_{p\in\mathcal P}a_p\log|D_p| .                   \tag{AC3}
$$

Indeed for each $p,\ell$ use the witnessing lists in the paid slots
and the empty list in all other slots. The paid lengths sum to at most
$2v_\ell(D_p)$. Multiply by $a_p\log\ell$, change the order of the
finite sums and use $\sum_\ell v_\ell(D_p)\log\ell=\log|D_p|$.
Thus different characters may use different probes at the same
coefficient prime. If a whole orbit is paid at each of several probes,
its sum at $\ell$ is bounded by twice the *minimum* valuation of
their integers. This gives a greatest-common-divisor test, with only
probes $p\ne\ell$ eligible.

In particular it suffices that the total cost
$\sum_p a_p\log p$ in each kernel orbit be
$\ll_\chi(Nt)^b$, for some exponent $b$ depending only on the
fixed primitive target $\chi$, uniformly in every finite test and
$1\le h<t$. Here $K=K_\chi$ is fixed. Summing (AC2)--(AC3) over
kernel orbits costs at most an extra $N$, since their sizes are
$\varphi([(\mathbb Z/N)^\times:H])$ and their complex characters
are disjoint. This supplies the ordinary Count I estimate
$(Nt)^{C_\chi}$. For its actual subset of characters, taking full
orbits only enlarges the bound. In the original assembly Count I
joins Counts II, III, V and the other bounds; its improvement alone
does not establish the full $\mathrm{VVle}$.
[orbit count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CountI.lean#L53-L70);
[other cases and window assembly](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L16-L33).

**A common prime for finite data, with a price.** 
Suppose for each positive slot in a fixed finite test there exists
one admissible representation defined over a finite extension of
$\mathbb Q_\ell$, with stable integral lattice. Take an integer
$k\ge V_{\ell,\psi}/2$ in each such slot. The kernels of
$\rho\bmod\ell^k$ on that lattice and $\Psi\bmod\ell^k$ are open.
Form the normal closure $L/\mathbb Q$ of the compositum of their
fixed fields over $K$. A rational prime splitting completely in
$L$ gives $\rho(g)\equiv I_3$ and $\Psi(g)\equiv1\bmod\ell^k$
at every slot. The trace difference then has valuation at least $k$.
The separation of characteristic-zero traces at every eligible
prime follows from the orbit-integer theorem. The singleton family
pays (AC1) in every positive slot.

To exclude forbidden primes put $P$ equal to the product of the
distinct odd prime factors of $30N|\operatorname{disc}K|\prod_{\ell\in S}\ell$.
The quadratic field $F=\mathbb Q(\sqrt{2P})$ has discriminant $8P$,
so every forbidden prime ramifies in $LF/\mathbb Q$. The unconditional
least-prime theorem of Lagarias--Montgomery--Odlyzko supplies a single
split probe with

$$
\log p\ \ll\ 1+2\log|\operatorname{disc}L|+[L:\mathbb Q]\log(8P).
                                                                 \tag{AC4}
$$

Indeed $\log p\ll1+\log|\operatorname{disc}(LF)|$. For the
discriminant bound, use the product of integral bases as a
basis of an order when $F\not\subset L$; when $F\subset L$ it is
immediate. This establishes qualitative simultaneous payment under
the stated availability of a representation. To prove the moving
Count I bound by this method, one would still need sufficiently cheap
fields or other choices of probes in (AC3). A bound on the density
of paid marks at each fixed coefficient prime does not bound this
cost uniformly.
[Lagarias--Montgomery--Odlyzko (1979), Theorem 1.1](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46605/222_2005_Article_BF01390234.pdf?sequence=1#page=2).

**An ordinary CM witness on the moving host.** 
Here one can both supply the representation and estimate its trace.
Let $d$ be the source's second auxiliary prime and put
$J=\mathbb Q(\sqrt{-d})$. We have $d\equiv7\bmod16$,
$d\mid N$ and $\operatorname{disc}J=-d$. Fix any odd coefficient
prime $\ell$ split in $J$. This includes *every* odd
$\ell\le Y^{\varepsilon/5}$ in the original
$\mathrm{WinPair}(\varepsilon,Y)$, since $\ell\mid d+1$.
Throughout this paragraph $K$ is the imaginary quadratic field
used for the marked comparison and $D_K=|\operatorname{disc}K|$.
[Forced congruences of $d$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L27-L37);
[host level divisible by $d$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L148-L177).

The prescription $(\alpha)\mapsto\alpha^2$ on principal fractional
ideals of $J$ is well defined because its units are $\{\pm1\}$.
Extend it to an ideal character $\eta$ by adjoining roots on
generators of the finite ideal class group. Concretely, for an ideal
generator whose class has order $s$ choose an $s$-th root of the
prescribed value on its $s$-th power, using a direct decomposition
of the class group. This gives conductor one and
$|\eta(\mathfrak a)|=N\mathfrak a$. Hecke's theta series for
$\eta^h$ is a primitive CM newform of weight $2h+1$, level $d$
and nebentypus the quadratic character of $J$. Its two inducing
characters have different infinity types, so its induced Galois
representation is absolutely irreducible. Use the centered twist
$W$ of the attachment with weights $h,-h$ in the source's
cyclotomic convention. Its determinant is the quadratic character
of $J$. The rank-three system on $K$ is $1\oplus W|_{G_K}$.
[Schappacher (1988), §2.0, Hecke's theta construction](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1988a_PeriodsHecke.pdf#page=156);
[The precise type-II admission test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/AutomorphyDescent/AutNewformW.lean#L14-L20).

Away from $\ell,d$, inertia is trivial. At $d$, induction of an
unramified local character from the ramified quadratic field has
inertial characters $1,\chi_{-d}$: the character is invariant under
the local involution and extends to an unramified character of the
base, times which these are the two inducing constituents. At the
split prime $\ell$ the two locally algebraic characters are
unramified times the indicated powers of the cyclotomic character.
Thus the prescribed ordered ordinary flag exists and is crystalline.
The extra $\mathrm{WitAQ}$ condition quantifies over imaginary
quadratic restrictions that remain irreducible. The local flag stays
split on restriction. Its weight differences are $0,\pm2h$, all
different from $1$; this excludes a cyclotomic link even after
raising both sides to the same positive power, by restriction to
open cyclotomic inertia. On any such quadratic field the cyclic base
change is cuspidal (equivalently, induce the restricted character
from the compositum). At all finite places the initial local
automorphic parameter is a sum of two smooth unitary characters in
unitary normalization: this follows at split places directly and
at nonsplit places from invariance of the unramified character.
Base change composes these characters with the local norm. In the
source's rank-two attachment normalization all their smooth Frobenius
absolute values are $q_v^{-1/2}$, giving the same window center
$-1/2$ at every place. Strong multiplicity one applies to any
other cuspidal attachment tested there. This verifies admission
also at the ramified place and for every such restriction.
[Langlands (1980), §2, local and global base change](https://publications.ias.edu/sites/default/files/base-change-for-gl2_rpl_2.pdf#page=16);
[Universal restriction condition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/AAcrossOf.lean#L15-L20);
[powers of the flag characters and the common window](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/WeakOfAtt.lean#L19-L30);
[Away and coefficient-place level](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L89-L114).

Choose a rational prime $p\equiv-1\bmod 30ND_K$. It is inert in
both $K,J$ because their quadratic characters are odd. At the place
of $K$ above $p$, a Frobenius acts on $W$ by the square of a
rational Frobenius. The inducing character has value
$\eta^h((p))=p^{2h}$. After centering, the square is the identity.
The same holds at inverse Frobenius. Every character modulo $N$
has value $1$ at $p^2$. With $Q=p^2$ the left trace is $3$,
and the difference from the target is exactly

$$
3-(1+Q^h+Q^{-h})=-\frac{(Q^h-1)^2}{Q^h}.                \tag{AC5}
$$

For a finite set $S$ of split odd coefficient primes and specified
integers $k_\ell\ge1$, take
$p\equiv-1\bmod\operatorname{lcm}(30ND_K,\prod_{\ell\in S}\ell^{k_\ell})$.
Linnik's theorem gives such a prime with

$$
\log p\ll\log(30ND_K)+\sum_{\ell\in S}k_\ell\log\ell .
                                                                    \tag{AC6}
$$

For $\ell\in S$, the lifting-the-exponent identity yields
$v_\ell(p^{2h}-1)=v_\ell(p+1)+v_\ell(h)$. Thus a *single*
admissible system per weight pays the marked inequality
whenever $V_{\ell,\psi}\le4(k_\ell+v_\ell(h))$. This same prime
works simultaneously across all these weights and characters, with
no factor for their number in (AC6). The factor four is the square
in (AC5) times the factor two in (AC1). This is a certificate up to
a prescribed *numerical length*; it puts no independent upper
bound on that full length. Choosing $k_\ell$ from the lengths
places their maximum in the cost (AC6). The original all-mark
inequality also includes marks away from these congruence classes.
[Xylouris (2011), least prime in a residue class](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/150/1/83078/on-the-least-prime-in-an-arithmetic-progression-and-estimates-for-the-zeros-of-dirichlet-l-functions).

**The positive orbit at two explicit primes.** 
Take $K=\mathbb Q(\sqrt{-11})$, $N=602$, $\ell=19$ and
$h=6+18j$, $j\ge0$. The two faithful characters in the tested
cubic kernel have lengths $1$ and $0$. For the first one the
recorded ordinary adjoint has residual eigenvalue ratio
$\omega^6\bar\psi_7$ on $G_K$; the target uses
$\omega^6\bar\psi_7\bar\psi_{43}$. Both rational primes $13,17$
are inert in $K$. If $Q=p^2$ denotes their place norm, the
calculation in $\mathbb F_{19}$ is

$$
\begin{array}{c|r|ccc|cc}
p& Q&Q^6&\bar\psi_7(Q)&\bar\psi_{43}(Q)&
    \text{adjoint ratio}&\text{target ratio}\\ \hline
13&169&7&1&7&7&11\\
17&289&11&11&7&7&11
\end{array}
$$

The tame characters send the generator $3$ at both primes to $7$.
Since $7\cdot11=1\pmod{19}$, the adjoint and target traces
$1+u+u^{-1}$ agree for both Frobenius orientations. The earlier
adjoint construction shows that the distinct coefficient conjugates
at a matching mark contribute total valuation at least one. Thus
$19\mid\gcd(D_{13},D_{17})$ for the orbit integers and every $j$.
The zero-length character uses the empty list. This settles the
two selected probes for this positive coefficient-prime orbit while
preserving the distinction between this example and all moving hosts
or all marks.
[Integral lengths on the full progression](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-3/positive-depth.md);
[ordinary adjoint, norm argument and weight lift](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4-followup/adjoint-seven.md).
