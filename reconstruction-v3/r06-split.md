# R06. The ramified split coefficient on one explicitly matched test

At $v\in T\subseteq B.P$ use $K=F_v$, $\mathcal O=\mathcal O_K$, $q=|\mathcal O/\pi|$, $\pi=\mathrm{unifAt}(v)$, $\psi=\psi_v$ of conductor $\mathcal O$, and $\chi=\nu_\tau$ of conductor $c>0$. In $E_v=K\oplus K$ the two character values are $\chi$ and $\chi^{-1}$, because the restrictions of $\alpha,\beta$ to the base agree. Give additive $\mathcal O$, multiplicative $\mathcal O^\times$ and every $\mathrm{GL}_j(\mathcal O)$ mass one in its own Haar measure. Let $d=a+k=2n,\ e=(a-k)/2$. The following uses the release's $\psi$ and its defined finite Gauss sum, without changing to a convention for contragredient epsilon factors. [Pinned local character and epsilon, lines 102–132](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L102)

## Match before taking the coefficient

Use the normalized large positive chart and the small opposite chart of lines 448–455. For large matrices $[B,C]$ with $a$ distinguished first columns take
$$
 \Phi([B,C])=\mathbf1_{\mathrm{GL}_a(\mathcal O)}(B)\chi(\det B)^{-1}
                \mathbf1_{\mathrm{Mat}(\mathcal O)}(B^{-1}C).
$$
For small matrices $[D,E]$ with $k$ distinguished last columns take
$$
 \Psi([D,E])=\mathbf1_{\mathrm{GL}_k(\mathcal O)}(E)\chi(\det E)^{-1}
                \mathbf1_{\mathrm{Mat}(\mathcal O)}(E^{-1}D).
