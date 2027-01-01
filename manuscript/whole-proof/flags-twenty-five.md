# G31 and J20 · A sharp comparison for fixed maps

**Result.** The actual projected maps determine a rank bound that can improve [Review 24](ranks-twenty-four.md) even with zero frame errors. One flag realizes the vertices of its least concave majorant simultaneously. This gives a sharp answer when only a pooled mean, a source cap and a target floor constrain the labels. The wordwise problem retains more data. These are deductions at the pinned suppliers, with [finite tests](flags-twenty-five.py).

## Which maps are fixed

Use Review 24's $n_i,N,P,Q,m,t_i,D_i,w_j$. At the [chosen complex place](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L35-L60) let $A_i:V_i\to W$ be the first $Q$ rows of the $P$-row matrix in the auxiliary coordinates, with $\dim V_i=n_i$, $\dim W=Q$. Nonzero scalar weights do not affect images. Keep $N>0$, $P\ge Q>0$ and the [actual integral and height conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L59-L90), including any justified auxiliary twists. The ambient frame bounds apply **before** row projection. They need not hold in $W$.

The [step ranks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L275) use normalized labels $2\,\mathrm{slopeList}+c_K-h_i$ and $2\,\mathrm{slopeList}+c_K$ with multiplicities divided by $[K:\mathbb Q]$. At every real threshold $u$, [the retained source steps map into the retained target step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306). Taking complex spans in the [auxiliary coordinates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L68-L112) preserves these ranks and inclusions. [Step spaces decrease with the threshold](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/Statement.lean#L36-L40) since the supremum ranges over fewer submodules. A step retains labels $\ge u$. Thus the discarded counts $j(u),\ell(u)$ count strictly smaller labels.

## Exact codimension and a common flag

Use algebraic duals. For $U\subseteq W^*$ put
$$
 R(U)=\sum_i\dim A_i^*(U),\quad H_i(U)=A_i^{-1}(U^\perp),\qquad
 A(j)=\max_{R(U)\le j}\dim U,\quad 0\le j\le N .
$$
Here $j$ ranges over integers and $\perp$ denotes the annihilator. For retained spaces $H_i$ of total codimension $j$, the annihilator $U$ of $\sum A_i H_i$ has $R(U)\le j$ since $H_i\subseteq H_i(U)$. Conversely the $H_i(U)$ have total codimension $R(U)$ and image inside $U^\perp$. Shrink them further to reach any $j\ge R(U)$. Thus $A(j)$ is the exact largest image deficiency. It increases by zero or one at each step, since restoring one source dimension adds at most one image dimension. In particular $A(N)=Q$, and $A(0)$ can be positive.

Let $C$ be its least concave majorant. Both $A$ and $C$ are bounded above by their respective Review 24 counterparts, with the same choices of available caps. The earlier upper bounds apply to every retained family. In particular replacing the earlier $C$ by this one in (1) weakly raises the lower bound by the gap sum.

Why can the vertices be used together? The function $R$ is monotone and submodular. Each dual map preserves sums and sends intersections into intersections, so the dimension formula gives
$$
 R(U+V)+R(U\cap V)\le R(U)+R(V).
$$
For $\lambda>0$, $f_\lambda(U)=\dim U-\lambda R(U)$ is supermodular. It takes finitely many values. Its maximizers are closed under sums and intersections, hence have a unique largest member $U_\lambda$. For $\lambda>\nu>0$ write $X=U_\lambda,Y=U_\nu$. Then
$$
 f_\nu(X+Y)-f_\nu(Y)\ge f_\nu(X)-f_\nu(X\cap Y)
 \ge f_\lambda(X)-f_\lambda(X\cap Y)\ge0.
$$
Thus $X\subseteq Y$ by maximality.

The maximum of $f_\lambda$ equals $\max_j(A(j)-\lambda j)$ by the definition of $A$. Choose a supporting slope strictly between adjacent edge slopes, or above the first slope at the left endpoint. This exposes a unique abscissa $j$, forcing $R(U_\lambda)=j$ and $\dim U_\lambda=A(j)$. Hence the $H_i(U_\lambda)$ form decreasing flags, and their images span $U_\lambda^\perp$ by exactness. At the left endpoint on a restricted domain the same argument takes a slope above the first edge. If the graph reaches $Q$ early the last edge is horizontal. In all cases append zero source spaces at $N$ if needed. Bases adapted to these flags realize all vertices together, including when all projected maps vanish.

The unconditioned vertex flag can also be chosen over $K$ in the original coordinates. Undo the common target change of basis and the separate source changes. The maps then have entries in the embedded field. Every automorphism of $\mathbb C$ fixing it preserves all dual costs and hence fixes each unique largest optimizer. The reduced row echelon basis is therefore defined over that field. Indeed an algebraic element outside it has a distinct conjugate, and a transcendental one can be moved by translating a transcendence basis element. These field maps extend to automorphisms by algebraic closure. This argument need not give rational pinned lines in the subsequent optimization.

**Incompatible maxima.** In three dimensions take six unit columns $e_3,e_3,e_1,e_2,(e_1+e_2)/\sqrt2,(e_1-e_2)/\sqrt2$. Their frame operator is $2I$. Here $A(j)=\lfloor j/2\rfloor$. The only optimal four retained columns are the planar four, whereas the only optimal pair is the repeated column. Both points touch the same hull edge. Adding one copy of a new coordinate direction and four copies of another yields hull vertices $(0,0),(1,1),(7,4),(11,5)$ by direct sums, with the incompatibility now at $j=3,5$.

## Sharp pooled comparison

In the relaxation assign real labels to bases adapted to nested retained spaces. Require the inclusions at every threshold, source labels $x\le z$, total deficit $\sum(z-x)\le D$ with $D\ge0$ and target labels $y\ge m$. For $z>m$ put $L=z-m$, $d=\min(N,D/L)$. Then
$$
 \boxed{Q\mu_C\ge Qz-LC(d).}
$$
Indeed $\int_m^z j(u)\,du\le D$ and $Q(z-\mu_C)\le\int_m^z\ell(u)\,du\le\int_m^z C(j(u))\,du$. Use concavity and monotonicity. For the original scalar input take $z=s+v$, $D=Nv$, $m=s-H$.

Take consecutive vertices $a,b$ with $d=(1-\theta)a+\theta b$. On $(m,m+(1-\theta)L]$ use the flags at $a$, and on the rest through $z$ those at $b$. Below or at $m$ retain everything and above $z$ nothing. This uses labels $m,m+(1-\theta)L,z$ with source multiplicities $a,b-a,N-b$ and target multiplicities $A(a),A(b)-A(a),Q-A(b)$. The deficit is $Ld$ and equality holds. Zero lengths cause no problem. For $z\le m$ the optimal target mean is $m$. This sharpness concerns freely chosen flags and pooled inequalities. It need not be attainable by HN lattices.

**When $m$ must be attained**, as for Review 24's actual minimum, choose a line $J$ in the annihilator of the target space with labels $>m$. All target annihilators for $u>m$ contain it. Restrict the dual maximization to $U\supseteq J$, writing $r=R(J)$ and $C_J$ for the resulting hull on $[r,N]$. The same proof works on this subspace interval, including the singleton case. For $z>m$ replace $C(d)$ by $\max_{J:r\le d} C_J(d)$. There are only finitely many profiles. An empty feasible set signals inconsistency. The two-step construction attains the bound because both target annihilators contain $J$.

**Wordwise information.** For a line $J$ annihilating the actual target space with labels $>m$, at least $r$ clipped source entries equal $m$, by taking $u$ just above $m$. The sorted replacement list $w$ also begins with at least $r$ copies of $m$ by [prefix domination](ranks-twenty-four.md#proof-of-1-and-comparison-to-the-scalar-test). Thus
$$
 Q\mu_C\ge C_J(r)m+\sum_{j=r+1}^N (C_J(j)-C_J(j-1))w_j .
$$
Apply the gap sum to the actual list, then summation by parts only on this tail. Take the minimum over lines passing the prefix test. This larger set contains the actual line. The pooled budget alone does not identify that line. With no conditioning use $r=0$ and $C$. Separate word means and maxima can rule out the pooled extremizers. The preceding sum need not attain the optimum with these extra data.

## Separate word budgets also admit an exact flag test

There is a stronger statement in the same relaxation. Require the **exact** word maxima $t_i$, deficits $D_i=\sum_k(t_i-x_{ik})\ge0$ and target minimum $m$, with $D_i=0$ for one-dimensional words. Put $z=\max(m,\max_i t_i)$. For $z=m$ use the constant target $m$. Otherwise the following finite optimization over rank profiles gives the exact least possible $Q\mu_C$.

Pin one top line $L_i\subseteq V_i$ in each word with $t_i>m$, and an annihilator line $J\subseteq W^*$ for the minimum. Split $(m,z]$ at the distinct caps into intervals $I_b$ indexed in increasing order, each open on the left. A word is active on an interval if $u\le t_i$ there. On $I_b$ allow
$$
 J\subseteq U\subseteq\left(\sum_{i\ {\rm active}} A_i L_i\right)^\perp,
 \qquad R_i(U)=\dim A_i^*(U).
$$
Distribute the interval length as nonnegative masses on these choices. Maximize the integral of $\dim U$, subject to
$$
 \int_{(m,t_i]} R_i(U)\,du\le D_i\qquad (t_i>m).
$$
Integrals mean mass-weighted sums. Optimize also over the pins. For fixed pins only finitely many tuples $(\dim U,R_1(U),\ldots)$ occur per interval, so the linear program attains its optimum when feasible. Varying pins gives only finitely many possible sets of tuples. Determining which tuples coexist can still require subspace calculations.

Call the maximum $M$. Then the exact answer is $Qz-M$. Indeed any admissible flag supplies the pins and the annihilators of its retained target spaces. For active words $R_i(U)$ is at most their discarded count, whose integral up to $t_i$ counts only deficits clipped at $m$. This proves feasibility and $Q\mu_C\ge Qz-M$.

For the converse fix optimal pins and maximize first $\int(\dim U)^2$ and then $\sum_b b\int_{I_b}\dim U$ among optimal programs. Choose representatives for the positive masses. For incomparable spaces $U,V$ on earlier and later intervals, move equal positive masses to $U\cap V$ earlier and $U+V$ later. This works within one interval too. The restrictions weaken upwards. Each word active at both positions costs no more by submodularity, and each active only earlier costs no more by containment. Total dimension is unchanged and its squared sum increases strictly. Hence all representatives are comparable. Reversed strict containment across intervals is also impossible since swapping those masses improves the last objective. Order within intervals to obtain a single increasing flag.

Retain $U^\perp$ in the target and $H_i(U)$ in each active word, zero in inactive words. The spaces are nested and give labels by their right endpoints, with directions missing immediately above $m$ initially labeled $m$. The pins ensure the exact extrema for the target and active words. For $t_i\le m$ start the entire word at $t_i$. The used deficit is exactly the corresponding integral, or zero in such an inactive word. Spend any remainder by lowering one direction while keeping another at the cap. This only shrinks retained spaces, and one-dimensional words have no remainder. Below or at $m$ the target is full. This proves attainability in the flag model without assuming that arbitrary adapted flags come from lattices.

## Consequence for the signed estimate

Return to the [arithmetic application](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L563-L600) under the same [signed hypotheses](lattice-later.md#the-comparison-at-the-original-inputs). Use $P$ for ambient rank and write $P_0$ for the arithmetic penalty denoted by $P$ in that calculation. In the pooled comparison it suffices that $m=s-H$ is a lower bound. With $L=H+v>0$, set
$$
 F_{\rm map}(v)=L C(Nv/L)/Q-v,\qquad \mu_C\ge s-F_{\rm map}(v).
$$
Set the loss to zero when $L=0$. The chord from $(0,0)$ to $(N,Q)$ lies below $C$. The [earlier concave cap](ranks-twenty-four.md) gives $C(j)\le\min(Q,P r_\eta(b_e(j/N)))$, also between integers. With $k=Q/P$ (or a smaller certified ratio), $0\le F_{\rm map}(v)\le F_*(v)$. Apply the same height enlargement for the frame alone, $z=V+W-R$, $v=W+P_0$, $s=z-v$. Here $W,R$ are the scalar errors in the signed calculation. Its algebra now gives
$$
 {\rm gapA}\le C_D+{\rm LoP}+P_0+R+F_{\rm map}(W+P_0).
$$
This is pointwise. The arithmetic construction has yet to supply uniform savings from the projected maps.

## Strict gain with a tight frame

Take $K=\mathbb Q(i)$, four Gaussian unit lattices with identity frames and target $\mathbb Z[i]^2$ with frame $\operatorname{diag}(2,1)$. Use the integral columns
$$
 B_1=e_1,\quad B_2=e_2,\quad B_3=e_1+e_2,\quad B_4=e_1-e_2 .
$$
In the [realization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianLattices/StatementMaj.lean#L66-L81) the target is a rectangular lattice of lengths $1/2,1/2,1,1$ and $c_K=0$. Its normalized labels are $Z=\log 4$ and zero. Indeed the [slope](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/Statement.lean#L19-L27) is minus log covolume per real rank. Every Gaussian line has generator of length at least $1/2$, and every saturated line quotient has complex generator length at most one by the volume ratio. The first summand and the quotient by it attain these bounds. Thus $m=0$, $\mu_C=Z/2$. The [exact heights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementPl.lean#L55-L71) are $-Z,0,\log(5/4),\log(5/4)$. Take $s=(Z-2\log(5/4))/4$, $v=Z-s$, $H=s$.

To realize the auxiliary frame let $q_i$ be the sign triples with product one, starting with $(1,1,1)$ and then the triples with a single positive sign in order. They sum to zero and $\sum q_iq_i^\top=4I$. Put $c=(1,3,-2,1)$. Since $\sum c_i B_i=0$, the rank-two matrix $M=\sum c_i B_iq_i^\top/4$ satisfies $Mq_i=c_i B_i$. Orthonormalize its rows by an invertible left multiplier $U$ and complete $UM$ to an orthogonal matrix $O$. Use ambient columns $Oq_i$, weights $1/3$, $Y'=U^{-1}$ and $Y_i=c_i$. This gives the required first rows and both frame errors zero, with $P=3,Q=2,\delta=1/3$.

The clipped list is $(0,0,0,Z)$. Review 24's caps yield $(0,0,1,2,2)$ and bound zero. The projected lines are pairwise distinct, so $A=(0,0,0,1,2)$ and $C(j)=j/2$, giving $\mu_C\ge Z/4$. Every feasible line has cost three and $C_J(3)=1$, giving the exact $Z/2$. A second example separates the wordwise optimization even from the raw count test. Take two copies each of $e_1,e_2,e_3$, with $P=Q=3$, identity auxiliary matrices and unit weights. Again both errors vanish. Use the same Gaussian sources and target frame $\operatorname{diag}(2,2,1)$. For one copy each of $e_1,e_2$ take height $-Z$, and for every other copy use the valid upper bound zero. Exactly two source labels are $Z$ and the others zero. At thresholds in $(0,Z]$ the pooled $A(4)=2$ permits target sum $Z$, even on conditioning by $J=\langle e_3^*\rangle$. The two top lines force the retained space to contain $e_1,e_2$, giving target sum $2Z$, which is attained. Both examples concern the stated frame and lattice hypotheses. No realization by the arithmetic period construction or historical attribution follows.

**Checks.** The companion script compares primal and dual profiles on 1,285 binary map families and checks 101,970 equalities for two-interval flags. It also tests 30,251 pinned assignments with separate caps and budgets, including 22,249 requiring rearrangement. The displayed complex examples use rational rank and frame identities, with a numerical check of the first scalar cutoff. Binary cases test the linear algebra only. No new Lean build is claimed.
