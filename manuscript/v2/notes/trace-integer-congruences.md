# Every separating mark at two auxiliary quadratic fields

Fix $N=602$, $\ell=19$ and $e=6+18j$, $j\ge0$.
Take the primitive cubic character $\psi$ of conductor $301=7\cdot43$
whose value on the generator $3$ of each local unit group reduces to
$7\bmod19$. Use its Teichm\"uller lift in $\mathbb Z_{19}$.
The audited strict Selmer length over $\mathbb Q$ is one throughout this
progression. At each of the two comparison fields below, the full
marked inequality holds for every separating element of $G_K$, at
every one of these weights. The two fields realize different alternatives
in the definition.
[Exact length and class-group certificate](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-3/positive-depth.md);
[The two alternatives, separation and normalized valuation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L47-L57).

**The Eisenstein congruences.** 
Write $D=\operatorname{disc}(K)$, $\delta_D=(D/\cdot)$,
$f=301|D|$, and let $\omega$ denote the mod-19 cyclotomic
character. The Bernoulli values below are residues modulo 19 in
the fixed embedding.

$$
\begin{array}{r|r|r|cc|l}
 D & f & h_K&B_{7,\delta_D\bar\psi}&B_{13,\delta_D\bar\psi^2}
       &\text{construction}\\ \hline
 -11 &3311 &1&11&6&\text{previous comparison}\\
 -179&53879&5&0&4&\text{rank-three adjoint}\\
 -183&55083&8&5&0&\text{rank two and a fixed line}
\end{array}
$$

For an explicit finite evaluation, take the usual Bernoulli numbers
$B_i$ with $B_1=-1/2$. For $k=7,13$ put $s=(k-1)/6$ and,
at $a$ prime to $f$, put $L(a)=\log_3(a\bmod7)+\log_3(a\bmod43)$,
using discrete logs in the respective unit groups. Each table entry is

$$
\sum_{\substack{1\le a<f\\ (a,f)=1}}
  \left(\frac{a}{|D|}\right)7^{sL(a)}
  \sum_{i=0}^k {k\choose i}B_i f^{\,i-1}a^{k-i}\pmod {19}.
$$

Quadratic reciprocity gives the displayed Jacobi symbol for these three
odd fundamental discriminants. All denominators are units at 19.
As an independent check, accumulate the power moments over
$\mathbb Q(\zeta_3)$ before reduction. In the basis $1,\zeta_3$,
the weight-seven pairs modulo 19 are $(3,12),(17,3),(2,14)$ in
table order. The weight-thirteen pairs are $(14,7),(15,12),(10,4)$.
Evaluation at $\zeta_3=7$ gives the displayed columns.
The class numbers follow by counting reduced forms
$(a,b,c)$ with $b^2-4ac=D$, $|b|\le a\le c$, $a\le\sqrt{|D|/3}$,
taking $b\ge0$ on the usual boundary. The greatest common divisor of
$D$ and $602\cdot19$ is one. The quadratic fields each ramify at a
prime outside $19\cdot301$, so none is contained in the field of
$\omega$ and the tame character. Together with even parity and
$18\nmid 2e$, these checks give the source hypotheses on $K,e,\psi$.
[Quadratic discriminant, class number and disjointness in GD](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L8-L21).

For each zero entry take $\eta=\delta_D\psi^s$.
It is odd, primitive of conductor $f$, and $19\nmid\varphi(f)$.
Billerey--Menares, Theorem 1, applies in seed weight $k$, since
$19>k+1$. Vanishing of $B_{k,\bar\eta}$ realizes the residual
semisimplification $1\oplus\bar\eta\omega^{k-1}$ by a cuspidal
eigensystem of weight $k$ at level $f$. Its Eisenstein reduction
has $T_{19}=1$, since the other term in the good Hecke eigenvalue is
$\eta(19)19^{k-1}$. The eigensystem lifts to a characteristic-zero
ordinary eigenform. Projection to the indicated diamond character is
integral, and its primitive conductor forces the newlevel to be $f$.
Multiply a normalized cusp eigenform by $E_{18}^{sj}$:
$E_{18}\equiv1\bmod19$, and the good-prime determinant exponent
changes by $18sj$. The Fourier expansion stays a simultaneous
residual eigenvector including $T_{19}$ and the bad-prime operators.
The lifting lemma on the integral cusp lattice thus furnishes, at
each $j$, a normalized ordinary newform $F$ of weight $se+1$,
with the same tame character and

$$
\bar r_F^{\,ss}=1\oplus\bar\eta\omega^{se}.
$$

