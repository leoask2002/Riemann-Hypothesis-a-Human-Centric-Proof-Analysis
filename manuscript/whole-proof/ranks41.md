# G31 and J20 · A uniform rank test for arbitrary deficits

[Review 39](incidence39.md) decides a fixed complex configuration. [Review 40](flag40.md) solves the uniform problem when all losses can be spent outside a top line. What happens for smaller losses? Even a map with a kernel may force a positive contribution. Here is a finite rank test for the **largest minimum target sum over all complex maps of the given ranks**. It uses one matrix of flag variations for every word and interval together.

The [projected rank argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameLinearAlgebraFirst.lean#L77-L221) is used in [the frame bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L388-L388). This calculation varies the images in the complex relaxation only. An arithmetic family may have additional incidences, and the minimizer may have no arithmetic realization.

## The criterion

Use the data and admissibility conditions of [the fixed test](incidence39.md#the-test). In particular $A_i:V_i\to W$ has source dimension $n_i$, target dimension $Q$, prescribed rank $d_i$, image $P_i$ and dual $B_i$. Keep maxima $t_i$, deficits $D_i\ge0$ (zero on line sources), minimum $m$ and $z=\max(m,\max_i t_i)$. Only $P_i$ matters for $\dim B_i U_j$, since the dual of the surjection onto $P_i$ is injective.

Choose sets $I_i\subseteq\{1,\ldots,Q\}$ of size $d_i$. Put $r_{ij}=\#\{s\in I_i:s\le j\}$. These are the desired ranks on the prefixes $U_j$ of a complete dual flag. Form columns and covectors in a fixed basis,
$$
 v_{is}=e_s+\sum_{\ell>s,\ \ell\notin I_i}y_{i\ell s}e_\ell,\qquad
 w_{it}=e_t^*-\sum_{k<t,\ k\in I_i}y_{itk}e_k^*.
$$
Take $s\in I_i$, $t\notin I_i$. Use the same variable each time the three indices agree. Build a matrix with columns indexed by $a<b$ and one row for each $(i,s,t)$ with $t<s$. That row gives the coefficients of
$$
 w_{it}Xv_{is}
$$
in the **shared** strictly upper triangular matrix $X$. Keep the sets iff the matrix has full row rank over the rational function field of the $y$'s. Empty row sets pass. With $c$ rows each maximal minor has degree at most $2c$. Testing the grid $\{0,\ldots,2c\}$ in every variable suffices by repeated univariate interpolation. Expanding the exterior product instead avoids a grid search.

For each passing choice use [the ordered duration program](incidence39.md#the-test) with exactly these $r_{ij}$. In each cap interval $b$, durations $x_{bj}$ sum to its length. Used indices are nondecreasing across intervals, $1\le j\le Q$. Whenever $i$ is active require $r_{ij}<n_i$ on the support, and charge $r_{ij} x_{bj}$ against its total budget $D_i$. The answer is $Qz$ minus the largest feasible $\sum j x_{bj}$ over all choices. If $z=m$ the answer is $Qm$. If no choice is feasible with $z>m$, a general configuration has no admissible filtration.

## Why this tests the worst case

For the coordinate dual flag, ranks of the first $j$ rows of an image basis increase at the pivot rows. Normalizing these rows to the identity gives exactly the displayed columns. Each free entry varies independently. For fixed sets $I_i$ consider the algebraic map from $\mathrm{GL}(W)$ times the product of these coordinate cells to the product of Grassmannians, sending $(g,(P_i))$ to $(gP_i)$. Its image consists of the configurations admitting the exact ranks in some common flag. Every flag is obtained by changing basis.

Translate the differential back to the identity. The tangent space of each Grassmannian is $\operatorname{Hom}(P_i,W/P_i)$. In the bases just chosen the quotient coordinates are given by the $w_{it}$, which annihilate all the columns and evaluate to the identity on nonpivot coordinate vectors. Cell variations fill precisely the entries $t>s$ independently. The simultaneous group variation supplies the remaining entries $w_{it}Xv_{is}$ for $t<s$. Only $a\le t<s\le b$ appears, so discarding the other group entries loses nothing. This proves the rank criterion for an onto differential somewhere.

An onto differential gives a complex open subset of the image by the submersion theorem. The image is constructible by Chevalley's theorem, so density in this irreducible product gives a nonempty Zariski open subset. If the differential is nowhere onto, Sard's theorem gives measure zero in coordinate charts. A dense constructible image would contain a Zariski open set, which is impossible. Since there are only finitely many choices, on one common nonempty open subset exactly the passing profiles occur.

For any passing profile the **weak** conditions $\dim B_i U_j\le r_{ij}$ hold for some flag over **every** configuration. These determinantal conditions are closed, and projection from the projective flag factor preserves closedness. Thus the image contains the closure of the dense set above. A rank decrease can only reduce a deficit charge and increase the space available for a top line. As in Review 39, one can spend an unused deficit by lowering a direction off that line. Consequently an optimum for general configurations gives an upper bound everywhere. Conversely at a general configuration any feasible filtration yields one of the passing exact profiles, by completing the nested annihilators to a flag. The bound is attained there. For an exceptional fixed family use the fixed test, since the uniform value may overestimate its minimum.

## Two ways a dimension count fails

**Two complementary three-planes in dimension six.** Put $n_i=d_i=3$, $m=0$, $t_i=D_i=1$. Asking a retained three-space to meet each image in at least two dimensions gives codimension four per condition, eight in a nine-dimensional Grassmannian. It is impossible for complementary images. The exact profile $I_1=I_2=\{1,4,5\}$ fails. Even varying dimensions during the interval cannot improve the cost below four. Each source contributes integrated dimension at least two on $(0,1]$, and for complementary images these dimensions add. Keeping two directions from each throughout achieves four. The profile $\{1,3,4\}$ twice passes, using $j=2$ throughout.

**Three rank-one maps in dimension four.** Requiring $I_i=\{3\}$ for each map imposes six tangent equations on six coordinates. They involve only the four entries with $a\le2$ and $b\ge3$. Each pair passes, the triple fails. Geometrically three general lines cannot lie in one two-plane.

Now take sources of dimension two, $m=0$, $t_i=1$ and deficits $1/4,1/2,3/4$. The kernel can carry each top line, but each full source must remain until at least $1-D_i$. Putting the other direction exactly there and using the span of the images still required attains the integral of the span dimensions. The three successive quarter intervals cost dimensions $3,2,1$ for independent lines, $2,2,1$ for distinct coplanar lines, and $1,1,1$ for coincident lines. The last quarter costs zero. The minima are **3/2, 5/4 and 3/4** respectively. Dropping every map with a kernel outside the large-deficit regime would give zero.

## Independent calculations and historical scope

[The executable](ranks41.py) compares the exterior product to a separate test for two planes. Before normalizing pivot rows, each column has free entries in all rows at or below its pivot. A nonzero minor is equivalent to assigning distinct allowed rows, since its matching monomials use distinct variables. The required pivot blocks are invertible on a nonempty open set, compatible with any nonzero minor. Matching the largest lower limits first to the largest available row gives maximum size by exchange, skipping an impossible limit. A pair is in general position exactly when the combined rank is $\min(Q,d_1+d_2)$, since intersection dimension classifies pairs under simultaneous basis change. All 340 ordered pairs through dimension four agree, including 285 passing pairs. A separate span integral checks 35 deficit triples and the three fixed configurations above.

[Fan, Guo, Su and Xiong, and Nguyen-Dang](methods41-uses.csv) use Schubert transversality and general translates in actual intersection arguments. These are constituent analogies for the model. Proper intersection may be empty. Neither application certifies simultaneous feasibility with the separate budgets. This deduction has no new Lean verification, supplies no whole historical witness for G31 or J20 and leaves the eleven arithmetic obligations in place.