$$
Interpret both as zero off the indicated pivot support. They are locally constant and compactly supported. For $h\in\mathrm{GL}_d(K)$, let $[B_0,C_0]=[I,0]h^{-t}$ and $[D_0,E_0]=[0,I]h$. Complementary minors give $\det B_0=\det E_0/\det h$; if one pivot is singular both sections vanish. Otherwise $B_0^{-1}C_0=-(E_0^{-1}D_0)^t$ by orthogonality. Changing the integration variable $g$ to $g B_0$ in bigP leaves the scalar
$\beta(\det h)|\det h|^{-a/2}\chi(\det B_0)^{-1}|\det B_0|^{-n}$;
in smallP the scalar is
$\alpha(\det h)|\det h|^{k/2}\chi(\det E_0)^{-1}|\det E_0|^{-n}$.
They agree, since $\alpha=\chi\beta$ at the chosen component. Both compact group integrals have mass one; finite shell support makes the change legitimate. Thus the pinned functions are equal on every $h$, with value one at identity. [Matrix actions, lines 193–199](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean#L193) · [Normalized determinant projections, lines 702–721](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean#L702)

## Reduction on that pair

In each ordered hyperbolic pair $x,y$ on the source, $\langle x,y\rangle=\langle y,x\rangle=1$. On the target $\langle x',y'\rangle=1,\ \langle y',x'\rangle=-1$. Put $l=(u,v)$ in the two split components. In an evaluation map a pure translation coordinate is integrated, a pure modulation coordinate is set to zero. Ordinary evaluation and additive integration in these directions carry the unit box to the lower unit box, which fixes their scalar by the required vacuum normalization and Heisenberg uniqueness.

* **α removal.** In the positive large chart, $\mathrm{isoA}$ integrates column $x'$ and row $x$ on the middle target, and kills column $y'$ and row $y$ on the middle target. The $+$-component of $l x\otimes y'$ translates entry $(x,y')$ by $u$. Its $-$-component multiplies by $\psi(-v w)$, where $w$ is entry $(y,x')$, since the symplectic trace has leading sign minus. The two components pair trivially with each other. Upon the lower large projection at identity the first $a$ columns and the other $k$ columns are
$$
 M_A=\begin{pmatrix}c_0&r&u\\c'&G&0\\w&0&0\end{pmatrix},
 \qquad e_x t^t.
$$
Here $G$ has size $a-2$, the source row order is $x,\mathrm{mid},y$, and the distinguished columns have order $x',\mathrm{mid},y'$. On the other side plain evaluation integrates the small opposite matrix's column $y'$ and sets column $x'$ to zero. Both lie outside its pivot. The lower small projection at identity therefore has value one.

* **β removal.** The chart on the small source assigns to a minus tensor the coordinate $-J_X u_-J_W^t$ in the adapted bases. Its plus modulation at $u_+$ has phase $\psi(-\langle u_+,Y\rangle_{\mathrm{entries}})$ by skew symmetry. In this chart $\mathrm{isoB}$ integrates row $y$ and the middle part of column $y'$ and kills row $x$ and the middle part of column $x'$. The shift is $\bar l\,y\otimes x'$. Its minus component is $u$; the two minus signs from the chart and $\langle y',x'\rangle=-1$ make entry $(x,y')$ equal to $+u$. Its plus modulation is again $\psi(-v w)$ at $(y,x')$. The last $k$ columns and the remaining $a$ columns now have the form
$$
 M_B=\begin{pmatrix}0&0&u\\0&G&c'\\w&r&c_0\end{pmatrix},
 \qquad e_y t^t
$$
with $G$ of size $k-2$. On the other side the plain large evaluation integrates column $x'$ and sets $y'$ to zero, both outside its pivot. The lower large projection has value one. [Charts and covariance, lines 257–273](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L257) · [Trace-pairing orientation, lines 326–330](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/HilbertNinetyQuotientHomEqIff.lean#L326) · [Evaluation, two isotropic spaces and the shifts, lines 42–78](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean#L42)

For both matrices, $\det M=-uw\det G$ (swap the first and last rows or columns). The pivot constraint puts $u,w$ in $\mathcal O^\times$, $G$ in its maximal compact, and $r,c',c_0$ in the integral boxes, as follows by using the triangular form and its inverse. The other-column constraint puts $t$ in its integral box. The source compact actions are $M\mapsto k^{-1}M$ with $\chi(\det k)^{-1}$ in the large chart and $M\mapsto k^tM$ with $\chi(\det k)$ in the small chart. Both cancel exactly against the test's inverse determinant character. The lower projection contributes $\chi(\det G)$ and the $u$-Mellin factor contributes $\chi(u)$, leaving the pivot sign $\chi(-1)^{-1}$ and $\chi(w)^{-1}$. The remaining elementary boxes have volume one.

Therefore the quotient of the cone coefficient by the plain coefficient, at lower identity on this matched pair, is
$$
 \chi(-1)^{-1}\int_{K^\times}\chi(v)^{-1}|v|^z
       \int_{\mathcal O^\times}\chi(w)^{-1}\psi(-v w)\,dw\,d^\times v,
 \qquad z=e\ \text{or}\ e+1 .
$$
Only the shell $v=\pi^{-c}v_0$ contributes: at smaller valuation integrate on $1+\pi^c\mathcal O$ by additive cancellation; at larger valuation multiply by a unit detected by $\chi$ on which the additive twist is invariant. On the contributing shell partition $w$ into additive cosets of $\pi^c\mathcal O$, then substitute $-v_0 w$ in the residue sum. The inner value is $q^{-c}\chi(-v_0)\,\mathrm{gauss}(\psi,\chi)$. The $v_0$ character and the minus sign cancel. The resulting local quotient is exactly
$$
 q^{-c(1-z)}\chi(\pi)^c\,\mathrm{gauss}(\psi,\chi)
 =\begin{cases}\mathrm{eps}(\psi,\chi,1-e)&\text{α},\\
                \mathrm{eps}(\psi,\chi,-e)&\text{β}.\end{cases}
$$
No Fourier measure proportionality remains. The primitive Gauss sum is nonzero: the finite additive Fourier transform of $1_{(\mathcal O/\pi^c)^\times}\chi^{-1}$ vanishes at all nonunit frequencies and on the units is a character times this one value. Fourier inversion rules out its vanishing everywhere. This is a derivation on the pinned matched test with universal sign $+1$. [Tate, 1950, §§2.4–2.5, local Fourier functional equation and ramified computation](https://sites.math.rutgers.edu/~alexk/2023S572/Tate1950.pdf#page=19)

The equality extends to the entire pair of lower sections on this one chosen upper pair. To compute the raw cone at an arbitrary residual matrix, write its pivot and nonpivot blocks as $G,H$. Replace the middle zero rows of the nonpivot columns above by $H$, keeping $t$ in its indicated extreme row. The pivot condition still forces $G\in\mathrm{GL}_{m-2}(\mathcal O)$ for source rank $m$ and gives exactly the same unit and integral boxes. On that domain a column matrix has integral coordinates in the pivot basis if and only if its ordinary entries are integral. The nonpivot condition is therefore just $t,H$ integral. Without performing the lower determinant projection the uncanceled factor is $\chi(\det G)^{-1}$. The raw cone at every residual matrix equals the displayed epsilon times the corresponding lower compact test constructed in the first section. The opposite plain evaluation, at any residual matrix, integrates one nonpivot column in an integral box of volume one, sets the other to zero and gives exactly the opposite lower compact test. The same complementary-minor argument gives equality of these lower sections at every lower target element after multiplying the plain side by the indicated epsilon. The common lower section takes value one at identity before this scaling. This avoids identifying all possible local intertwiners.

## Ideal powers in the ordinary local coefficients

Write $\mathfrak b,\mathfrak c$ for the two $x,x'$ ideals and $\mathfrak d^{-1}$ for the absolute codifferent of $E$. The adapted orthogonal lattice splitting and duality give the source $y$-ideal $\bar{\mathfrak b}^{-1}$, and the target $y'$-ideal $\mathfrak d^{-1}\bar{\mathfrak c}^{-1}$, since pairing the two complementary lines has scalar $1$ or $-1$. At ramified character places the two chosen plus basis columns are primitive generators. The conductor-zero pairing and duality make the opposite components of both ideals units as well. No ideal evaluation enters the displayed Gauss calculation at such a place.

At the other places use the vacuum. An integral shift in the relevant line fixes the vacuum (its self-pairing vanishes). A nonintegral shift is detected by an integral vector in the opposite paired tensor line, which belongs to the evaluation's invariant isotropic subgroup. Its nontrivial commutator forces that evaluation to vanish. The vacuum is compact invariant in the ordinary split indicator chart and in the checked inert chart. Consequently the α shift is supported on $l\in\mathfrak b\,\mathfrak d^{-1}\bar{\mathfrak c}^{-1}$; the β shift is supported on $\bar l\in\bar{\mathfrak b}^{-1}\mathfrak c$, or $l\in\mathfrak b^{-1}\bar{\mathfrak c}$. For an unramified component the Mellin integral on $\pi^j\mathcal O$ is $\nu(\pi)^j|\pi|^{jz}L(\nu,z)$. Norm powers are independent of $X$. Only unramified character places enter nonzero ideal exponents. Conjugation inverts $\nu$, and $\mathfrak d^{-1}$ extends the base-field codifferent because $E/F$ is unramified. Its diagonal character is one. Thus the µ-independent sign choices in the notation of stepFac are $(e_1,e_2,s)=(+1,+1,+1)$ for α and $(-1,-1,+1)$ for β. The equalities describe the finite character factors on these chosen tests for every allowed $X$. An adelic unfolding with compatible real test and nonzero **same** lower period is still needed in order to equate this computed local coefficient ratio with the global adjacent-rank constant. [Pinned duality and adapted lattice, lines 182–198 and 532–548](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L532) · [Inert vacuum and local measures](theta-inert-line.md)
## The designated completely split place

At $v_1$ the small test must be full row rank. The two compact tests above and their lower partners satisfy this condition. By the definition of $\mathrm{SplitsFully}$ the underlying rational prime splits completely in $E$; hence the local field is $\mathbf Q_p$ and the standard trace character has conductor $\mathcal O$. The ray-principal argument in the spectral calculation applies to this particular prime as well: all conjugate prime ideals are distinct, and the nonzero infinity weights give nonzero valuations of a suitable positive power of $\chi(\pi)$. Thus $\chi(\pi)$ is not a root of unity. Every factor $L(\chi,j)=(1-\chi(\pi)q^{-j})^{-1}$ below is finite and nonzero at integer $j$. [Actual split-prime valuation argument](theta-spectral.md)

Here the raw determinant section has vacuum scalar $A_m(n)=\prod_{i=0}^{m-1}L(\chi,n-i)$, by the integral-lattice determinant formula and continuation. Using the vacuum-normalized quotient means dividing the big and small raw maps by $A_a(n)$ and $A_k(n)$. Multiply the two compact input tests by these respective numbers to preserve matching. Equivalently this follows from the uniqueness of their two quotient maps and their common nonzero vacuum. The normalized sections can be computed outside the absolute half-plane for the big lattice indicator: the open-pivot input has compact support in the determinant variable throughout, so its raw value is the same integral by continuation. [Local determinant section normalization](g20-review.md)

With $\chi$ unramified, the inner integral over the units in the last Fourier calculation equals $1-q^{-1}$ if $v\in\mathcal O$, $-q^{-1}$ if $\operatorname{ord}v=-1$, and zero otherwise. This gives the raw multiplier
$$
 (1-q^{-1})L(\chi^{-1},z)-\chi(\pi)q^{z-1}
   =L(\chi^{-1},z)/L(\chi,1-z).
$$
In α the quotient of the upper-to-lower determinant normalizations is
$$
 [A_a(n)/A_{a-2}(n-1)]/[A_k(n)/A_k(n-1)]
       =L(\chi,1-e)L(\chi,e).
$$
In β the corresponding quotient is
$[A_k(n)/A_{k-2}(n-1)]/[A_a(n)/A_a(n-1)]
       =L(\chi,e+1)L(\chi,-e)$.
Multiplication gives exactly $L(\chi,z)L(\chi^{-1},z)$ on the two reduced sections. The second local prime above $v_1$ is thus accounted for. Both small sections retain their integral invertible pivot support after normalization.

Outside the marked basis set choose primitive integral bases for the two line summands and the orthogonal middle lattices. Write the plus components of the rational source frame $x,y$ and the target frame $x',y'$ as the primitive vectors times $A,B,C,D$, respectively. Unit choices in this calculation do not affect the unramified character. The opposite components then have respective scalings $B^{-1},A^{-1},D^{-1},C^{-1}$ by the prescribed pairings; the chosen complete splitting makes the local codifferent trivial. In the α calculation the two effective Mellin variables are $AD\,l_+$ and $l_-/(BC)$. In β they are $l_+/(AD)$ and $BC\,l_-$. Multiplicative Haar is unchanged. These changes contribute $\chi((ABCD)^{-1})$ in α and its inverse in β, together with the fixed norms of the two threshold components to power $z$. This is precisely the preceding frame-ideal calculation. Changing the residual basis just uses the actual lower basis for its middle coordinates. Thus these computations supply a nonzero matched tensor at this compulsory support place with the same local factors as at the ordinary unramified places.

