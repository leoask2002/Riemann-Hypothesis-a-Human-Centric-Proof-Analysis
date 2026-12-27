# A slope bound for the unequal tangent weights

Let $S$ be a regular integral projective flat surface over $\mathcal O_K$
with smooth geometrically connected generic curve. Use the compact polarized
abelian family and its corrected tangent eigenblocks $\bar W_i$, with their
Hodge metrics. Omit zero ranks. Write $r_i=\operatorname{rk}W_i$,
$r=\sum_i r_i$, $[u,v]=\widehat{\deg}(uv)$,
$d_i=\widehat c_1(\bar W_i)$, and

$$
x_i=\widehat{\deg}\,\widehat{\operatorname{ch}}^{[2]}(\bar W_i),
 \qquad D_i=\frac{[d_i,d_i]}{2r_i}-x_i .
$$

Both $D_i$ and $x_i$ are invariant under metrized duality, so a flag
presented on the reciprocal dual can use the tangent convention throughout.
The centered discriminant is also invariant under line twists. For $x_i$
use precisely the corrected tangent lattices and metrics of the finite
comparison in the preceding compact scalar chapter, equation (5). Set $B_2=1+2\zeta'(-1)/\zeta(-1)$. Put $S_0=B_2D_C/4+R$, so $\sum_i x_i\ge -S_0$.
Here $D_C=[K:\mathbb Q]\deg_K\det(f_*\Omega^1)$ is the total geometric
Hodge degree and $R$ is the finite lattice cost. The differentials here
are those of the abelian scheme relative to $S$.
[Original generic eigenframe and finite tests](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/IsLieFrames.lean#L25-L78).

Choose a smooth arithmetically nef line $\bar A$ on $S$ with
$e=\deg_K A_K>0$. Write $a=\widehat c_1(\bar A)$, $H=[a,a]\ge0$
and $n=[K:\mathbb Q]e$. For each $i$ take integral generators of
$W_i\otimes A^{m_i}$, $m_i\ge0$, as in the fixed-model generation
argument. Let $b_i$ be the nonnegative part of the logarithm of the
largest operator norm of the dual evaluation
$W_i^\vee\hookrightarrow(A^{m_i})^{N_i}$ over all complex points,
with orthogonal target metric. Set

$$
q_i=-\deg_K\det W_i/e,\qquad P_i=m_iH+nb_i,\qquad
 U_i=P_iq_i-\frac{Hq_i^2}{2r_i}.
$$

The inputs $b_i$ are norms of the chosen generators in the actual metrics.
At the end we give a common choice for all compact tests of a fixed
toroidal model using the sign of the tangent curvature.

**The bound.** 
For arbitrary $t_i\ge0$ and $T=\max_i t_i$, the compact tangent
blocks satisfy

$$
\begin{aligned}
 x_i&\le U_i,\qquad [d_i,d_i]/(2r_i)\le U_i,                       \tag{HI1}\\
 -\sum_i t_i x_i&\le TS_0+\sum_i(T-t_i)U_i,                        \tag{HI2}\\
 \sum_i t_iD_i&\le TS_0+
    \sum_i\left\{t_i\frac{[d_i,d_i]}{2r_i}+(T-t_i)U_i\right\}
    \le T\left(S_0+\sum_i U_i\right).                               \tag{HI3}
\end{aligned}
$$

If $m_i\le m_1$ and $b_i\le b_1$, the last expression is at most

$$
T\left[S_0+
  \left(m_1\frac{H}{n}+b_1\right)D_C
  -\frac{H}{2r}\left(\frac{D_C}{n}\right)^2\right].               \tag{HI4}
$$

The signed contribution to the flag height has the lower bound obtained by
multiplying (HI3) by $-\delta(a_{\rm fl}+1)(a_{\rm fl}+2)$, where
$a_{\rm fl}$ is the flag dimension. Only complementary weights
$T-t_i>0$ in (HI2) need an upper bound on a second character. For any
such block with semistable generic fiber, one can replace $U_i$ there
by $[d_i,d_i]/(2r_i)$ by arithmetic Bogomolov. This also applies to
the first upper bound in (HI3).

In fact $0\le q_i\le r_i m_i$: the determinant of the generated
$W_i\otimes A^{m_i}$ has nonnegative generic degree. Consequently
$D_C\le r m_1 n$, and the quadratic
$m_1 v-v^2/(2r)$ is at most $r m_1^2/2$ on $0\le v\le r m_1$.
With $J_P=\sum_{p\in P}\log(p)/(p-1)$, $B_2^+=\max(0,B_2)$, and
the finite comparison $R=nr(m_0\log\mathrm{rd}(F)/2+m_1J_P)$, (HI4)
has the fully numerical form

$$
\sum_i t_iD_i\le Tr\left\{\frac{m_1^2}{2}H+
 n\left[\frac{m_0}{2}\log\mathrm{rd}(F)+
 m_1\left(J_P+b_1+\frac{B_2^+}{4}\right)\right]\right\}.          \tag{HI6}
$$

At fixed model, ranks and weights, the right-hand side is additive
over compact test surfaces with positive cycle multiplicities and common
generators. It suffices to bound the total polarization height and
degree of their sum. This makes (HI6) applicable to cuts whose
individual components have different heights.

**Proof of the block estimates.** 
Fix $W=W_i$. Its generic dual is a quotient of the Hodge bundle
$f_*\Omega^1$. On each compact complex curve this bundle is the
$F^1$ of a polarized weight-one variation. Griffiths' curvature
formula makes it semipositive. Every subbundle of the tangent therefore
has nonpositive degree, by the curvature formula for the dual subbundle
or by applying quotient positivity to its dual. In particular the
largest slope of $W_K$ is nonpositive. The argument uses the
algebraic generic bundle, so the vertical gauge does not change its
conclusion.
[Fujino--Fujisawa, Lemma 2.8 and Corollary 1.2 (2019)](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/2019/0026/0005/MRL-2019-0026-0005-a006.pdf#page=6).

Extend the Harder--Narasimhan filtration of $W_K$ by saturation in
$W$, using intersection with its rational subspaces. Its torsion-free
successive factors $Q_j$ restrict to the original semistable quotients
on the generic curve. Characteristic zero and uniqueness give descent of
the geometric filtration. Equip each factor with the induced subquotient
metric. Put $s_j=\operatorname{rk}Q_j$, $d_j'=\widehat c_1(\bar Q_j)$,
$h_j=[a,d_j']$, and $\beta_j=\deg_K\det Q_j/(s_je)$.
Then $0\ge\beta_1\ge\cdots\ge\beta_\ell$,
$\sum_jd_j'=d_i$ and $\sum_j s_j\beta_j=-q_i$.
[Moriwaki (1994), Corollary B, including generic semistability](https://arxiv.org/pdf/alg-geom/9404003#page=2).

Arithmetic Bogomolov gives $x(Q_j)\le[d_j',d_j']/(2s_j)$.
For an induced-metric exact sequence, the Bott--Chern term in the
degree of the second character of the middle sheaf is nonpositive.
This applies to the coherent factors with their full arithmetic
classes, including lengths at closed points. Thus $x_i\le\sum_jx(Q_j)$.
The generic degree of $d_j'/s_j-\beta_j a$ is zero. Its square
has nonpositive arithmetic degree by the arithmetic Hodge index theorem.
Expanding gives

$$
x_i\ \le\ \sum_j\left(\beta_j h_j-\frac{H}{2}s_j\beta_j^2\right).
                                                                    \tag{HI5}
$$

[Naumann, Lemma 4 (2005)](https://arxiv.org/pdf/math/0508641#page=4);
[the Bott--Chern sign and rank-one point lengths](https://arxiv.org/pdf/math/0508641#page=8);
[Moriwaki, Lemma 1.1.1 and the degree-zero index inequality](https://arxiv.org/pdf/alg-geom/9404003#page=3).

For every suffix of the filtration let $J$ denote its torsion-free
quotient of $W$, of rank $s$. Its dual injects into $W^\vee$
isometrically over the complex curves. A nonzero coordinate minor of
the induced map to $(A^{m_i})^{N_i}$ gives a section of
$A^{s m_i}\otimes\det J$, extending from codimension one by normality.
Its norm is at most $\exp(sb_i)$ by the exterior operator norm. Rescale
the target line norm by $\exp(-sb_i)$. The section now has an effective
arithmetic divisor. Intersecting with the arithmetically nef $a$, the
constant metric change contributes $sb_i n$, hence
$[a,\widehat c_1(J)]\ge-sP_i$. This also holds for $J=W$.
One can use the sharper signed average

$$
b_i^{\rm av}=n^{-1}\sum_\sigma\int_{S_\sigma}
                   \log\|\iota_i(z)\|_{\rm op}\,c_1(\bar A),
  \qquad \iota_i:W_i^\vee\hookrightarrow(A^{m_i})^{N_i}.
$$

Indeed the arithmetic section formula adds the nonnegative $A$-height
of the minor's effective divisor to the integral of minus its log norm.
That integral is at least $-sn b_i^{\rm av}$ by the pointwise exterior
norm bound. This proves the suffix inequality with $b_i^{\rm av}$.
[Gillet--Soul\'e,
arithmetic intersection theory (1990)](https://www.numdam.org/item/PMIHES_1990__72__93_0/).

Write $v_j=-\beta_j$, $v_0=0$. The coefficients $v_j-v_{j-1}$
are nonnegative. The suffix inequalities yield

$$
-\sum_j v_jh_j
   =-\sum_{k=1}^{\ell}(v_k-v_{k-1})\sum_{j\ge k}h_j
   \ \le\ P_i\sum_j s_jv_j=P_iq_i .
$$

Cauchy--Schwarz gives $\sum_j s_j\beta_j^2\ge q_i^2/r_i$.
These two bounds prove the first half of (HI1). For its second half,
apply the same degree-zero index inequality to
$d_i/r_i+(q_i/r_i)a$ and use $[a,d_i]\ge-r_iP_i$.

Finally,
$-\sum_i t_ix_i=-T\sum_i x_i+\sum_i(T-t_i)x_i$.
This proves (HI2) and (HI3). The generic direct-sum identity gives
$\sum_iq_i=D_C/n$. Applying Cauchy--Schwarz once more yields (HI4).
If $D_C=0$, every $q_i=0$; (HI1) gives nonpositive upper bounds
for both block quantities. On a generically contracted test where the
generating line has $e=0$ and the blocks pull back from a point, the
generic blocks are constant and semistable of degree zero. Arithmetic
Bogomolov and Hodge index then give $x_i\le[d_i,d_i]/(2r_i)\le0$
directly, so (HI2)--(HI3) hold there with $U_i=0$.

**One generator bound for all compact tests of a fixed model.** 
Suppose the chosen generators extend holomorphically to the projective
common model, the metric of its $A$ is smooth there, and on a compact
smooth complex resolution the Hodge metric of the tangent eigenbundle
has logarithmic growth in extending frames along a normal-crossings
boundary. These are finite-model and metric-extension hypotheses; the
earlier comparison of the canonical automorphic extension with the
released frames is precisely where the latter hypothesis enters.
[Harris--Zucker,
§3.2](https://www.numdam.org/item/10.24033/asens.1695.pdf#page=40); [Burgos Gil--Kramer--K\"uhn, Theorems 6.2--6.3](https://www.mathematik.hu-berlin.de/~kramer/doc_math_version.pdf#page=87).

In a local frame of $A^{m_i}$ write a generator as a holomorphic tangent
section $v$ times that frame. On the open variety $u=\log\|v\|_{\rm Hdg}$
is plurisubharmonic, allowing $-\infty$ at its zeros. This follows from
Griffiths seminegativity of the tangent metric. In a punctured coordinate
polydisc the growth hypothesis implies
$u\le C+C\sum_{j\le k}\log\log(1/|z_j|)$ after shrinking.
Fix the other nonzero coordinates. For each $\epsilon>0$,
$u+\epsilon\log|z_j|$ tends to $-\infty$ from above at the puncture.
The subharmonic maximum principle on radii up to $\rho<1$, followed by
$\epsilon\downarrow0$, bounds $u$ by its supremum on $|z_j|=\rho$.
Iterate over the $k$ boundary coordinates. The resulting distinguished
torus, with the remaining coordinates in a smaller closed polydisc,
lies in a compact subset of the interior. Its maximum is finite. The
smooth $A^{m_i}$-frame is bounded there and throughout the chart.
Finitely many charts bound every generator on the entire open model.
The dual evaluation operator norm is at most the square root of the
sum of their squared norms. This supplies a common $b_i$ on all
admissible compact curves pulled back from that model with these
metrics and generators, irrespective of their distance to the boundary.
Across changing input models one must still control those interior
maxima, the twists, $D_C$, $R$, and the normalized height $H/n$.