Here $r_F$ is the arithmetic normalization. The small-weight
hypothesis of the Eisenstein theorem is used only at $j=0$.
[Billerey--Menares, Thm. 1 and its proof](https://arxiv.org/pdf/1604.01173#page=3);
[Deligne--Serre, Lemma 6.11](https://publications.ias.edu/sites/default/files/Number24.pdf).

**The adjoint over $\mathbb Q(\sqrt{-179})$.**

Put $R=\operatorname{Ad}^0(r_F)|_{G_K}$ for $s=1$. The
characteristic-zero representation $r_F$ is irreducible and its
projective image is infinite by the distinct ordinary inertial weights.
A dihedral projective image would give a quadratic self-twist, which
would persist on the residual pair. Its two characters have ratio of
order three on 19-inertia and cannot be interchanged by a quadratic
twist. The projective Zariski closure is therefore $\mathrm{PGL}_2$:
a proper infinite irreducible subgroup normalizes a torus. This
connected closure is preserved on restricting to $K$, so $R$
is irreducible. The Gelbart--Jacquet cuspidal adjoint stays cuspidal
after quadratic base change. The exceptional self-twist by $\delta_D$
would change its central character by $\delta_D^3\ne1$.
The resulting transfer is regular, self-dual and conjugation invariant.
Its geometric eigenvalue ratios are unchanged as a multiset by inversion.
The twist $R\kappa^{-1}$ supplies the factor of the place norm in
the source attachment convention.
[Gelbart--Jacquet, §9, Thm. 9.3](https://www.numdam.org/item/ASENS_1978_4_11_4_471_0/);
[Arthur--Clozel, Ch. III, Thm. 4.2](https://www.jstor.org/stable/j.ctt1bd6kj6);
[Rank-three normalization and levels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AfStmt.lean#L26-L30).

Each $q\mid f$ occurs to exponent one in both conductor and
nebentypus. The local parameter is principal series with zero
monodromy and inertia $1,\eta_q$. Its two unitary-normalized
inducing characters have modulus one: unitarity identifies the
inverse and conjugate multisets, and the distinct inertial
restrictions prevent an interchange. At other finite places the
normalized spherical parameters have modulus one by purity,
using an auxiliary coefficient prime to read the smooth component at 19.
Over $K$, the quadratic factor at 179 disappears. The remaining
adjoint inertia $1,\psi^{\pm1}$ at 7 and 43 factors through
$\mathbb Q(\mu_{602})$. The crystalline ordinary flag on $r_F$
has upper inertia $\kappa^e$ and trivial quotient on inertia. Its
adjoint flag on the upper nilpotent line and upper triangular
traceless plane has ordered inertia $\kappa^e,1,\kappa^{-e}$.
All weight differences avoid one even after comparison of equal positive
powers. The unitary local characters and their base changes give the
common centered smooth window $t=0$ for the adjoint in the required
attachment. Strong multiplicity one applies to any other cuspidal
attachment. These verify the additional ordinary flag and local
window clauses.
[Carayol, pp. 409--414](https://archive.numdam.org/articles/10.24033/asens.1512/);
[Powered flag and smooth window](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/WeakOfAtt.lean#L15-L24).

**The fixed middle line over $\mathbb Q(\sqrt{-183})$.**

For $s=2$ use $W=\psi\kappa^e r_F^\vee$ over $\mathbb Q$
and $R=1\oplus W|_{G_K}$, with the trivial line in the middle.
Then $\det W=\delta_D$, a finite weight-zero character. The
representation $W\kappa^{-e}$ attaches in the geometric convention
to the newform associated with $F\otimes\psi^{-1}$. The dual reverses
the ordinary filtration, giving upper inertial weight $+e$ after
centering and lower weight $-e$. At the tame places the two
inertial characters of $W$ are the restrictions of
$\psi,\psi\eta^{-1}$, both of conductor dividing $N|D|$. This
verifies the required cyclotomic inertia even when the newform twist
raises the Artin conductor exponent. For each quadratic CM restriction
on which $W$ is irreducible, its cyclic base change is cuspidal.
An exceptional induction from that field would have reducible
restriction. The two smooth principal-series characters base change
by the local norm and retain unit modulus in unitary normalization.
Converting to the rank-two attachment gives the common smooth window
center $-1/2$ at every finite place. The differences $0,\pm 2e$
exclude a coefficient-place cyclotomic link after every positive power,
also after quadratic restriction. This verifies the universal local
condition in the rank-two alternative.
[Langlands, *Base Change for GL(2)*, §2](https://publications.ias.edu/sites/default/files/base-change-for-gl2_rpl_2.pdf#page=16);
[Type II, including its geometric twist and middle entry](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/AutomorphyDescent/AutNewformW.lean#L10-L16).

**Valuation at every mark.** 
Put $\Psi=\kappa^e\psi|_{G_K}$. For the adjoint the residual ratio
on $G_K$ is $\bar\Psi$. In the second construction the two residual
characters of $W|_{G_K}$ are $\bar\Psi,\bar\Psi^{-1}$.
Consequently, on *every* group element the trace of $R$ reduces
to that of $1\oplus\Psi\oplus\Psi^{-1}$. At a separating $\sigma$
write $a=\operatorname{tr}R(\sigma)$ and
$t=1+\Psi(\sigma)+\Psi(\sigma)^{-1}\in\mathbb Z_{19}$.
Take one coefficient conjugate packet for each embedding of
$\mathbb Q_{19}(a)$ over $\mathbb Q_{19}$. The above local and
automorphic checks apply to the conjugate newforms with the prescribed
comparison embedding, and the distinct traces give nonisomorphic
packets. Their total normalized valuation is

$$
v_{19}\!\left(N_{\mathbb Q_{19}(a)/\mathbb Q_{19}}(a-t)\right)
   \ \ge\ 1,
$$

since $a-t$ is nonzero in the maximal ideal. The required lower
bound is $V_n/2=1/2$. This proof allows ramification in the Hecke
field at higher weights. A residual congruence alone does not give
arbitrarily large normalized length. The same method handles other
eligible tuples when their seed, local conditions and required depth
are separately verified. For $D=-11$ the two primitive Bernoulli
residues are nonzero. A CM ordinary family there also faces the
existing local obstruction: every negative odd fundamental
discriminant supported on $7,11,43$ is nonsquare at 19. Changing
the comparison field changes the local admission test, so the original
all-mark problem over $\mathbb Q(\sqrt{-11})$ remains open.
[Earlier fixed-field Bernoulli and CM tests](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/reconstruction-v3-4/all-marks.md).
