# From the terminal surfaces to the higher-dimensional root

On a horizontal source cycle $Z$ of absolute dimension $e+2$, let
$\Lambda=\widehat c_1(\det\bar E)$ for the total cotangent Hodge bundle
and let $\Delta=\sum_i t_iD(\bar W_i)$, with the corrected blocks,
nonnegative weights and centered discriminants of the terminal estimate.
Write $\langle P\rangle_Z$ for an unnormalized arithmetic degree.
Use the canonical Hodge endpoint. Assume the established comparison of
the integral models and metrics on the cycle, and the log-singular
intersection and divisor formulas on it and its admissible cuts.
In particular all products below must restrict to the named classes
on the terminal surfaces. Positivity is needed only for ordinary
curvature forms on the abelian interior; the numerical formulas at the
boundary use those intersection hypotheses.

**Curvature in both directions.** 
Let $Q_i=W_i^\vee$ on the complex interior, with the quotient Hodge
metric. Set $q_i=c_1(Q_i)$ and $d=\omega(\Lambda)=\sum_i q_i$.
The cotangent Hodge bundle is Griffiths semipositive and each $Q_i$
is an orthogonal holomorphic summand. Thus $q_i\ge0$. Duality
preserves the centered discriminant. For $r_i=r>1$, the second
Segre form in the quotient convention satisfies

$$
s_2=q_i^2-c_2(Q_i)=p_*c_1(\mathcal O_{\mathbb P(Q_i)}(1))^{r+1}
      =\binom{r+1}{2}\int_{\mathbb P^{r-1}}\alpha_v^2\,d\nu(v).
$$

Here $\nu$ is the invariant probability measure and $\alpha_v$ the
curvature Rayleigh form on horizontal directions. In a normal frame,
the tautological curvature is the sum of vertical Fubini--Study and
horizontal Rayleigh forms at the point; the displayed coefficient
selects the $r-1$ vertical factors. For each $v$,
$0\le\alpha_v\le q_i$, and $\int\alpha_v\,d\nu=q_i/r$.
Consequently $0\le s_2\le (r+1)q_i^2/2$.
Fagioli's positivity theorem for $c_2$ improves the upper bound to
$s_2\le q_i^2$ in the weak order tested on complex two-planes.
Since $\omega(D)=(r+1)q_i^2/(2r)-s_2$, it follows that

$$
-k_-d^2\le\omega(\Delta)\le k_+d^2,\qquad
 k_\pm=\max_{r_i>1}\frac{t_i(r_i\pm1)}{2r_i}.                    \tag{RC1}
$$

