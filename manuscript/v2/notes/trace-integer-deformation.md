# Which part of the integer argument requires automorphy?

Fix a datum satisfying the archive's condition $\mathrm{GD}$, a coefficient
prime $\ell$, and an embedding into $\mathbb C$. On $G_K$ write
$\Psi=\kappa_\ell^e\psi$, $t(g)=1+\Psi(g)+\Psi(g)^{-1}$, and let $V$
be the normalized strict one-character Selmer length. A separating element
$g$ satisfies $\operatorname{tr}\rho(g)\ne t(g)$ for every admitted
system. The two kinds of systems are the rank-three cuspidal systems and
the systems $1\oplus W|_{G_K}$ with an admitted rank-two corner.
The marked conclusion requires a finite set $X_g$ of pairwise
nonisomorphic such systems with

$$
V\ \le\ 2\sum_{\rho\in X_g}
            v_\ell\bigl(\operatorname{tr}\rho(g)-t(g)\bigr),
          \qquad v_\ell(\ell)=1.                                  \tag{D1}
$$

Both $X_g$ and its witnesses may depend on $g$.
[Marked statement and both admission tests.](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L49-L59)

**The frozen scope.** 
The v2 G13 card identifies the cohomology bound on the same character
orbit as part of the operation. The v3.1 audit reconstructed the
nonzero integer, its size, and its domination of the valuations of
any family already in hand. The v3.4a ledger, row G13, explicitly retains
the integral comparison (D1) at every separating element.
The producer takes the two assertions as separate hypotheses. It first
selects the integer, then specializes (D1) at inverse Frobenius for each
character, and only then bounds the sum by the valuation of this
integer. Its consumer also has a second probe prime, to cover the case
where a coefficient prime equals the first probe prime.
Frozen G13 card;
[two-input producer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110-L120);
[order of selection and specialization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L130-L170);
[two-prime consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CorGSumLog.lean#L37-L55).

R08 supplies a graded presentation. R07 bounds the graded cotangent
length once finiteness and the requisite point hypotheses hold.
G04 realizes specified local behavior, G05 attaches a Galois
representation to an automorphic input, G06 compares weights, and G51
transfers an available automorphic input. None supplies automorphy of
every pertinent point of this particular deformation problem.
G08 asks for a bound on a moving host's strict cohomology and contains
no conclusion about valuations at a prescribed $g$. Consequently
the integer aggregation has a local derivation, while the historical
reconstruction of the integrated G13 row stays open.

**Where the source needs more.** 
The internal frame $g_1\in G_{\mathbb Q}$ and the externally submitted
test element $g\in G_K$ serve different purposes. At unramified
coefficients the input chooses $g_1$ so that, for *every* permitted
local datum $U$ and ring $S$, the weight-zero subalgebra is finite
over the coefficient DVR. The same choice includes automorphy of type-I
pushforwards and modularity of the specified two-dimensional extensions
at type-II pushforwards. The proof obtains $U,S$ and the graded model
after receiving these conclusions. It uses automorphy for admission,
rigidity and Kato for the point estimates, the Selmer-to-cotangent
comparison for $V$, and finally removes isomorphic duplicates.
[Weight-zero finiteness](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicCases/AutomorphyUnramifiedCoefficients.lean#L12-L13);
[simultaneous conditions on the frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AutomorphyUnramifiedCoefficients.lean#L16-L26);
[use in the marked estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FOneCharU.lean#L32-L76).

There is an upstream route in the archive. An end-point theorem for
ordinary integral lifts implies the finiteness and automorphy input.
Its producer takes, among other arguments, a compatible frame, a linked
end-point theorem, and descent of automorphy back to the required
fields. This identifies the mathematical contribution that a historical
replacement would have to make. For example, after the archive's
$\kappa_\ell^{-1}$ twist the residual characters at the split base point
are $\omega^{-1}\bar\Psi,\omega^{-1},\omega^{-1}\bar\Psi^{-1}$, where
$\omega=\bar\kappa_\ell$. All three extend to $G_{\mathbb Q}$.
Allen--Newton--Thorne's Theorem 1.1(iv) requires each constituent
to be individually conjugate-dual with multiplier $\omega^{-2}$ and
the constituents to be distinct. For the outside two this would force
$\bar\Psi^2=1$. On inertia at $\ell$ its square is
$\omega^{2e}\ne1$ by GD. Upon any CM restriction on which that square
becomes trivial, the outside two coincide. This excludes a direct
application of that particular theorem, including after such a
restriction. Thorne's adjoint Selmer vanishing theorem starts with a
cuspidal regular algebraic polarizable system satisfying its
irreducibility hypothesis. It provides rigidity at such a point;
using it to establish automorphy of the same point would reverse that
implication. Another route can bypass the deformation algebra by
proving (D1) directly.
[Rank-three ordinary end point](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AutEnd3AltAlt.lean#L19-L26);
[conversion to the weight-zero and type-I claims](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AutomorphyU3OfEndoscopy.lean#L27-L45);
[frame and descent hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/GdEndOf.lean#L21-L32);
[Allen--Newton--Thorne, 2019 preprint, Theorem 1.1](https://arxiv.org/abs/1912.11269);
[Thorne, 2022 preprint, adjoint Selmer vanishing](https://arxiv.org/abs/2207.04925).

**Exact contribution of a full trace-field orbit.** 
Put $E=\mathbb Q_\ell(\psi)$, the field of the character values. It is
unramified since the order of $\psi$ is prime to $\ell$.
The archive descends the normalized length and target to unramified
coefficients, so $V$ is an integer whenever finite. Consider any
finite family of semisimple admitted representations with finite local
coefficient fields, consisting of complete, disjoint conjugacy orbits
under ${\rm Gal}(\overline{\mathbb Q}_\ell/E)$. This condition includes
admission of the conjugates at the fixed embedding. For a representative
$\rho_i$, form its full local trace field

$$
L_i=E\bigl(\operatorname{tr}\rho_i(h):h\in G_K\bigr),\qquad
    f_i=[k_{L_i}:k_E],\qquad
    d_i(g)=\operatorname{ord}_{L_i}(\operatorname{tr}\rho_i(g)-t(g)).
$$

At a separating element each $d_i(g)$ is a nonnegative integer.
Characteristic-zero semisimple representations with identical traces
are isomorphic. Thus the orbit has $[L_i:E]$ isomorphism classes,
even when several of them have the same trace at this one mark.
All embeddings preserve the local valuation and fix $t(g)$.
Multiplying $d_i(g)/e(L_i/\mathbb Q_\ell)$ by the orbit size gives

$$
\sum_{\rho\in{\rm Orb}_E(\rho_i)}
              v_\ell(\operatorname{tr}\rho(g)-t(g))
          = f_i\,d_i(g).                                            \tag{D2}
$$

The sum for the chosen family pays (D1) precisely when
$\sum_i f_i d_i(g)\ge\lceil V/2\rceil$. This uses the residue degree
of the full system; the residue degree of the field generated by its
value at $g$ can be strictly smaller.
[Unramified descent for the actual target and normalized length.](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FOneCharU.lean#L75-L95)

**A finite test and the exact mass of a failed residual class.** 
Let $G$ be the joint finite image of the residual systems and the
residual target $1\oplus\bar\Psi\oplus\bar\Psi^{-1}$. Write an element
as $su=us$, with $s$ of order prime to $\ell$ and $u$ of
$\ell$-power order. On each eigenspace of $s$, the operator $u$
is unipotent. Hence the residual trace at $su$ equals that at $s$.
Set $m(s)=\sum_{i:\,\operatorname{tr}\bar\rho_i(s)=\bar t(s)}f_i$.
Then $m(s)\ge\lceil V/2\rceil$ on every prime-to-$\ell$ class is a
sufficient all-mark test. For $V=1,2$ it is also necessary for this
family: at any missed residual class every $d_i$ is zero, and every
such class occurs at separating good primes. Indeed at good primes
the admitted normalized traces have complex absolute value at most
three by purity, whereas the target has absolute value at least
$Q^e-1-Q^{-e}>3$ for large residue norm $Q$.
For a fixed prime-to-$\ell$ class $[s]$ its full mass among good
prime ideals of $K$ is

$$
\frac{\#\{u\in C_G(s): u \text{ has }\ell\text{-power order}\}}
       {|C_G(s)|}.                                                   \tag{D3}
$$

Each conjugate of $s$ has exactly the displayed numerator many
possible commuting $u$'s. Uniqueness of the two parts and Chebotarev
give (D3), including $u=1$. Thus residual coverage need only be
tested once per prime-to-$\ell$ class; densities include every
associated element with unipotent part. Higher required depth can
depend on that part even when the residual traces agree.
[Lenstra--Stevenhagen, Chebotar\"ev's density theorem](https://websites.math.leidenuniv.nl/algebra/chebotarev.pdf);
[separation at good primes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L30-L45).

**A stronger depth for an actual level-seven system.** 
Take $K=\mathbb Q(\sqrt{-11})$, $N=602$, $\ell=19$, the positive
cubic target, and $e=6+18j$, $j\ge0$. Here $E=\mathbb Q_{19}$.
In the verified weight-13 level-seven newform with quadratic nebentypus,
the selected coefficient prime has $a_{31}^2=-4\bmod19$.
The prime $31$ splits in $K$, since $31\equiv9\bmod11$.
Thus a residue-degree-one Frobenius at 31 witnesses this coefficient
on $G_K$. The number $-4$ is a nonsquare in $\mathbb F_{19}$.
After contragredient and cyclotomic normalization the residual
two-dimensional trace is $u\ne0$ with $u^{19}=-u$: the
normalizing scalar is in $\mathbb F_{19}^{\times}$, since the
determinant and cyclotomic value at 31 lie there. The same calculation
holds for the simultaneous residual eigensystems lifted to weights
$2e+1$ in the indicated progression. The seed coefficient and its
ordinary lift are documented by the replay
*marked-trace-compositum.gp* and the associated two-system proof.
[Deligne--Serre, 1974, lifting lemma 6.11](https://numdam.org/articles/10.24033/asens.1277/);
[PARI modular-form and coefficient computation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Modular_forms.html).

Every tame scalar $\alpha$ at 31 in the level-seven family of that
proof has order dividing $42$. If its normalized rank-three trace
$1+\alpha u$ lay in $\mathbb F_{19^a}$ for an odd $a$, then
$\alpha^{19^a-1}=-1$. The exponent is even, so an element of order
dividing $42$ raised to this exponent has odd order. This is impossible.
Consequently the residue degree of the full trace field on $G_K$ is
even. For the untwisted weight-13 seed it is exactly two, since its
coefficient prime already has residue degree two. The admissible
coefficient conjugates come from the conjugate classical newforms and
the conjugate finite twists with the same local restrictions. Formula
(D2) gives at least *two* normalized valuation units wherever this
particular orbit has a residual match, including marks at which its
trace reduces into the ground field. This improves the guaranteed depth
there. The actual positive length in the stated family is one. The
calculation adds no new matched class and leaves the general GD supply
in (D1) unresolved.
