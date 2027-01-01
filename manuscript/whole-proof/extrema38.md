# G31 · Keeping the prescribed extrema in the rank test

[Review 37](frame37.md) supplied a rank certificate when each source maximum is a cap and the target minimum is a floor. There is a direct way to keep the **attained** values as well. It also bounds all the prices in the dual calculation by one. This concerns the [actual projected maps](flags-twenty-five.md#which-maps-are-fixed) used by [the slope estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L310).

## Feasibility on one set of directions

Use the notation of [the exact flag problem](flags-twenty-five.md#separate-word-budgets-also-admit-an-exact-flag-test). The maps $A_i:V_i\to W$ are fixed, $Q=\dim W>0$ and $B_i=A_i^\vee$. The target minimum is $m$, the word maxima are $t_i$ and their total deficits are $D_i\ge0$, with zero deficit for a one-dimensional word. Only $t_i>m$ are active at some point. Write $z=\max(m,\max_i t_i)$. For $z=m$ the minimum target sum is $Qm$. Otherwise choose a line $J\subset W^*$ in the annihilator of the retained target step immediately above $m$ and top lines $L_i\subset V_i$ for active words. On the successive intervals of lengths $l_b$ between $m$ and $z$ split at each cap, let $S_b$ be the active indices and
$$
 E_b=\left(\sum_{i\in S_b} A_i L_i\right)^\perp,\qquad r_i=\dim B_i J.
$$
For these **same lines** the exact flag problem is feasible if and only if
$$
 J\subseteq E_1,\qquad (t_i-m) r_i\le D_i\quad(t_i>m).
$$
Indeed every allowed annihilator contains $J$, so each active rank costs at least $r_i$ at every threshold. Conversely use $U=J$ on every interval. The $E_b$ are increasing. The retained source space $\ker(U A_i)$ still contains the prescribed top line, where the kernel means all vectors killed by every functional in $U$ after applying $A_i$. Any unused deficit can be spent by lowering another direction. The one-dimensional restriction ensures there is no remainder when there is no other direction.

One can also decide whether **any** choice of lines is feasible. Form $P=\sum_{D_i<t_i-m} A_i V_i$. Then feasibility is equivalent to $\dim P<Q$. Necessity follows because every such $r_i$ must be zero. Conversely choose $J$ annihilating $P$. An active one-dimensional source has $D_i=0$ and is already covered. In higher dimensions the kernel of the functional $JA_i$ contains a line even if its rank is one. This decides feasibility without a search over lines. It does not decide optimality.

## A quotient with prices between zero and one

For feasible lines put $\delta_i=D_i-(t_i-m)r_i$ for the active words and let $\bar B_{bi}:E_b/J\to V_i^*/B_iJ$ be induced by $B_i$. Define
$$
 d_b(y)=\max_{X\subseteq E_b/J}\left(\dim X-\sum_{i\in S_b} y_i\dim \bar B_{bi} X\right).
$$
For these lines the least possible target sum is
$$
 Qz-(z-m)-\min_{0\le y_i\le1}
 \left(\sum_i y_i\delta_i+\sum_b l_b d_b(y)\right).
$$
Here the price sum only includes words active somewhere. For the full exact problem take the **minimum of the target sums** over feasible line choices. A price vector may depend on the chosen lines. Optimizing the lines independently by interval would change the problem.

To prove the formula, the correspondence $U\mapsto U/J$ subtracts one from each admissible dimension and $r_i$ from each image rank. The integral of the constant one is $z-m$. The remaining finite rank-profile program is feasible by the zero subspace. Its linear programming dual is the displayed cost with $y_i\ge0$, by the length and budget multipliers of [Review 37](frame37.md). The flag attainment argument in [Review 25](flags-twenty-five.md) applies on the original $U$ spaces with these fixed lines.

To see why the upper bound on a price loses nothing, take $y_i\ge1$. In an active interval replace $X$ by $X\cap\ker\bar B_{bi}$. This loses exactly $\dim\bar B_{bi}X$ dimensions, eliminates that entire charge, and can only decrease every other charge. Thus a maximizer exists inside the kernel even at price one. The defect is constant for that price from one onwards. Reducing the price to one weakly lowers its budget cost since $\delta_i\ge0$. Repeat for every word. The bounded dual with one additional real variable for each defect has rational inequalities, so a rational optimum exists. Apply the [square rank test](frame37.md#converting-each-defect-to-a-rank-test) to the quotient maps at those prices. A zero-dimensional quotient has defect zero without any test.

**Simultaneity check.** For fixed prices the largest maximizing spaces in the original coordinates form an increasing flag. The objective on an interval is supermodular by submodularity of the image dimensions. Maximizers are closed under sum and intersection. If $U,V$ are the largest maximizers on earlier and later intervals, $U\cap V$ is allowed earlier and $U+V$ later. Their combined objective can only increase, since each word active only earlier incurs weakly less rank cost. Both must maximize, hence $U+V=V$. This flag need not spend the correct deficits. Mixtures of tied maximizers can be necessary.

## Strict tests

Take one identity map in dimension two with $m=0$, $t=1$, $D=2$. Free caps and floor permit the zero target sum. With the maximum and minimum attained, $E_1=J$ for any compatible directions. The quotient is zero and the answer is one. The source labels $(1,-1)$ and target $(1,0)$ realize it. At $D=1/2$ for the same two-dimensional identity $\dim P=2$, so feasibility fails. The floor would be forced above zero. For an example requiring a mixture, take the identity in dimension three with $D=3/2$. The residual deficit is $1/2$. The one-dimensional quotient has defect $\max(0,1-y)$. At price one both ranks tie, and one needs each for half the interval. Source and target labels $(1,1/2,0)$ realize $3/2$.

[The finite replay](extrema38.py) enumerates lines and subspaces over the binary field, checks the existence criterion, the quotient rank calculation, the price cutoff and the flag inclusion. These are tests of the linear algebra. No arbitrary flag is asserted to arise from an arithmetic lattice. Repeated lifts on compatible arithmetic data and the eleven simultaneous estimates still require a whole reconstruction.
