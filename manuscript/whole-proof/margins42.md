# G31 and J20 · One pair of error bounds for the entire slope list

The [frame theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementFrameF.lean#L64-L99) gives two squared norm estimates before any slope threshold is chosen. [Review 24](ranks-twenty-four.md) used them separately at each threshold. Here we spend them once across **all** thresholds. We improve the separate mass tests even for integral maps over the Gaussian integers. The map-specific flag tests in [Review 25](flags-twenty-five.md) retain additional information. We keep the original height and lattice hypotheses. No claim is made that the example comes from the period construction.

## From the actual matrices to two lists of masses

Use the [original proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L168-L225), with $N>0$ source directions, $P$ ambient rows, $0<Q\le P$ retained rows. Form the increasing list $x$ of normalized source labels, $2\,\mathrm{slopeList}+c_K-h_i$, and the target list $y$ of $Q$ normalized labels $2\,\mathrm{slopeList}+c_K$, extended by $P-Q$ entries $+\infty$. Divide multiplicities by the field degree. This gives integer counts by the step rank equalities. The extra entries impose no restriction.

Multiply each ambient matrix by the square root of its positive weight, obtaining $F_i$. Use orthonormal bases adapted to the flags of source steps and, in the first $Q$ rows, the target steps. These are the nested **complex spans in the auxiliary coordinates**. Their dimensions agree with the ranks over the field by [the coordinate comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L62-L105). By [the slope argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L278-L306) the retained part of a column of label $x_j$ lies in the target step with labels at least $x_j$. The inclusion works at every real threshold, independently of the later integral range. Thus every nonzero entry from $j$ to $k$ has $x_j\le y_k$.

Normalize the squared absolute entries by their total $T>0$ and call their column and row sums $p_j,r_k$. These are probability vectors. At every cut $t$,
$$
 \sum_{x_j\le t}p_j\ \ge\ \sum_{y_k\le t}r_k .
 \tag{1}
$$
The converse for nonnegative entry masses follows by matching increasing quantiles of the two discrete distributions. Equivalently fill the lowest remaining target row from the lowest remaining source column. Running out of eligible mass would contradict (1). This converse concerns masses alone.

The Gram errors imply
$$
 N\sum p_j^2\le A=\frac1{1-e},\qquad P\sum r_k^2\le B=1+\eta .
 \tag{2}
$$
Indeed the diagonal entries of $\bigoplus_i F_i^*F_i$, with each source basis adapted separately, are $T p_j$. Its distance squared to the identity is at most $eN$, so $T>0$ and $T^2\sum p_j^2\le 2T-(1-e)N$. The first bound follows by completing the square in $T$. The diagonal of $\sum_i F_iF_i^*$ is $T r_k$ and its squared Hilbert–Schmidt norm is at most $BT^2/P$. Both statements hold in the adapted orthonormal bases. The off-diagonal terms can only increase the squared norms.

## Exact test for the two simultaneous mass bounds

Draw the cumulative fractions of **counts** at all cuts, $X=\#\{x_j\le t\}/N$, $Y=\#\{y_k\le t\}/P$, including $(0,0),(1,1)$. Keep the upper concave boundary, including an initial vertical or final horizontal segment when present. Equivalently pool consecutive segments whenever their slopes increase or agree. A vertical slope is infinite. Omit zero-length steps. Write $(a_i,b_i)$ for the increments of the pooled segments. Every unpooled point lies on or below its chord.

For $0<\theta<1$ define
$$
 H(\theta)=\sum_i\frac{a_i b_i}{\theta b_i+(1-\theta)a_i}.
$$
There exist masses satisfying (1) and (2) **if and only if**
$$
 \big[\theta A+(1-\theta)B\big]H(\theta)\ge1
 \quad\text{for every }0<\theta<1 .
 \tag{3}
$$
With rational inputs this is a finite polynomial sign test after clearing the positive denominators. A single failed rational weight certifies impossibility.

**Proof.** Minimize $\theta N\sum p_j^2+(1-\theta)P\sum r_k^2$ under (1) and the two simplex constraints. If $H=0$, all target entries precede all source entries and there can be no coupling. Otherwise give the same mass to each side of block $i$, namely
$$
 m_i=\frac{a_i b_i}{H(\theta)\,[\theta b_i+(1-\theta)a_i]}.
$$
Distribute it uniformly within each side. A one-sided block gets zero. At an interior cut of a positive block the fraction of its source count already passed is at least the corresponding target fraction, by the chord inequality. This proves (1). The objective is $1/H$.

To see minimality, let $P_i,R_i$ denote the two block totals of a competitor. In the supporting linear form at the candidate the coefficients, omitting a common factor two, are
$$
 c_i=\frac{\theta b_i}{H[\theta b_i+(1-\theta)a_i]},\qquad
 d_i=\frac{(1-\theta)a_i}{H[\theta b_i+(1-\theta)a_i]} .
$$
These equal the appropriate derivatives divided by two on each existing side. The formula also defines the unused coefficient on an empty side. Since $c_i+d_i=1/H$ and the $c_i$ decrease weakly with the slopes, the linear change is proportional to $\sum_i c_i(P_i-R_i)\ge0$ by summation by parts and (1) at the pooled cuts. Convexity proves the minimum.

Finally take the set of pairs of attained quadratic costs plus the nonnegative quadrant. It is closed by compactness of the feasible masses and convex by convexity of the costs. If $(A,B)$ were outside this set, strict separation would give a nonzero nonnegative linear combination violating the required minimum. Normalize its two coefficients to sum to one. Endpoint weights follow by continuity of the minimum over the compact feasible set. This proves sufficiency. The condition is necessary for the full matrices, with no general claim of sufficiency for matrices or lattices.

## Turning the test into a bound on the mean

Fix a known floor $m$ for the finite target labels. Round each finite label **down** to the largest value below or equal to it in $\{m\}\cup\{x_j:x_j\ge m\}$. Every allowed pair remains allowed, since no source value is crossed. The smallest sum of a rounded list satisfying (3), divided by $Q$, bounds the target mean below. This is a finite enumeration. Keep the extra infinite rows out of the sum. One may also impose any of the earlier rank tests before taking this minimum.

## An attained strict improvement

Use $N=8$, $P=Q=4$, $Z=\log 4$, floor zero, labels measured in units of $Z$. Let the source multiplicities at $0,1,2$ be $(2,2,4)$, and take $e=2/27$, $\eta=2/25$. Thus $A=B=1+2/25$. For target multiplicities $(2,1,1)$ both separate cuts pass. At the first cut the count fractions are $1/4,1/2$ and at the second $1/2,3/4$. In either case the gap $1/4$ is smaller than
$$
 \sqrt{(2/25)(1/4)(3/4)}+\sqrt{(2/25)(1/2)(1/2)} .
$$
These are the allowable one-cut departures by Cauchy–Schwarz, attained by constant densities on each side of the cut. The separate cuts allow at most two target entries at zero and at most three below two. The smallest sum they allow is three.

The three slopes for $(2,1,1)$ are $2,1,1/2$. At $\theta=1/2$, $H=1/3+1/4+1/3=11/12$, so the necessary cost $12/11$ exceeds $27/25$. This excludes the unique rounded list with sum three. Hence the actual target mean is at least **$Z$**, improving $3Z/4$ from these separate tests.

**Realization.** Use $K=\mathbb Q(i)$, eight Gaussian lines with identity frames and the Gaussian target of rank four with metric frame $\operatorname{diag}(1,1,4,4)$. Use identity auxiliary coordinates. As in [the earlier realization](flags-twenty-five.md#strict-gain-with-a-tight-frame), the label of an axis with frame entry $d$ is $2\log d$. In detail the two coordinate planes of equal length are semistable. A Gaussian sublattice in either plane has a nonzero integral maximal minor in an independent basis, so its normalized volume per complex rank is at least that of one equal-length coordinate line. Intersecting a sublattice with the shorter plane and projecting onto the longer one gives the corresponding product lower bound by orthogonal projection. The two planes therefore give the two slope blocks. The target multiplicities are $(2,0,2)$.

Map the first two lines separately to the two unit axes and the remaining six alternately to the two short axes. Use height bounds $0,0,-Z,-Z,-2Z,-2Z,-2Z,-2Z$, valid since the actual short-axis height is $-2Z$. Take $s=5Z/4$, $u=3Z/4$, $HH=s$ and $\delta=0$. Put $T=200/27$ and weights $T p_j$ with $p_j=9/50$ on the first two axes' sources and $8/75$ on the other six. Directly the normalized source error is $133/2187\le2/27$ and the relative target excess is $49/625\le2/25$. All maps are integral. This attains the improved bound under the frame hypotheses.

For comparison, at the larger errors $e=1/12$, $\eta=1/11$, the formerly excluded list is attained. Use frame $\operatorname{diag}(1,1,2,4)$, the same heights and one, one, two and four copies of the respective axes. For $T=22/3$ use masses $2/11$ on the first two columns, $3/22$ on the next two and $1/11$ on the last four. Both inequalities are equalities. This tests the scale at which the obstruction disappears.

[Exact tests](margins42.py) compare 9,075 weighted minima with enumeration of possible active cuts. For a fixed equality pattern, strict intermediate inequalities allow unconstrained averaging inside each positive block, so at an optimum the two within-block densities are constant. Zero block totals may be dropped. The script tests the proportional minimizer and its feasibility for every partition. It also checks 576 two-bin decisions and both integral examples. [Earlier applications](methods42-uses.csv) concern the pooling procedure. The simultaneous arithmetic estimate is an audit deduction. It gives no whole G31 or J20 witness and leaves the eleven height conditions in place.
