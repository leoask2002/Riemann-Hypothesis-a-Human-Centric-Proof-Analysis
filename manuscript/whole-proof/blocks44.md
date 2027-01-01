# G31 and J20 · Exact error budgets for two source blocks

The [two frame errors](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementFrameF.lean#L64-L99) retain information about **which columns belong to the same source**. Here is an exact test, allowing unequal dimensions, ties, forbidden entries and the extra target rows, for the two-block complex relaxation. It yields a necessary test at every bipartition for more blocks. In a Gaussian example it raises the guaranteed mean from $3\log(4)/4$ to $\log(4)$. This is a new deduction under the frame hypotheses. It does not settle the period or height construction.

## From arbitrary matrices to two scalar intervals

Use [the label support](capacity43.md) at the specified place. Let $F_i$ be each matrix with the square root of the weight included. Column $j$ of source $i$ can use target row $k$ only for $x_{ij}\le y_k$. Extra rows have label $+\infty$. Write $N$ for the number of columns, $P$ for the number of rows, $H_i=F_iF_i^*$, $T=\operatorname{tr}(H_1+H_2)$. For the two given errors $0\le e\le 1/4$ and $\eta\ge0$, set $A=1/(1-e)$ and $B=1+\eta$. The source inequality implies $T>0$. Dividing both $H_i$ by $T$ gives positive semidefinite $U_i$ of combined trace one. The necessary inequalities are
$$
 N\sum_i \operatorname{tr}(U_i^2)\le A,\qquad
 P\operatorname{tr}((U_1+U_2)^2)\le B.
$$
Indeed the source error before normalization is $T^2\sum_i\operatorname{tr}(U_i^2)-2T+N$. Minimize this quadratic over $T$. Conversely $T=N(1-e)$ always works for a feasible normalized pair in the free complex problem. This does not rescale any prescribed arithmetic map.

Let $r_1,r_2$ be the largest matching sizes in the two allowed patterns, and $R$ the largest matching size using all columns together. Reject $R=0$. Put
$$
 d=r_1+r_2-R,\qquad s=R-d.
$$
Both are nonnegative. The exact criterion is a **common** $0\le q\le1$ with
$$
 N\left(\frac{(1-q)^2}{s}+\frac{q^2}{2d}\right)\le A,\qquad
 P\left(\frac{(1-q)^2}{s}+\frac{q^2}{d}\right)\le B. \tag{1}
$$
A zero denominator requires a zero numerator and contributes zero. In particular a single test of interval intersection suffices. For $sd>0$ the minima occur at $2d/(s+2d)$ and $d/(s+d)$ respectively. Checking only the two minima can miss an obstruction.

**Necessity.** Nonzero minors give matchings, so the joint column space has dimension at most $R$ and either block has rank at most $r_i$. Work in an $R$-space containing the joint range. List the eigenvalues of $U_1$ in decreasing order and those of $U_2$ in increasing order. Pairing them in this order can only **decrease** the cross trace. Indeed the squared overlaps of the two orthonormal bases form a doubly stochastic matrix. The first $k$ mixed entries of the second list have sum at least the sum of its $k$ smallest values, by the column caps of one and total weight $k$. Sum against the nonnegative successive differences of the first list. The source cost is unchanged.

Allow the first $r_1$ positions to carry the first list and the last $r_2$ to carry the second, padding by zeros. There are $d$ double positions and $s$ single positions. Put $q$ equal to the combined mass on double positions. Cauchy–Schwarz gives the two left sides of (1) as lower bounds, using $2d$ individual entries but only $d$ row sums there. No alignment within a prescribed arithmetic basis is assumed.

**Sufficiency with the original support.** Start with a joint maximum matching. In each colour separately extend the partial matching to a maximum of that colour by augmenting paths, allowing the other colour to share rows. An augmentation preserves every previously occupied row of that colour. The union therefore still contains at least $R$ rows. If it contained more, keeping just one edge on each occupied row would give a larger joint matching, since the column sets are disjoint. Exactly $d$ rows are shared. In each single row put one entry of squared modulus $(1-q)/s$ and in each shared row put one per colour of squared modulus $q/(2d)$. Leave unused columns zero, omit empty classes and restore the scale $T$. Both lower bounds are attained at once. The argument works even for arbitrary allowed entry patterns.

**Many blocks.** For a partition into groups of $a,b$ source blocks take the two matching ranks of the grouped patterns. Repeat the spectral argument for the two sums. The squared norm of the first sum is at most $a$ times the sum of squared norms in that group, and similarly for $b$. The first denominator $s$ in (1) can therefore be replaced in the **source** test by $a(R-r_2)+b(R-r_1)$ and $2d$ by $(a+b)d$, using weighted Cauchy–Schwarz on each class. Keep the row inequality unchanged. Require feasibility for each partition, allowing different $q$. This is only necessary. Merging can lose the individual source restrictions. For example three unit lines in two rows at angles $0,120,240$ degrees have row operator $(3/2)I$. Assigning each to a single coordinate at unit norm cannot do this.

## A sharp example on integral maps

Take $P=N=4$ with two sources of dimension two, $Z=\log4$, four source labels $Z$, target floor zero, $e=0$, $B=4/3$. The [prior test](capacity43.md) admits target labels $(0,Z,Z,Z)$ because deleting the first row leaves one segment with four columns and three rows. The rank alone requires three rows at or above $Z$. But for exactly three we get $r_1=r_2=2$, $R=3$, $s=2$, $d=1$. The source inequality forces $q=1/2$ and hence $B\ge3/2$. Thus all four labels must be at least $Z$. At $B=4/3$ the row condition forces $q=1/3$ and requires $A\ge10/9$, or $e\ge1/10$.

The three boundaries are attained under the original frame hypotheses. Use standard Gaussian lattices as in [Review 42](margins42.md), identity source frames, target frames as below, no extra rows, identity auxiliary target coordinates, unit weights and the coordinate injections in the table. With $X'^{-1}$ acting by $1/2$ on all image axes, [the squared operator norm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementPl.lean#L55-L62) is $1/4$. Take both heights $-Z$, $s_{\rm slope}=Z$, $u=Z$, $HH=Z$, $\delta=0$. The source minima and maxima before height adjustment are zero. The Gaussian minor argument gives exactly the target labels stated. Use the indicated invertible auxiliary $Y_i$ on each source in the order of its two images. These change the frame errors without changing the integral injections or their heights.

| Target frame | Ordered axes | Squared diagonal of each $Y_i$ | $e$ | $B$ |
|---|---|---|---:|---:|
| $(2,2,2,2)$ | $(1,2),(3,4)$ | $(1,1)$ | $0$ | $1$ |
| $(1,2,2,2)$ | $(2,4),(3,4)$ | $(1,1)$ | $0$ | $3/2$ |
| $(1,2,2,2)$ | $(2,4),(3,4)$ | $(6/5,3/5)$ | $1/10$ | $4/3$ |

## A further obstruction for any number of blocks

Let $r_{-i}$ be the joint matching rank with block $i$ deleted. Put $z=\sum_i(n_i-r_i)$ and $o=\sum_i(R-r_{-i})$, with $n_i$ the column count. Now $G=F^*F/T$ has trace one. It is supported in an $R$-dimensional subspace $V$ of the source for which
$
 \dim(V\cap E_i)\ge R-r_{-i},\qquad
 \dim(V^\perp\cap E_i)\ge n_i-r_i,
$
where $E_i$ is the coordinate block. For rank $R$, take the row space, meaning the range of $F^*$. Projecting it to the other blocks has dimension at most $r_{-i}$, and projecting to $E_i$ has dimension at most $r_i$. For lower rank add a small multiple of a maximum matching matrix. A matching minor is then a nonzero polynomial in the perturbation parameter. Take orthogonal projections along a sequence of rank $R$ perturbations tending to the original matrix and pass to a convergent subsequence. The limit still has rank $R$ by trace, contains the original row space and satisfies the same projection rank bounds by closedness of the minor conditions.

Select orthonormal sets of the indicated sizes in each intersection. Their unions span respectively $L$ and $Z_0$ of dimensions $o$ and $z$. Write $v=\operatorname{tr}(G|_L)$ for the trace of the compression. Necessarily $0\le v\le1$ and
$
 N\left(\frac{v^2}{o}+\frac{(1-v)^2}{N-z-o}\right)\le A,\qquad
 P\left(\frac{v^2}{o}+\frac{(1-v)^2}{R-o}\right)\le B. \tag{2}
$
Indeed, in a block basis extending both sets, the sum of squared diagonal entries bounds the block Gram cost from below, with zero contribution on $Z_0$. In a basis of $V$ extending the first set it bounds the full Gram cost from below. Apply Cauchy–Schwarz within each part. Use the same zero convention as in (1).

**A failure of all the grouped tests together.** Give three blocks of two columns full support on five rows. With $e=\eta=0$ the earlier pooled test passes. Every bipartition has $r_1=2,r_2=4,R=5,d=1$. Taking $q=1/5$ gives grouped costs $6(16/175+1/75)<1$ and $1$. Yet $o=3,z=0$ and the source equality in (2) forces $v=1/2$. It follows that $B\ge 5(1/12+1/8)=25/24$. This is sharp. Take one distinct coordinate axis in each block from the first three rows and take the second column of each block at angles $0,120,240$ degrees in the last two rows. The blocks are isometries. The row eigenvalues are $1,1,1,3/2,3/2$. This sharpness example is complex. No integral realization is needed here.

[Independent checks](blocks44.py) enumerate allowed patterns, test exact costs of the matching construction and verify both examples.

## Earlier applications and limits

[Floater](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/196810/source0.tex#L200-L208) uses opposite ordering in [the proof of the weak determinant bounds](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/196810/source0.tex#L277-L310). The doubly stochastic matrix comes from the squared entries of a unitary. The resulting trace estimate bounds an exponential inside a unitary integral. This is a close earlier use of the spectral step in this deduction. It does not give the matching construction or either arithmetic error test.

[Friedberg and Offen](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/121596/source0.tex#L553-L575) insert a regularized theta lift into a distribution, absorb a test function into the vector, then [unfold over relevant orbits](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/121596/source0.tex#L580-L600). The regularization and stabilizer conditions matter. This was tested against the [iterated column](geometry-twenty-three.md). Iterating integrations over different variables in one unfolding gives no chain of new target spaces, integral transfers and accumulated height costs. The [failed comparison](blocks44-uses.csv) stays open.