The empty maximum is zero. Indeed $\sum_i q_i^2\le d^2$ by positivity
of the cross terms; a line has zero discriminant. Weak positivity
suffices after restriction to a cycle and multiplication by any
product of semipositive $(1,1)$-forms.
[Griffiths, §5](https://www.numdam.org/item/PMIHES_1970__38__125_0.pdf#page=17);
[Diverio--Fagioli, Theorem 3.5](https://arxiv.org/abs/2009.14587);
[Fagioli, Theorem 2.2](https://arxiv.org/pdf/2012.12815#page=10).

**Successive small cuts.** 
The original $\lambda$ is the determinant of the pullback of the
semiabelian cotangent. Its metric $\lambda(R)$ is the determinant
of the corresponding cutoff metric. The projective map pulls back
$\mathcal O(1)$ to an algebraic power $\lambda^a$, $a>0$.
Let $C$ be the arithmetic first class of $\lambda$ with the
$a$-th root of this pullback Fubini--Study metric, and $c=\omega(C)$.
Include any constant normalization of that metric in $C$. Use the
proper cut sections of sup norm at most one in this metric at each
node. For a terminal occurrence $T$, let $w_T$ be the product along
its path of the child multiplicity divided by the power of $\lambda$
used in that cut. This retains repeated leaves and vertical components.
[Cotangent, determinant metric at line 131, underlying determinant at lines 143--145, and projective power](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/IsHtFunGenericIff.lean#L102-L158);
[good cycles and cuts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/IsHtFunGenericIff.lean#L162-L182);
[divisor multiplicities in the recursion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/VandermondeValueTendstoChern.lean#L36-L79).

Put $\Gamma=k_+\Lambda^2-\Delta$. At a cut by $s\in\lambda^m$
with $j\ge1$ powers of $C$ remaining, the parent value of
$\Gamma C^j$, multiplied by $m$, equals the sum of the child
values of $\Gamma C^{j-1}$ plus the integral of
$-\log\|s\|\,\omega(\Gamma)c^{j-1}$ over all complex fibers.
The last term is nonnegative by (RC1). Induction therefore gives

$$
\langle\Delta C^e\rangle_Z\le k_+\langle\Lambda^2 C^e\rangle_Z+
              \sum_T w_T\langle\Delta-k_+\Lambda^2\rangle_T .     \tag{RC2}
$$

The proof uses no positivity of the finite arithmetic class $\Gamma$.
On a vertical branch there is no archimedean integral.

**The terminal contributions.** 
On a good horizontal terminal surface put
$d_T=[K:\mathbb Q]\deg_K\det E_K$, using its coefficient field and
dividing by any alteration degree in the pushforward. In a symplectic
period frame with $Y=\operatorname{Im}\tau$, the source tangent
metric is $\pi Y^{-1}$. The squared determinant cotangent norm on
the coordinate volume form is $\pi^{-g}\det Y$, for abelian
dimension $g$. The metric in Autissier's normalization of Bost's
bound gives $\det Y$. Hence the source height of a horizontal point
is the stable Faltings height in that normalization plus
$(g/2)\log\pi$. The extension over its normalized number ring is
an abelian scheme on the good terminal, so its invariant differential
lattice gives the stable height without a bad-reduction correction.
By Bost it is at least $-b_g$, $b_g=(g/2)\log(2\pi)$.
The line obtained by multiplying the source norm by $e^{-b_g}$ has
nonnegative horizontal heights, semipositive curvature, and
nonnegative degrees on vertical curves by the projective-power map.
It is arithmetically nef and its square has nonnegative degree.
Expanding the constant metric shift yields

$$
\langle\Lambda^2\rangle_T\ge-2b_gd_T .          \tag{RC3}
$$

Together with either terminal discriminant upper bound this controls
the entire summand of (RC2) on $T$.
[Source polarized metric](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/ExistsFlagModelHermSum.lean#L455-L468);
[Autissier, Theorem 3.1 and the metric normalization](https://arxiv.org/pdf/1104.5644#page=5);
[Gaudron--R\'emond, proof of Bost's bound, Corollary 8.4](https://ems.press/content/serial-article-files/43351#page=58).

On a vertical terminal surface $T$ over a finite residue field, assume
that both $W_i\otimes A^{m_1}$ and $W_i^\vee\otimes A^{m_2}$
are globally generated there for a common line $A$. For
$Q=W_i\otimes A^{m_1}$, write $x=c_1(Q)$ and $r=r_i$.
Both $x$ and $r(m_1+m_2)c_1(A)-x$ are nef, being determinants
of generated bundles. Hence $x^2\le r^2(m_1+m_2)^2 A^2$ in
degree. The tautological quotient on $\mathbb P(Q)$ is generated,
so its top degree, $\deg_T s_2(Q)$, is nonnegative even on a
singular integral surface. Invariance under line twist gives

$$
\deg_T D(W_i)\le \frac{r(r+1)}2(m_1+m_2)^2\deg_T A^2 .           \tag{RC4}
$$

Rank-one terms can be discarded. Here $\deg_T\lambda^2\ge0$ by
the same projective-power identification. Multiply the resulting
vertical upper bound by the logarithm of the residue-field size
and the branch multiplicity in (RC2). A fixed-model dual generating
twist exists for locally free blocks and a relatively ample $A$;
its effective size in moving models is a separate input.

**Restoring every source determinant metric.** 
For $e>0$ put $y=\log(\|\cdot\|_{\rm Hodge}/\|\cdot\|_{\rm FS})$
on the common line $\lambda$, with ordinary norms, and
$P_e=\sum_{j=0}^{e-1}d^j c^{e-1-j}$. The metric-change formula,
with all embeddings counted, gives
$\langle\Gamma(C^e-\Lambda^e)\rangle_Z
 =\sum_\sigma\int_{Z_\sigma}y\,\omega(\Gamma)P_e$.
Since $0\le\omega(\Gamma)\le(k_++k_-)d^2$, the upper bound for
the fully Hodge-metrized root is

$$
\begin{aligned}
 \langle\Delta\Lambda^e\rangle_Z
 \le{}& k_+\langle\Lambda^{e+2}\rangle_Z
       +\sum_T w_T\langle\Delta-k_+\Lambda^2\rangle_T\\
     &+(k_++k_-)\sum_\sigma\int_{Z_\sigma}\max(y,0)\,d^2P_e .
 \end{aligned}                                                     \tag{RC5}
$$

For $e=0$ the integral is zero. This comparison is at the canonically
identified Hodge limit under the stated log-singular calculus. The
pointwise curvature inequalities need not hold at a finite interpolant.
[Burgos Gil--Kramer--K\"uhn, §5.1, metric change](https://www.mathematik.hu-berlin.de/~kramer/doc_math_version.pdf#page=80).

There is a scalar alternative on any fixed model where the determinant
of the tangent metric is bounded above in extending frames, as in the
preceding maximum-principle argument. Then $y\ge-b$ for some fixed
$b\ge0$. Write $v_Z=[K:\mathbb Q]\deg_{Z_K}(\lambda^{e+1})$.
Since $\max(y,0)\le y+b$, the integral sum in (RC5) is at most

$$
\langle\Lambda^2(C^e-\Lambda^e)\rangle_Z+b e\,v_Z .
$$

Here the metric-change identity is applied to $\Lambda^2$, and
each mixed product of $d,c$ of top degree has mass $v_Z$.
Thus the remaining root inputs can be expressed using only total
determinant heights and a fixed-model comparison constant, or directly
by the single positive logarithmic moment in (RC5). The argument for
(RC2) also works with a different cutting line; (RC5) uses the verified
equality of the underlying algebraic lines on the source component.

**The actual stage with a rank-one tail.** 
At the last intermediate stage each pair $(\tau,\bar\tau)$ has ranks
$(p,1)$. Write $t_\tau$ for its head weight. The line discriminant
vanishes identically, so assigning that same weight to its tail
preserves the arithmetic class $\Delta$. On the polarized complex
interior write $q_\tau$ for the common first Chern form of the two
cotangents. To see the equality, split the flat $\tau$-summand into
its Hodge subbundle and quotient $Q_{\bar\tau}^\vee$. Its two diagonal
curvatures are minus the two products of the off-diagonal connection
one-forms in opposite orders. Their traces are negatives by graded
cyclicity; dualizing the quotient reverses that sign. The same cyclic
move across three one-forms gives opposite second characters of the
two cotangents, since duality preserves the second character. Thus

$$
0\le\omega(\Delta)
     =\sum_\tau\frac{t_\tau}{2}(1+p^{-1})q_\tau^2
     \le k d^2,\qquad
  k=\frac18\max_\tau t_\tau(1+p^{-1}),\qquad d=2\sum_\tau q_\tau .
                                                                    \tag{RC6}
$$

These are equalities of ordinary forms, together with the one
arithmetic equality furnished by the vanishing line discriminant.
[Source stage ranks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/NumbersLemmas.lean#L376-L377);
[period-matrix calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/BlockCurvaturePeriodFormula.lean#L32-L94).

With the fixed-model bound $y\ge-b$, (RC6) eliminates both the root
Hodge height and the logarithmic moment. Indeed
$\langle\Delta(\Lambda^e-C^e)\rangle_Z=-\sum_\sigma\int y\,\omega(\Delta)P_e
\le b k e v_Z$, and
$\langle(\Lambda^2-C^2)C^e\rangle_Z
=-\sum_\sigma\int y(d+c)c^e\le2b v_Z$.
Apply (RC2) with $k$, then (RC3) on horizontal terminals and
$\deg_T\lambda^2\ge0$ on vertical ones. Proper cutting on the generic
fiber gives $\sum_{T\ {\rm horiz}}w_T d_T=v_Z$. The result is

$$
\langle\Delta\Lambda^e\rangle_Z
 \le k\big\{\langle C^{e+2}\rangle_Z+[(e+2)b+2b_g]v_Z\big\}
                         +\sum_Tw_T\langle\Delta\rangle_T .          \tag{RC7}
$$

The terminal sum itself admits a bound on the root. Write (HI6) as
$\langle\Delta\rangle_T\le U_H\langle a^2\rangle_T+
 V_H[K:\mathbb Q]\deg_{T_K}A$ on the horizontal terminals, with
$a=\widehat c_1(\bar A)$ for a common arithmetically nef auxiliary
polarization. Write $U_V=\sum_{r_i>1}t_i r_i(r_i+1)(m_1+m_2)^2/2$
from (RC4), and $U=\max(U_H,U_V)$. The algebraic twists, metric
bounds and integral identifications must hold for this same model.
Applying the small-cut formula to $a^2$, whose curvature is
nonnegative, and taking generic degrees gives

$$
\sum_Tw_T\langle\Delta\rangle_T
 \le U\langle a^2 C^e\rangle_Z
       +V_H[K:\mathbb Q]\deg_{Z_K}\!\left(A\,\lambda^e\right).     \tag{RC8}
$$

Equations (RC7)--(RC8) involve smooth reference heights, geometric
degrees and the specified fixed-model constants. The cancellation in
(RC6) uses the last stage. At an earlier stage a second-character
contribution proportional to the difference of the two weights
can survive with either sign.
