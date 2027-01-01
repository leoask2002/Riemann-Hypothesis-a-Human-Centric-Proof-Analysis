# G31 and J20 · When all the intervals must use one flag

The [previous calculation](incidence39.md) gives a test with simultaneous minors for fixed maps and arbitrary deficits. In the regime where a source can spend its entire deficit off a top line, a sharper answer holds **uniformly over all complex configurations**. An inequality for each subflag is necessary and sufficient. A short recursion checks them all.

## What the calculation measures

Keep the [original target and consumer](incidence39.md#the-test) and the same complex model. Fix target dimension $Q>0$, minimum $m$, source dimensions $n_i\ge1$, maxima $t_i$ and deficits $D_i$. Assume
$$
 D_i\ge (n_i-1)(t_i-m)\quad(t_i>m)
$$
and the earlier conditions $D_i\ge0$ and $D_i=0$ for line sources. Omit inactive words and maps with nonzero kernel. The latter can keep a top line in the kernel. Each remaining map has image an $n_i$-plane $P_i$. Split the range above $m$ at the distinct remaining caps. Use a nonincreasing list of target dimensions along these intervals, all below $Q$ and positive if an image must be met. Let $r_i$ be the dimension in the interval ending at $t_i$.

It suffices to have a single flag with $H_{r_i}\cap P_i\ne0$ for all $i$. A top line at the final active interval survives in every earlier one. All other source directions may be put at $m$ or below, spending the exact deficit. Conversely take the last retained target of every interval from any admissible filtration. These spaces meet the top images and making each constant on its interval can only lower cost. Thus the least uniform cost is $Qm$ plus the minimum of the sum of interval lengths times the chosen dimensions over lists passing the following test. With no constraints it is $Qm$. If no list passes, some configurations admit no solution with that minimum. The case $Q=1$ with an active injective map is one example.

## The subflag test

Select any subset of ranks $1,\ldots,Q-1$ and adjoin $0,Q$. Put $b_i$ equal to the least selected rank at least $r_i$. For **every** selection require
$$
 \sum_i (Q-b_i-n_i+1)_+ \ \le\ \sum_{a,b\ \mathrm{consecutive}} a(b-a).
$$
Necessity follows by forgetting the other ranks. For fixed flag each image must still meet $H_{b_i}$. The codimension on that image is the summand on the left by [the line count](incidence39.md#a-sharp-bound-when-only-top-lines-constrain-the-target). The right side is the dimension of the partial flag variety, by choosing subspaces from largest to smallest. If this inequality fails, the incidence projects to a proper closed subset of the product of image Grassmannians. There are finitely many dimension lists, so one general configuration excludes **all** failing lists simultaneously.

To check all selections put $F(0)=0$ and compute in increasing order
$$
 F(b)=\max_{0\le a<b}\left(F(a)-a(b-a)+\sum_{a<r_i\le b}(Q-b-n_i+1)_+\right).
$$
The predecessor of $b$ determines exactly which words are charged to it. The full test passes iff $F(Q)=0$, since choosing only the endpoints gives zero. This takes at most a quadratic number of choices in $Q$ per list, with one scan of the words per choice. A maximizing path exhibits a failed subflag when the result is positive.

## Proof of sufficiency

Set $c_i=(Q-r_i-n_i+1)_+$. Assign $c_i$ **distinct** rows $h>r_i$ to each word, with at most $k$ assignments from words of rank at most $k$ in each row $h$, for $1\le k<h$.

**Existence of assignments.** Send $c_i$ units from the source to word $i$, with capacity one from it to each $(h,r_i)$ for $h>r_i$. For each $h$ use a chain through $(h,1),\ldots,(h,h-1)$ and then the sink. The arc out of $(h,k)$ has capacity $k$. Integral saturation is exactly the requested assignment.

If saturation fails, take a minimum cut and let $S$ be its source-side words. Within a row the source-side vertices may be taken as an initial segment. Filling in all gaps before the last such vertex adds no outgoing chain cost and can only reduce the word-edge cost. If that segment ends at $k$ (zero for empty), its cost is
$$
 k+\#\{i\in S\mid k<r_i<h\}.
$$
Saturation failure means the sum of the row minima is less than $\sum_{i\in S}c_i$, after cancelling the source edges of the other words. Choose the **last** minimizing $0\le k<h$ in each row. This minimizes $k-\#\{i\in S\mid r_i\le k\}$ over a growing prefix. Take as selected ranks the successive weak record minima of this expression, starting at zero, and append $Q$. For consecutive $a,b$, every row $a<h\le b$ has chosen $k=a$. Row one has zero cost. The sum of the chain costs is therefore $\sum a(b-a)$ and each word in $S$ pays $b_i-r_i$ unit edges. Thus
$$
 \sum a(b-a)<\sum_{i\in S}(c_i-(b_i-r_i))
 \le\sum_i (Q-b_i-n_i+1)_+,
$$
a contradiction. Integer augmenting paths produce the required assignment.

**From assignments to planes.** Take the coordinate flag. Omit automatic conditions $c_i=0$. For each remaining word take a generic nonzero $v_i$ in the first $r_i$ coordinates. Form $P_i$ from this vector and the $n_i-1$ unassigned coordinate directions above index $r_i$. Its intersection with $H_{r_i}$ is precisely the chosen line. A flag tangent matrix $X$ is strictly lower triangular for the complete flag. For each word the linearized conditions are $(Xv_i)_h$ in its assigned rows. Indeed modulo $P_i+H_{r_i}$ those are exactly the remaining components. Locally one normalizes the common line and eliminates the other components using the independent columns of the two spaces, as in the one-interval calculation.

Within each row the vectors can be independent. Sort by $r_i$ and give the $j$th vector coordinate $j$ for this row's test. The capacity condition ensures $j\le r_i$. The corresponding determinant is therefore a nonzero polynomial. Finitely many such determinants can be nonzero simultaneously over the complex numbers even when a word occurs in several rows. Different rows use disjoint matrix entries. The differential in flag coordinates is onto. The implicit function theorem supplies solutions for an open neighborhood of the chosen images. The full incidence is closed and projection from the projective flag factor is closed. A nonempty complex open set is Zariski dense in this irreducible product, giving the assertion for every configuration.

## What independent checks miss

In dimension five prescribe $(r_i,n_i)$ equal to $(1,2),(1,4),(3,1)$ and three copies of $(4,1)$. The ordinary dimension checks on every subset of stages with only the explicitly assigned words pass. Each single retained rank also passes after transferring the requirements from all smaller ranks. But the subflag of ranks one and four has cost **eight against seven dimensions**. A general plane and hyperplane force a unique line in their intersection. That line, the line at rank three and the three further lines span dimension five. No four-space contains all five. Deleting any one requirement restores the uniform guarantee. This counterexample concerns the proposed tests, leaving the arithmetic theorem untouched.

For [the dimension-four example](incidence39.md#a-strict-loss-from-incompatible-choices), the exhibited special images have optimum four. The general images of the same dimensions have optimum **five**. The lists $(2,2)$ and $(3,1)$ fail, while $(3,2)$ passes. The first interval needs at least two dimensions for the two independent lines. These cases exhaust the cheaper possibilities by enlarging ranks if necessary.

[The executable](flag40.py) checks 3,916 small instances against exhaustive row selection, subflag enumeration and exact integer tangent tests, plus 1,500 further comparisons with flow. [Two earlier uses](methods40-uses.csv) obtain distinct representatives in a finite configuration and in a bipartite graph. They support the single-row selection step only. Both use the same Hall theorem. Neither proves the flag test. The deduction is model-generated and carries no whole G31 or J20 credit. The proof does not assert arithmetic realizability, cover smaller deficits by this recursion or transfer the result through the eleven conditions to the height inequality.
