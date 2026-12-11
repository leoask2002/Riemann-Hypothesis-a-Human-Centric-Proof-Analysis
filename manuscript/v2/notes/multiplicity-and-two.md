# Multiplicity in earlier determinant arguments

## 1. What would settle the claim?

For each fixed primitive Dirichlet character $\psi$ and arbitrarily small admissible $\varepsilon>0$, the common analytic input is

$$
\forall Z_0\ \exists Z\ge \max(2,Z_0)\quad
 \forall x\in[Z,Z^{3/2}]\qquad H_\psi(x)\le x^{1/2+9\varepsilon}.
$$

Here $o$ is the order of $\psi$, $K$ the corresponding cyclic field, $w=1/(3o+1)$ and $H_\psi=(1-w)D_{\mathbb Q}+wD_K$. For a number field $F$, the centered sum is

$$
D_F(x)=\sum_{N\mathfrak a\le x}\Lambda_F(\mathfrak a)(x/N\mathfrak a-1)
      -x\log x+(1+\gamma_F)x .
$$

The sum ranges over nonzero integral ideals. The coefficient at $\mathfrak p^r$, $r\ge1$, is $\log N\mathfrak p$ and vanishes elsewhere. $\gamma_F$ is the constant term of $\zeta'_F/\zeta_F$ at 1. The analytic manuscript deduces all five released statements from this one-sided bound. Historical inputs establishing it in the stated range remain outstanding.

| Question  |  Status of the original 20 November route |
|---|---|
| Do the catalogued ideas have precedents?  |  255/255 have two broad comparisons. All 58 route methods now have two direct or indirect comparisons at the level specified in §2. |
| If the independent theta-transfer test is added for G31, how many pass?  |  57/58. G31 still lacks two demonstrations of repeated comparable theta transfers with their arithmetic cost. |
| Can the preceding results be joined?  |  60/66 operations have local derivations; G07 has a scope correction and five are open. 28/34 connections are derived. |
| Do the endpoints follow independently?  |  All five follow conditionally. Zero have a completed historical route through the common bound. |

