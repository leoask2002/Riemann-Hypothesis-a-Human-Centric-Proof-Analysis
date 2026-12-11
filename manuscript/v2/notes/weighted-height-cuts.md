# Good cuts of unit norm and the sum of terminal heights

Fix a source model over the ring of integers of a number field $K$.
Write $I:X\to\mathbb P^N_{\mathcal O_K}$ for its projective-space
map and $\lambda$ for its algebraic Hodge determinant. The data include
an integer $a>0$ and an isomorphism $I^*\mathcal O(1)\simeq\lambda^a$.
Give $\lambda$ the metric obtained by transporting the Fubini--Study
metric and taking its positive $a$-th root. Denote this auxiliary
metrized line by $\bar C$. The construction below uses the original
algebraic cuts and determines the direction in which their arithmetic
heights can be bounded.
[Source Hodge determinant](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/IsHtFunGenericIff.lean#L143-L150);
[projective-space map, good cycles and cuts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/IsHtFunGenericIff.lean#L162-L182).

**One section avoids every prescribed point.** 
For every finite set $S$ of scheme points of
$\mathbb P^N_{\mathcal O_K}$, there are arbitrarily large $r>0$
and integral homogeneous polynomials of degree $r$ nonvanishing on
$S$ and of Fubini--Study sup norm exactly one. To construct one,
choose a closed specialization $y_x$ of each $x\in S$.
These points have finite residue fields since $\mathbb P^N_{\mathcal O_K}$
is of finite type over $\mathbb Z$.
Nonvanishing at $y_x$ suffices because the zero locus is closed.
[Stacks Project,
Proposition 10.35.19, the Jacobson property and closed residue fields](https://stacks.math.columbia.edu/tag/00GB).

Take any even positive multiple $M$ of all $|\kappa(y_x)|-1$, and
put $r=(N+1)M$. For nonempty $J\subset\{0,\ldots,N\}$ put
$j=\min J$, and form

$$
u_J=X_j^{M(N+2-|J|)}\prod_{i\in J\setminus\{j\}}X_i^M,\qquad
 P_M=\sum_{J\ne\varnothing}(-1)^{|J|-1}u_J.               \tag{CUT1}
$$

Each monomial has degree $r$ and support $J$. At a representative
of $y_x$ with coordinates in its residue field and support $J_x$,
$u_J=1$ exactly for $J\subset J_x$, and $u_J=0$ otherwise.
Inclusion--exclusion gives $P_M(y_x)=1$ in these coordinates,
in every characteristic. Over $\mathbb C$, the monomials
$|u_J(z)|$ are distinct monomials in the variables $|z_i|^2$.
They occur with coefficients at least one in
$(\sum_i|z_i|^2)^{r/2}$, since every exponent in $u_J$ is even.
The triangle inequality therefore gives

$$
|P_M(z)|\le\Big(\sum_i|z_i|^2\Big)^{r/2}.
$$

At every coordinate vector equality holds. On the projective line
the construction gives $X^{2M}+Y^{2M}-X^MY^M$; at $(1:1)$
the cross term gives nonvanishing even above $2$.
Two related historical constructions are interpolation with prescribed
values on a finite subscheme and arithmetic Bertini
with small integral sections under arithmetic ampleness.
[Poonen (2004), Lemmas 2.1 and 5.3, over a field and over the integers](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n3-p06.pdf);
[Charles (2021), arithmetic Bertini](https://smf.emath.fr/publications/amplitude-arithmetique-et-theoreme-de-bertini).

**The actual cutting conditions.** 
At a good node $Z=\overline{\{z\}}$, the source excludes $I(z)$
and the images of generic points of the irreducible components of
$Z\cap\partial X$. Its subsequent argument uses only that these
points belong to the nonvanishing open and that the cut is its
inverse image. Thus $s=I^*P_M$, transported along the given
isomorphism, is a source cut of $\lambda^m$ with $m=ar$ and
$\sup\|s\|_{\bar C^m}\le1$. Every component with positive divisor
multiplicity is good at the next level, including components in
special fibers. One may choose a single polynomial for all nodes at
a fixed level by taking the finite union of their excluded sets.
At level zero the image of the boundary intersection must have
dimension at most $-1$, so the entire terminal surface lies in
the abelian locus.
[Pullback power and finite avoidance](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/DimClosureOfCoheightField.lean#L141-L175);
[dimension and boundary of each cut component](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/DimClosureOfCoheightField.lean#L176-L223).

**A forward inequality for the whole tree.** 
Let $\bar A$ be a fixed arithmetically nef line on $X$ with smooth
semipositive metric, and write arithmetic products as unnormalized
degrees. For a node $Z$ of absolute dimension $j+2$, set
$H_j(Z)=\widehat{\deg}_Z(\bar A^2\bar C^j)$.
Let $\nu_{ZW}$ be the multiplicity of a child $W$ in
$\operatorname{div}_{Z}s$. For $j>0$ the arithmetic divisor
formula, with the unsquared norm and a sum over all embeddings, gives

$$
\begin{split}
 mH_j(Z)-\sum_W\nu_{ZW}H_{j-1}(W)
   =\sum_{\sigma:K\hookrightarrow\mathbb C}
      \int_{Z_\sigma}-\log\|s\|\,
                  c_1(\bar A)^2c_1(\bar C)^{j-1}\ \ge0.
\end{split}                                                  \tag{CUT2}
$$

Here integration uses the fundamental cycle on the complex fiber.
The logarithm is locally integrable along a proper divisor. The
curvatures are semipositive, and (CUT1) supplies the sign of the
integrand. On a vertical cycle the right side is zero.
This is the mixed height formula on projective cycles, valid also
for singular cycle supports.
[Bost--Gillet--Soul\'e (1994), Propositions 2.3.1 and 3.2.1(iv)](https://www.ams.org/journals/jams/1994-07-04/S0894-0347-1994-1260106-X/S0894-0347-1994-1260106-X.pdf);
[source multiplicities, finite supports and cut denominators](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/VandermondeValueTendstoChern.lean#L36-L65).

For a branch $b$, put $\gamma_b=\prod_{Z\to W\in b}\nu_{ZW}/m_Z$.
If $Z_*$ has level $e$, iteration and nonnegativity of the
vertical terminal degrees give

$$
\sum_{b\ {\rm horizontal}}\gamma_b\,\widehat{\deg}_{Z_b}(\bar A^2)
 \ \le H_e(Z_*)=
 \frac{\widehat{\deg}_{Z_*}
       (\bar A^2(I^*\overline{\mathcal O}(1)_{\rm FS})^e)}{a^e}.
                                                             \tag{CUT3}
$$

If $T_b\to Z_b$ is a regular alteration of generic degree $d_b$,
the value computed with pullbacks on $T_b$ is divided by $d_b$.
The same normalization holds for geometric degrees, including after
extending the field of constants.
[Terminal alteration and its degree](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ArchimedeanValueLimitDegree.lean#L145-L160).

**Applying the bound to the weighted discriminants.** 
Take a horizontal root and the hypotheses of (HI4) on its regular
horizontal tests, with common upper bounds $m_0,m_1,b_1$, common
rank $r_L$ and a common upper weight $T$. Use that common $T$
in (HI2). Define the two unnormalized generic root intersections

$$
N_*=[K:\mathbb Q]\deg_{Z_{*,K}}(A\lambda^e),\qquad
 D_*=[K:\mathbb Q]\deg_{Z_{*,K}}(\lambda^{e+1}).
$$

Restrict the divisors to the generic fiber and use
$[\operatorname{div}s_Z]=m_Zc_1(\lambda)|_Z$ at each step.
This shows that $N_*,D_*$ equal, respectively, the branch sums
of $n_b=[K_b:\mathbb Q]\deg_{T_{b,K_b}} A$ and of the total Hodge
degree $D_{C,b}$, using factors $\gamma_b/d_b$. Vertical leaves
have empty generic fiber. Completing the square in (HI4) bounds
its right side on $T_b$ by

$$
T\left[S_{0,b}+b_1D_{C,b}
                 +\tfrac12r_Lm_1^2\,\widehat{\deg}_{T_b}\bar A^2\right].
$$

Indeed $m_1v-v^2/(2r_L)\le r_Lm_1^2/2$ for every real $v$,
and the polarization self-height is nonnegative. Using the finite cost
and $B_2^+=\max(B_2,0)$ of (HI6) gives

$$
\begin{split}
 \sum_{b\ {\rm horizontal}}\frac{\gamma_b}{d_b}\sum_i t_iD_i(T_b)
 \ \le T\bigg\{&
 \tfrac12r_L m_1^2H_e(Z_*)+(b_1+B_2^+/4)D_*\\
 &+r_L\big(\tfrac12 m_0\log\operatorname{rd}(F)+m_1J_P\big)N_*
                         \bigg\}.
\end{split}                                                  \tag{CUT4}
$$

This applies to leaves satisfying the compact surface and integral
comparison hypotheses. If only a subset qualifies, its sum has the
same upper bound whenever the omitted generic degrees and polarization
heights are nonnegative. The expression controls the compact
horizontal sum. An intermediate log-singular discriminant has its
own archimedean contribution in the original recursion.

**The total Green integral at an intermediate level.** 
Let $1\le j\le e$. Write $\gamma_Z$ for the product of edge
weights down to the node $Z$, with the root weight equal to one.
Define $G_j$ by summing the following nonnegative integrals over
all nodes at level $j$, with the same sum over complex embeddings
as in (CUT2). Then

$$
0\le G_j:=
 \sum_{Z\text{ at }j}\frac{\gamma_Z}{m_Z}
    \int_{Z(\mathbb C)}-\log\|s_Z\|_{\bar C^{m_Z}}\,c_1(\bar A)^{j+1}
 \ \le \widehat{\deg}_{Z_*}(\bar A^{j+1}\bar C^{e-j+1}).
                                                              \tag{CUT5}
$$

Indeed, the divisor formula expresses $G_j$ as the sum of
$\gamma_Z\,\widehat{\deg}_Z(\bar A^{j+1}\bar C)$ at level $j$
minus the sum of $\gamma_W\,\widehat{\deg}_W(\bar A^{j+1})$
at level $j-1$. The latter heights are nonnegative by arithmetic
nefness. Applying (CUT2) at each preceding step, with
$\bar A^{j+1}\bar C$ as the fixed product of test lines and an
additional $\bar C$ for each preceding cut, bounds the first sum
by the root intersection in (CUT5).

For a smooth cutoff metric $\bar\lambda_R$ put
$u_R=\log(\|\cdot\|_{\bar\lambda_R}/\|\cdot\|_{\bar C})$, bounded on
the fixed projective complex model. Suppose a real test form
$\Omega_{R,j}$ satisfies
$|\Omega_{R,j}|_{Z}\le K_{R,j}\,c_1(\bar A)^{j+1}|_Z$
as measures on every complex node at this level. For example a common
smooth form on a compact smooth ambient manifold admits such a bound
with a strictly positive curvature form. Since the cut log norm changes
by $m_Zu_R$, the sum with weights $\gamma_Z/m_Z$ of the absolute
values of the integrals of $\log\|s_Z\|_{\bar\lambda_R^{m_Z}}\,
\Omega_{R,j}$ is at most

$$
K_{R,j}\left(G_j+
   \|u_R\|_\infty[K:\mathbb Q]\deg_{Z_{*,K}}
                             (A^{j+1}\lambda^{e-j})\right).
$$

The volume sum here is the generic divisor recursion stopped at level
$j$. Thus the tree contributes specified root heights and degrees.
Controlling the form and metric comparison constants as $R$ grows
or as the arithmetic model varies remains a boundary estimate. The
original induction separately calls for an archimedean limit for each
fixed cut.
[Cut recursion and the archimedean limit](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/VandermondeValueTendstoChern.lean#L62-L75);
[Cutoff metric and archimedean term](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/IsHtFunGenericIff.lean#L143-L160).
