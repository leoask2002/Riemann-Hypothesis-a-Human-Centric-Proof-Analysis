# What does one more factor buy?

The [four comparisons](period46-uses.csv) isolate two concrete uses. The first takes a scalar after iterating correspondences. The second pays for boundary vanishing with the weight of a single product. Neither closes [G31](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) or [J20](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132-L155). The dates are archival retrieval dates, 5 October 2026 for both author texts. The pinned archive commit is dated 16 November 2026. We have no evidence that these texts influenced the RH work or arose independently of all earlier comparisons.

## G31 · An order of differentiation

[ColumnChain.col](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L55-L71) composes kernels with inverse stabilizer weights and determinant factors. [PeriodMap.PtilCol](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L192-L195) then evaluates and lowers the resulting column and takes the period. [ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L114) requires the size estimates on the very data tied to the points. See [the intervening constructions](g31-global.md) for the common column and its lattices.

Feng, Yun and Zhang, *Arithmetic volumes of moduli stacks of Shtukas*, arXiv:2601.18557v1, [iterate modifications](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/193399/source0.tex#L2270-L2276). For a rank $n$ bundle of degree $D$ on the double cover they [insert a top Chern class in a pull-push, iterate, then take a graded Frobenius trace](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/193399/source0.tex#L3997-L4013). They apply [the nonsplit volume theorem](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/193399/source0.tex#L3873-L3878) to the [unitary components](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/193399/source0.tex#L4021-L4066), verifying the commutation requirement by reference to their example. The one-step operator on each leg is
$$
(-1)^{n-1}\left(-D+\frac{2}{\log q}\sum_i\partial_{s_i}\right).
$$
With even $r$ the signs cancel. Each component contributes $q^{n^2(g-1)}(\log q)^{-r}$ times the order-$r$ derivative at zero of $q^{-Ds}L_{X,U(n)}(2s)$. The theorem sums two components. The constituent is the passage from successive weighted correspondences to **one evaluation after composition**. The linear functional and the spaces differ from those in the RH chain.

**Check on the proposed gain.** In the dimensionless diagonal variable $z$, the signed power has unsigned part $(2\partial_z-D)^r$. The degree-$r$ Taylor polynomial of $\exp(Dz/2)$ has constant term one and gives zero at the origin after this operator for every $r>0$. This rules out a positive lower bound from the order and constant term alone. It says nothing about realizability by a particular $L$-function. This comparison supplies no price in norm, lattice slope or height. Keep G31 at its earlier trade-off grade.

## J20 · How the weights constrain all fifteen orders

The [minor](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132-L155) supplies an order. The [product estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/RigFactorWeightedHomogeneousLetter.lean#L108-L123) reads multiplicities of specific factors. In the [full path](j20-review.md) this helps choose weights. The [size estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507-L592) runs on a different arm before [the meeting](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopPlug.lean#L12-L15). A bound detached from those choices cannot close J20.

Cléry and van der Geer, *Tautological Modular Forms of Level Two and Degree Two*, arXiv:2605.13300v1, [push forward an effective divisor](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/200492/source0.tex#L746-L759). In [Finbasis, rijcoeff and the proposition](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/200492/source0.tex#L798-L818) let $c_\pi$ count each of the ten unordered partitions into triples and $d_i$ the six marked divisors. For a pair $ab$, write $ab\sim\pi$ when both letters are in the same block. Their class formula gives
$$
j=\sum_i d_i,\quad 2k=j+\sum_\pi c_\pi,\quad
4r_{ab}=\sum_{\pi:ab\sim\pi}c_\pi+\sum_{i\notin\{a,b\}}d_i .
$$
[The first example](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/200492/source0.tex#L819-L830) takes the six partitions separating 1 and 2 and $d_1=d_2=1$ alone. It has weight $(2,4)$, $r_{12}=0$ and fourteen ones. [The next](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/200492/source0.tex#L831-L836) doubles $(123)(456)$ and $W_1,W_2,W_3$. It gives twelve ones and three twos, at 45, 46 and 56. Its displayed class and the proposition give $(6,4)$. The printed $(4,6)$ reverses those entries under the [stated convention](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/200492/source0.tex#L923-L928). The register preserves the discrepancy.

### A converse at the level of the displayed coefficients

We derive the following exact feasibility test. Count six interior pairs per partition and ten pairs avoiding any marked letter. Then
$$
\sum_{a<b}r_{ab}=3k+j,\qquad \min r_{ab}\le\lfloor(3k+j)/15\rfloor
$$
for integral orders. Both examples attain the upper bound at their computed weights.

Let $R_a$ be the sum on the five pairs incident to $a$, $T_\pi$ the sum on the six pairs inside the blocks, and $B=k+j/2$. Then
$$
d_a=B-R_a,\qquad c_\pi=T_\pi-B.
$$
Indeed $4R_a=2\sum c_\pi+4(j-d_a)$. Two different partitions share two interior pairs, since their four intersections have sizes $2,1,1,2$ up to order. Each letter is avoided by four interior pairs. Therefore $4T_\pi=4c_\pi+2\sum c_\pi+4j$. These give a left inverse for the map from sixteen rational coefficients to $j$ and fifteen orders, with $k=(\sum r-j)/3$. The spaces have equal dimension so the inverse works in both directions.

For prescribed nonnegative integral $j,k,r$ with the correct total, nonnegative integral generators exist exactly when $j$ is even and $\max R_a\le B\le\min T_\pi$. At a constant profile all $d_i=j/6$ and all $c_\pi=(2k-j)/10$. For instance $(6,8)$ permits uniform order two by taking all generators once. Concentrating the same total 30 on one pair makes an incident $d_a$ negative. Uniform order one at $(3,4)$ instead forces half-integral coefficients. A total alone loses both obstructions.

[Exact tests](period46.py) check both linear inverses on bases, all 65,536 binary inputs, the examples and 2,520 signed differential cases. These deductions concern the displayed class formulas. They do not certify descent of every prescribed section, exclude extra vanishing, or identify the boundary orders with the RH minor.