The released Lean argument passed independent kernel and statement checks. The mathematical problem for this manuscript is whether dated earlier tools suffice, with each new combination proved. The arithmetic needs a uniform cohomology and trace budget on varying fields (G08, G13, G14). The geometry needs signed heights, integral coefficients and determinant costs throughout the actual lifts (G31). Both must apply to compatible inputs at every scale throughout late intervals (G17). Section 7 states the completeness test for the route.
{[Release verification](https://math.mit.edu/~drew/grh/)
 Five endpoint deductions
 Common-field criterion.}

## 2. Two older proofs buy multiplicity at primes

Cantor and Straus estimate the Mahler measure of an algebraic integer of large degree. Voutier refines the determinant estimate to obtain an explicit bound valid in every degree $d\ge2$ for a nonzero algebraic number outside the roots of unity. Voutier expressly adopts the earlier method. These are two uses in one historical lineage. The correspondence with repeated theta lifts is indirect. The repeated objects here are successive orders of vanishing at fixed conjugates, evaluated against their prime powers. [Cantor–Straus, pp. 98–99](https://doi.org/10.4064/aa-42-1-97-100); [1983 correction](https://doi.org/10.4064/aa-42-3-327); [Voutier, §3, (1)](https://arxiv.org/pdf/1211.3110#page=12).

**A single step.** Let $f\in R=\mathbb Z[X]$ be monic irreducible of degree $d$ with conjugate roots $\alpha_i$. For a finite set $S$ of $s$ primes write $f_p=\prod_i(X-\alpha_i^p)$ and $G=\prod_{p\in S}f_p$. Assume all listed nodes are distinct. Each $f_p$ is integral by symmetry, and its coefficients reduce to those of $f$ modulo $p$ by Frobenius. Thus multiplication by $f_p$ on the rank-$d$ lattice $R/(f)$ has every matrix entry divisible by $p$. Its determinant is $\operatorname{Res}(f,f_p)$, divisible by $p^d$.

For $k\ge0$ let $C_k$ be the cokernel of the simultaneous reductions

$$
R/(f^kG)\ \longrightarrow\ R/(f^k)\oplus\!\bigoplus_{p\in S}R/(f_p).
$$

The map is injective with finite cokernel by the rational Chinese remainder theorem and monicity. Reducing from $k+1$ to $k$ on both sides gives surjections. Their kernels are each isomorphic to $R/(f)$ using multiplication by $f^kG$ and $f^k$, respectively. The induced map between the kernels is multiplication by $G$. Taking cokernels in this diagram gives

$$
0\longrightarrow R/(f,G)\longrightarrow C_{k+1}
   \longrightarrow C_k\longrightarrow0,\qquad
 \frac{|C_{k+1}|}{|C_k|}=|\operatorname{Res}(f,G)|.
$$

This exact sequence is our reconstruction of the one-step gain. It repeats the *same* prime divisibility each time the jet order increases.

**What the gain costs.** Attach multiplicity $k$ to each $\alpha_i$ and one to each $\alpha_i^p$. For $n=d(k+s)$ evaluate all polynomials of degree $<n$ at these nodes and take their Taylor coefficients up to the prescribed order minus one. The determinant $V$ is, up to sign, $\prod_{i<j}(\beta_j-\beta_i)^{r_i r_j}$ for nodes $\beta_j$ and multiplicities $r_j$. Indeed, in the monic basis $(X-\beta_j)^a\prod_{i<j}(X-\beta_i)^{r_i}$ for $0\le a<r_j$, the evaluation matrix is triangular with these products on the diagonal. In $V^2$, the cross-resultants contribute $\prod_p\operatorname{Res}(f,f_p)^{2k}$, and the remaining discriminants and squared resultants are nonzero integers. A column for derivative order $a$ has Euclidean norm at most $n^{a+1/2}\max(1,|\beta_j|)^{n-1}$. Multiplying these bounds gives

$$
kd\sum_{p\in S}\log p\le \log|V|
 \le \tfrac d2(k^2+s)\log n+(n-1)(k+\textstyle\sum_{p\in S}p)\log M ,
 \qquad M=\prod_i\max(1,|\alpha_i|).
$$

After dividing by $kd$, the column cost is $(k+s/k)\log n/2$. For the first $s$ primes, Cantor--Straus take $k=\lfloor u\rfloor$, $s=\lfloor u^2/2\rfloor$, $u=\log d/\log\log d$ at large $d$. Voutier retains extra discriminant and factorial terms and chooses $k\asymp u$, $s\asymp u^2$ at large $d$. The square-root scale concerns the number of primes in these proofs. The signed character sum and the changing ranks in the released argument require further mathematics.

## 3. What the released chain actually charges

At a fixed scale $x$, the released proof bounds an error by a positive prefactor $x^{C_0\varepsilon}$ times a sum. The sum, in the source variables, is

$$
n_Ta_E(1+m^2/k)+m\left(2nmbx^\varepsilon+
       \frac{n_{T2}kb x^\varepsilon}{n(n x^{-\varepsilon})}\right).
$$

Here $m$ is the chain length, $k$ the second size parameter, $b>0$ the normalizing scale, $a_E\ge0$ the arithmetic cost, and $n,n_T,n_{T2}>0$ are the source sizes. The inequality elsewhere imposes additional bounds on these data. Divide by $n_Tmb$ and put

$$
A=a_E/b,\qquad B=2n x^\varepsilon/n_T,\qquad
 C=n_{T2}x^{2\varepsilon}/(n_T n^2).
$$

The resulting upper bound before the prefactor is exactly

$$
L(m,k)=A/m+Bm+Am/k+Ck .                         \tag{1}
$$

[Released four-term estimate.](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L534)
 [Hypotheses governing permitted sizes.](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17)

**Proposition.** For fixed positive $A,B,C$, the minimum in $k>0$ at a given $m>0$ occurs at $k=\sqrt{Am/C}$. The global real minimizer has unique first coordinate determined by

$$
Bm^2+\sqrt{AC}\,m^{3/2}=A .
$$

For a proposed normalized allowance $Y$, put $R=Y-A/m-Bm$. A specified $m$ admits a positive $k$ with $L(m,k)\le Y$ exactly when $R\ge2\sqrt{ACm}$. All such values form the closed interval

$$
\left[\frac{R-\sqrt{R^2-4ACm}}{2C},
       \frac{R+\sqrt{R^2-4ACm}}{2C}\right].                      \tag{2}
$$

Intersect this interval with the actual range and, where the construction requires integrality, with the integers. When $A=0$, test $Bm+Ck\le Y$ directly.

**Proof.** Arithmetic--geometric mean gives the first minimization. The reduced function is $A/m+Bm+2\sqrt{ACm}$. Its derivative changes sign where the displayed strictly increasing left side equals $A$. Multiplication by $k$ in (1) gives $Ck^2-Rk+Am\le0$, proving (2). For $m_0=\min\{\sqrt{A/B},(A/C)^{1/3}\}$ the left side of the stationarity equation is at least $A$ at $m_0$ and less than $A$ at $m_0/2$. This locates the optimum even when all four costs are present.

**An exact boundary case.** With $A=36,B=C=1,m=4$, the minimum is $37$ at $k=12$. An allowance of $38$ gives $9\le k\le16$; $36$ is infeasible at this $m$. These are test data. Formula (2) checks a proposed tuple once its geometric and arithmetic inputs are known. An interval feasible in this relaxed calculation still needs the integral sections, determinants and the other hypotheses of the common construction.

{ The green band shows the admissible interval at allowance 38. Its endpoints and the optimum follow from (1)--(2).}

## 4. The half-period selected at two

Let $L\subset\mathbb C$ be a period lattice stable under $\omega=(1+\sqrt{-d})/2$ for $d\equiv7\bmod8$. Write $E=\mathbb C/L$. Transport complex coefficients by a fixed field isomorphism $\iota:\mathbb C\to\mathbb C_2$. An integral good Weierstrass model has integral coefficients and unit discriminant. Its normalization for $L$ means $c_4=12\iota g_2(L)$ and $c_6=216\iota g_3(L)$.

**Model.** There is a complex homothety $c\ne0$ admitting such a model for $cL$, with $a_1$ a 2-adic unit. If $g_2(L)^3-27g_3(L)^2=1$, one may take the original scale. This implies the specified *GoodModelTwo* for squarefree $d$.

**Proof.** CM theory gives an algebraic integral $j(L)$, and the integral-$j$ criterion gives potential good reduction for an algebraic curve with that invariant. Choose a good equation after finite extension at the selected place above two. Uniformize its transported invariant differential over $\mathbb C$; its lattice is homothetic to $L$ since the two $j$-invariants agree. The CM order at two is split since $T^2-T+(d+1)/4$ has distinct roots $0,1$ modulo two. Deuring's reduction theorem yields ordinary reduction. In characteristic two the negative of $(x,y)$ is $(x,-y-a_1x-a_3)$. If $a_1=0$, nonsingularity forces $a_3\ne0$ (otherwise $F_y=0$ and $F_x$ has a zero over the algebraic closure). Then the only geometric 2-torsion point is the origin. Ordinarity forces $a_1\ne0$ in the residue field. Finally $\Delta(cL)=c^{-12}\Delta(L)$, where $\Delta(L)=g_2^3-27g_3^2$. If $\Delta(L)=1$, the good discriminant gives $|\iota c|_2=1$. Multiplying each coefficient $a_i$ of the good equation by $(\iota c)^i$ restores the invariants of $L$ and preserves every required unit.

**Why both inequalities on the half-period matter.** Fix $h\in\frac12 L/L$ such that $\omega h$ and $\bar\omega h$ are both nonzero. Identify $E[2]$ with $L/2L$ by doubling a representative. In a basis of the two CM eigenspaces, $2h$ has coordinates $(1,1)$ modulo $2L$. The eigenspaces are lines because the characteristic polynomial has the two distinct roots above. Good ordinary reduction has exactly two geometric 2-torsion points. The kernel of reduction on $E[2](\overline{\mathbb Q}_2)$ is one CM-stable line (the specialization onto the \'etale quotient is surjective after passage to a finite extension). Hence $h$ has nonzero reduction. If $s$ has odd order, $h+s$ also has nonzero reduction.

The sigma semicharacter has sign $(-1)^{q_0}$ with $q_0(0,0)=0$ and $q_0=1$ at the other three elements. Translation by $h$ adds pairing with $(1,1)$ in the alternating form modulo two. Its new exponent is $q_h(a,b)=q_0(a,b)+a+b=ab\bmod2$.

| period class $(a,b)$ | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(1,1)$ |
|---|---|---|---|---|
| original $q_0$ | 0 | 1 | 1 | 1 |
| translated $q_h$ | 0 | 0 | 0 | 1 |
| $q_h(a,0)$ and $q_h(0,b)$ | 0 | 0 | 0 | 0 |

{[Deuring's criterion](https://warwick.ac.uk/fac/sci/maths/people/staff/visser/cmellipticcurves_notes.pdf#page=6)
 [Silverman, VII.5](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=213)
 [Quantified dyadic inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/TorsionIntegrality/UniformGaussModels/StatementH.lean#L13)
 [Original scale](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/GoodModelTwoScaleOne.lean#L18).}

## 5. Integrality of the translated theta derivatives

Write $A_L$ for the area of $L$, $H(z,v)=z\bar v/A_L$ and $\eta(z)=s_2z+\pi\bar z/A_L$ for the real-linear quasiperiod map. Put $\theta(z)=e^{-s_2z^2/2}\sigma_L(z)$, with $\sigma_L'(0)=1$, and

$$
U_vf(z)=e^{-\pi H(z,v)-\pi H(v,v)/2}f(z+v),\qquad
 \Theta_v=U_v\theta,\qquad f_h=\Theta_h/\Theta_h(0).
$$

**Theorem.** Under the model and half-period hypotheses of §4 at the given scale, every $\iota((U_s f_h)^{(j)}(0))$ is 2-adically integral for odd-order $s$ and $j\ge0$. The constant term is a unit.

**Proof.** First choose a good algebraic model over a discrete valuation ring $R$ and its generating invariant differential. Enlarge the number field at the chosen place for the torsion and endomorphisms that occur. Let $m\ge1$ be the odd order of $s$. The elliptic function $F(z)=f_h(mz)/f_h(z)^{m^2}$ has $F(0)=1$. Indeed the Hermitian automorphy exponent scales by $m^2$, and the semicharacter of $f_h$ has order two with the same sign at $m\ell$ and $\ell$ for odd $m$. The divisor of $F$ is $[m]^*[-h]-m^2[-h]$. Torsion defines this divisor over a number field; its normalization at the origin defines the rational function there. This descent follows by solving the linear equations for the one-dimensional space of functions with the specified divisor and setting its value at the rational origin.

The horizontal divisor avoids the reductions of $0$ and $s$, since $[m]s=0$ and $\bar h$ is nonzero of order two. The smooth model has one irreducible special fibre. Near its closed origin a rational function with just a vertical divisor is a uniformizer power times a unit, by regularity of the local ring. The value $1$ forces vertical order zero. Consequently $F(s)$ is a unit too. The Gaussian factors in the following identity cancel:

$$
F(s)\,(U_s f_h(0))^{m^2}= U_{ms}f_h(0).
$$

The right side is a semicharacter value at a period, hence a unit. This proves the constant-term assertion without division by two.

Now put $v=h+s$ and choose $\alpha\in\mathbb Z[\omega]$ with residues $(0,1)$ at two and $\alpha\equiv1\pmod m$ by the Chinese remainder theorem. Its conjugate has residues $(1,0)$. In the transformation law of $\Theta_v$ the Hermitian factors after applying $\alpha,\bar\alpha$ agree since the two norms coincide. The $h$-signs at $\alpha\ell$ and $\bar\alpha\ell$ are both positive by §4. The additional $s$-factor at a period $\ell$ is $\exp(\pi(H(s,\ell)-H(\ell,s)))$, a character of order dividing $m$. The congruence modulo $m$ makes this factor agree too. Thus $G(z)=\Theta_v(\alpha z)/\Theta_v(\bar\alpha z)$ is elliptic. Its divisor consists of the difference of the two pullbacks of $[-v]$. Since $v$ has nonzero reduction and the endomorphisms extend to the good model, the divisor avoids the closed origin. As above $G(0)=1$ gives $G(T)\in R[[T]]^\times$ in a smooth parameter $T$.

Let $\lambda(T)$ be the formal logarithm for the chosen differential and put $V(T)=\Theta_v(\lambda(T))/\Theta_v(0)$. The two endomorphisms give integral series $a,b\in TR[[T]]$ with linear terms $\alpha,\bar\alpha$ (transported via $\iota$). In $V(a(T))=G(T)V(b(T))$ the coefficient $[T^j]V$ for $j>0$ occurs with multiplier $\alpha^j-\bar\alpha^j$, a unit. Since $V(0)=1$, induction gives integral coefficients in all orders. Translation composition gives $U_s f_h(z)/U_s f_h(0)=\Theta_v(z)/\Theta_v(0)$; its constant phase cancels. Section 6 completes the passage to derivatives and arbitrary period scales.

## 6. A dyadic test on the curve of discriminant −343
Writing $d\lambda=w(T)dT$ gives $w(T)\in R[[T]]^\times$. Invariant differentiation $w(T)^{-1}d/dT$ preserves integral series and computes each ordinary derivative in $z$ after evaluation at zero. For an arbitrary lattice with the stated good model, take an algebraic good model of the same $j$ as in §4. Its lattice $L_0$ satisfies $L=uL_0$ with $|\iota u|_2=1$ by the two unit discriminants. Sigma scaling gives $\theta_{uL_0}(uz)=u\theta_{L_0}(z)$, and $H$ is unchanged under common scaling. The half-period normalization cancels $u$; differentiation introduces only $u^{-j}$. This completes the theorem, including nonalgebraically scaled lattices.

For finite index sets $I,B$ and integral coefficients $r_b$, the source's series is the Taylor series of $\sum_b r_b\prod_{i\in I}U_{s_{bi}}f_h(z_i)$ after coefficient transport (the $r_b$ may already be in $\mathbb C_2$). Every ordinary mixed derivative at zero is integral by the theorem and the product rule. Pairing with a finite integral differential polynomial is an integral linear combination of these derivatives. This proves the two conclusions of *IntOpTwoOrth* with the common odd denominator, including empty products. The change from the orthogonal products to every moving lattice requires a separate integral representation. [Definition of the product sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/TorsionIntegrality/UniformGaussModels/GoodModelAll.lean#L16).

**Exact example.** Take $y^2+xy=x^3-x^2-2x-1$ with its real invariant differential. Then $b_2=-3$, $c_4=105$, $\Delta=-343$, $j=-3375$, the [CM invariant of discriminant $-7$](https://www.leonardocolo.com/documents/thesis/PhD_Thesis.pdf#page=158). At two the equation is already good and $a_1=1$. The $x$-coordinates of the nonidentity 2-torsion satisfy

$$
(x-2)(4x^2+5x+2)=0.
$$

Complex conjugation interchanges the two CM eigenlines. Their sum in $E[2]$ is the unique nonzero conjugation-fixed point, so the mixed half-period has $x_h=2$. The Weierstrass coordinate is $\wp=x+b_2/12$, hence $e_h=\wp(h)=7/4$.

For clarity, one can compute $s_2$ independently. For $\alpha=(1+\sqrt{-7})/2$ the nonzero point $P$ in its kernel is on an eigenline. The sum of $\wp(z+P')$ over $P'\in\ker\alpha$ minus $\alpha^2\wp(\alpha z)$ is an elliptic function with its poles canceled. The constant term at zero is $\wp(P)$. Integration over a translated period $\ell$ avoiding poles gives this constant times $\ell$ equal to $\alpha\eta(\alpha\ell)-2\eta(\ell)=\alpha(\alpha-\bar\alpha)s_2\ell$. The two possible values of $\wp(P)$ are $(-7\pm\sqrt{-7})/8$. The period lattice for a real differential is conjugation-stable, so $s_2$ is real by the quasiperiod law. Only the plus choice gives a real quotient on division by $\alpha(\alpha-\bar\alpha)=(-7+\sqrt{-7})/2$. Therefore $s_2=1/4$.

The half-period normalized function is even: the quotient at $-z$ and $z$ has trivial multiplier and divisor, and is $1$ at zero. Its logarithmic derivative satisfies $(f'_h/f_h)'=-s_2-\wp(z+h)$. Together with $\wp''=6\wp^2-g_2/2$, $g_2=35/4$, this yields the following exact derivatives.

| order | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| $f_h^{(j)}(0)$ | 1 | $-2$ | $-2$ | 6 | 14 | 630 | $-1218$ |

The companion computes all orders through 80 in rational arithmetic. The general theorem also treats every odd-order translate.
{[Bannai--Kobayashi, ordinary CM induction, Propositions 2.14--2.15](https://arxiv.org/pdf/math/0610163#page=27);
[Weierstrass functions and periodicity](https://dlmf.nist.gov/23.2);
[differential equations](https://dlmf.nist.gov/23.3).}

## 7. Work remaining before an end-to-end claim

**Arithmetic on the varying fields.** The existing derivations gather the odd-prime weights into class-group quotients. Full prime and weight calculations on selected fields test the local construction. Supply the uniform upper bound for the sum of the logarithmic orders over all relevant coefficient primes and depths on the fields used at scale $x$. At every required separating prime the trace congruence must also pay for the required cohomology length. The ledger records these obligations under G08, G13, G14 and connections J09, J12, J14. Fixed-character and weight calculations.

**Geometry through every lift.** Sections 4--6 give the dyadic model and the integral derivatives of the normalized orthogonal product. One must still show that the canonical theta functions on the varying lattices have the required arithmetic normalization and finite expansion with integral coefficients after the allowed substitutions. Supply the signed, degree-weighted height bound and enough independent small sections, and carry the determinant and its divisibility through every step of the chain, uniformly in the allowed ranks and levels. Equation (2) tests the resulting costs once supplied. These are open parts of G31 and connections J18, J20. Derivative frames on varying lattices.

**A common interval.** A distinct field may serve each $x$. At that $x$, both constructions must use compatible character, host, marked primes and test data; their constants and exponents must suffice throughout the selected interval. The interval existence must recur arbitrarily late for each fixed target. This is G17 and connection J16. Two separately infinite supplies can be disjoint. The analytic argument already supplies the five implications from the bound in §1. Common-field quantifiers.

**Completeness and verification.** The dependency inventory reaches 807,003 project-owned declarations. Its 58 method cards are examples selected from that graph. Group substantive inferences, assign each a dated earlier result or a complete derivation from earlier tools, and link each use to the appropriate statement and parameters. Check that all inputs are reachable from historical leaves, with no circular reliance on the released conclusion. Assemble the derivation and have it independently re-read or replayed. A different route to the same bound could establish a historical proof of the endpoints while leaving bypassed steps of the original route to be explained. Statement and proof-body inventory.

**What the literature establishes.** The two determinant proofs supply an indirect operational comparison for G31 under the user's criterion. The stricter test of comparable theta transfers is open. The 1983 corrigendum is recorded alongside the paper; the noncollision determinant calculation used here is derived in §2. The scope correction on G07 assigns residual-image input to its upstream supplier. Adding more pictures or literature pairs for completed rows is optional. Authorial influence and priority for this particular combination require distinct historical evidence. Alp\"oge's release note explicitly describes Stepanov's role. [Release note](https://alpo.ge/remark.pdf).

**Reproducibility.** Run *python multiplicity-and-two-check.py* from the source folder. It checks the orders $11\cdot36^k$ for $f=X^2-X-1$ and $S=\{2,3\}$ by directly reducing monomials for $0\le k\le8$, both sides of (2) in 3,072 rational comparisons, every half-period sign on $L/2L$, and the 81 dyadic derivatives. These are finite independent calculations within the appendix. The new proofs in this chapter await independent review.
