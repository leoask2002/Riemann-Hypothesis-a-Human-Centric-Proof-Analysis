# G31 and J20 · A finite test that keeps the same filtration

The [original projected rank bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameLinearAlgebraFirst.lean#L77-L221) enters [the frame estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L388-L388). [Review 38](extrema38.md) fixed one line for every extremum. We can eliminate the choice of those lines and test all intervals at once. The result is exact in the [complex flag model](flags-twenty-five.md), with the projected maps fixed at the original place. The model retains image inclusions, dimensions, extrema and separate deficits. It does not impose arithmetic realizability of its flags.

## The test

Keep $A_i:V_i\to W$, $B_i=A_i^\vee$, $n_i=\dim V_i\ge1$, $Q=\dim W>0$, target minimum $m$, source maxima $t_i$ and deficits $D_i\ge0$. Require $D_i=0$ for a line source. Set $z=\max(m,\max t_i)$. If $z=m$ the least target sum is $Qm$. Otherwise split $(m,z]$ at the caps into successive intervals of lengths $l_b$ and active sets $S_b$.

1. Use a complete dual flag $U_1\subset\cdots\subset U_Q=W^*$, $\dim U_j=j$. Enumerate upper ranks $r_{ij}$ from zero through $\min(n_i,j)$. Check **one** simultaneous condition $\dim B_iU_j\le r_{ij}$. In fixed bases impose all minors of order $r_{ij}+1$ on $B_i$ times the first $j$ columns of a common matrix $X$, with $s\det X=1$ for another scalar $s$. With exact algebraic entries, ideal membership of one decides infeasibility over $\mathbb C$. This is a finite criterion. For unspecified complex constants it is an incidence condition, without a claim of numerical decidability.
2. Enumerate nonempty index supports $J_b\subseteq\{1,\ldots,Q\}$ with $\max J_b\le\min J_{b+1}$. Require $r_{ij}<n_i$ at every $j\in J_b$, $i\in S_b$. For those supports maximize $\sum_{b,j}j x_{bj}$ subject to
$$
 x_{bj}\ge0,\quad \sum_{j\in J_b}x_{bj}=l_b,\qquad
 \sum_{b:i\in S_b}\sum_{j\in J_b}r_{ij}x_{bj}\le D_i .
$$
3. Subtract the largest feasible maximum from $Qz$ to get the least target sum. If no choice works, the prescribed data are infeasible.

**Proof.** Clip target entries above $z$ to $z$. This keeps every active inclusion. The annihilators of the retained target spaces are nested and nonzero immediately above $m$. Complete them to a flag, using the actual ranks and the lengths spent at each dimension. Each retained top line forces the corresponding image rank to be strictly less than $n_i$. Integrating ranks costs at most the given deficits.

Conversely, use any flag passing the simultaneous test. In each interval spend the prescribed durations in increasing dimension, skipping zeros. The target space is $U_j^\perp$ and each active source is $A_i^{-1}U_j^\perp$. The actual rank cost can only decrease under an upper-rank test. For a word, the last active source space is nonzero, so any line in it works throughout that word. The first target annihilator supplies a common minimum direction. Give directions missing immediately above $m$ label $m$ and assign the rest by the last threshold at which they are retained. The intervals are open on the left. To spend any residual deficit, lower a source direction outside the chosen top line. This only shrinks retained subspaces. An inactive word can start constant at its cap. The one-dimensional condition excludes an impossible residual deficit. Integrating the target dimensions proves the formula.

## A strict loss from incompatible choices

Take $W=\mathbb C^4$, $m=0$. Two inclusions have images $\langle e_1,e_2\rangle,\langle e_1,e_3\rangle$, caps two and deficits two apiece. Add the two lines $\langle e_2\rangle,\langle e_3\rangle$, each with cap one and zero deficit.

In $(0,1]$ a target of dimension two must be $\langle e_2,e_3\rangle$. In $(1,2]$ a target of dimension one must be $\langle e_1\rangle$. Both separate minima are attainable. Their sum is three. But a nested solution using dimension one for any positive duration in the second interval must include $e_1$ throughout the first and therefore costs at least four. Otherwise the second interval already costs at least two. Keeping $\langle e_2,e_3\rangle$ throughout attains four, with labels $(2,2,0,0)$ and source labels $(2,0)$ on each plane. Thus **four is exact** even allowing arbitrary breakpoints. This also explains why the simultaneous minors cannot generally be replaced by checks on individual intervals.

## A sharp bound when only top lines constrain the target

Take one interval, $m=0$, $t_i=1$, $D_i=n_i-1$. Drop maps with nontrivial kernel from the incidence problem since their top lines can lie in the kernel. For the remaining maps let $P_i=A_iV_i$, of dimension $n_i$. The exact minimum target sum equals the smallest dimension $r$ of a subspace $H\subset W$ meeting every $P_i$ nontrivially, provided $r<Q$. Indeed each image of a top line must lie in the retained target throughout $(0,1]$. Conversely take one such line for each source and label the remaining directions zero. If $r=Q$, the minimum zero is impossible. With no remaining map take $r=0$.

For **all** configurations of the given dimensions a meeting space of dimension $1\le r<Q$ is guaranteed exactly when
$$
 \sum_i c_i\le r(Q-r),\qquad c_i=\max(0,Q-r-n_i+1).
$$
The guarantee is sharp for a general complex configuration. A special family can allow a smaller $r$.

For fixed $H$ the condition on $P_i$ is automatic for $c_i=0$. Otherwise choose a line of $H$ and an $n_i$-plane containing it. This has dimension $r-1+(n_i-1)(Q-n_i)$, with a unique line when the intersection has dimension one. The codimension is $c_i$. Varying $H$ adds $r(Q-r)$ parameters, so failure of the inequality rules out a general configuration.

For sufficiency decompose $W=H\oplus K$, $\dim K=Q-r$. For each positive $c_i$ take a line $\lambda_i$ in $H$ with any at most $r$ chosen vectors independent, for example Vandermonde columns. Assign $c_i$ different rows of $K$ to that index in cyclic order, continuing where the preceding assignment ended. Every row receives at most $r$ assignments. Form $P_i$ from $\lambda_i$ and the $n_i-1$ unassigned coordinate directions of $K$.

At this point a perturbation of $H$ is a graph with tangent $D:H\to K$. Linearizing the condition of intersection modulo $H+P_i$ reads exactly the assigned rows of $D$ evaluated on $\lambda_i$. Indeed changing the common vector along $H$ and $P_i$ removes all other components. In a chart one may normalize its $\lambda_i$ coordinate to one and eliminate the remaining components by an invertible minor, leaving $c_i$ equations. Row by row these evaluations are independent. The implicit function theorem now supplies a meeting plane for all nearby configurations. The incidence conditions are closed rank conditions on a product of Grassmannians. Projection from the projective $H$ factor is Zariski closed. Its image contains a complex open set and is therefore the full irreducible parameter space. This last step uses complex geometry. It need not give a real solution over real data.

## Two earlier uses and a field check

For four planes of dimension two in dimension four, $r=2$ gives equality. In projective language this is the four-line problem. [Borisov](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/162292/source0.tex#L4459-L4469) [uses the degree-two calculation and gives a quadric proof](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/162292/source0.tex#L4473-L4483). [Pratt, Sodomaco and Sturmfels](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/195125/source0.tex#L1508-L1534) [use the discriminant](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/195125/source0.tex#L1535-L1549) to detect coalescing solutions. For the latter description one needs a proper line section of the Plücker quadric. Four coincident lines give infinitely many transversals. [The two records](methods39-uses.csv) are constituents of the new model only. They address the same classical problem and carry no whole G31 credit.

Take two coordinate planes in $\mathbb C^2\oplus\mathbb C^2$, the diagonal and the graph of the quarter-turn $R(x,y)=(-y,x)$. A meeting plane must be a sum of one line from each coordinate plane. The diagonal forces the two lines to agree. The graph then forces this line to be invariant under $R$. There are exactly two over $\mathbb C$ and none over $\mathbb R$. Replacing $R$ by a nontrivial Jordan block produces just one invariant line, and the identity gives infinitely many. The count of solutions alone says nothing about arithmetic descent.

[Finite checks](incidence39.py) test rank and nesting constraints, the row assignment, the sharp example and the field obstruction. The eleven arithmetic conditions and the passage to the height estimate remain open.
