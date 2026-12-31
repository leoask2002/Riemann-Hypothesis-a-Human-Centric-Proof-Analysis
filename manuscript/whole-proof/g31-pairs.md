# Smith orders for the full product of two positions

The [single-position calculation](g31-smith.md) determines the coefficients of the individual keys. For two different positions sharing the same start, the exact order of one cancelling difference is insufficient to read off the Smith form. One can also subtract a diagonal product by an **integral** column operation. This changes the answer already at $p=7$.

## Scope and formula

Use the local setup of [the two-position calculation](g31-smith.md#two-positions-on-the-same-segment), allowing any invertible frame. Use distinct odd positions on one segment, with $d_i<d_j$, the same frame, common $X,M$, and distinct letters $Y_i,Y_j$. The [segment positions are distinct](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/ColXSeg.lean#L128-L146). The map has **all** $m^2$ columns $W_{ic}W_{jb}$ for $c,b>0$, with one row per coefficient. We only claim this result for the full local product map.

If the top left entry of $M$ is a unit, every order is two by independence in the disjoint $Y$ variables over the field of rational functions in $X$. Otherwise set

$$
 l_a=2d_a+2,\qquad r=2d_i+1,\qquad e_a=q_a-2d_a-1,\qquad e=e_i.
$$

Write $t$ for the number of unit entries in the top row, common to both positions. The normalized $H_a,C_{ac},D_{ab}$ all have order zero. Their original column weights are one for the pivot, $l_a$ for the $t-1$ nonpivot unit indices and $q_a+1$ for the $m-t$ nonunit indices other than zero. Start with all pairwise sums of the two lists. Make exactly these adjustments, then sort.

| Slots | Count | Original order | Increase |
|---|---:|---:|---:|
| $H_i C_{jc}$ | $t-1$ | $1+l_j$ | $\min(e,2r)$ |
| $C_{ic}C_{jb}$ for one orientation $c<b$ | $\binom{t-1}{2}$ | $l_i+l_j$ | $\min(e,r)$ |

For $p=7,(d_i,d_j)=(1,3),m=t=2$ the unadjusted list is $2,5,9,12$. The single difference gains three. The full list is $2,5,12,13$ because the column of order nine can gain four.

## Proof

Use the Gauss valuation as before. For residue calculations one may divide all normalized columns by the common valuation-zero element $H_i H_j$ in the fraction field. Linear independence over the residue field inside that rational function field suffices for independence of the reduced coefficient vectors. For a unit index $c\ne h$ put

$$
 Z_c=\frac{U_c/a_c-F}{wF},\qquad
 z_{ac}=\frac{(1+wZ_c)^{q_a}-1}{q_a w},\qquad
 R_{ac}=C_{ac}/H_a .
$$

The $\bar Z_c$ are algebraically independent, being independent lower linear forms divided by $X_0$. The exact subtraction formula in the preceding note gives

$$
 R_{ac}=z_{ac}+w^{e_a}E_{ac},\qquad
 \bar E_{ac}=-\left(\frac{\overline{U_0/w}}{\bar F}\right)^{q_a}
  \frac{\bar D'_{ac}}{\bar P_{a0}},\qquad
 D'_{ac}=\frac{V_{ac}/a_c^{q_a}-V_{ah}/a_h^{q_a}}{w}.
$$

Here $P_{a0}$ is the lower linear part of column zero at position $a$. The top terms vanish in the reductions of $D'_{ac}$ and $V_{a0}/w$ by the congruence modulo $w^2$. These linear forms, together with the reductions of $V_{ab}/w$ for nonunit $b>0$, are independent in the lower $Y_a$ coordinates. Indeed one obtains them by rescaling and eliminating the top row of the invertible residue matrix using column $h$. This gives independent coordinates for distinguishing the errors.

Let $Q=q_j/q_i$, $z=z_{ic}$ and write

$$
 z_{jc}=z+\beta z^2+\gamma z^3+\cdots,\qquad
 \beta=\frac{Q-1}{2}q_iw,\qquad
 \gamma=\frac{(Q-1)(Q-2)}{6}(q_iw)^2.
$$

This finite expansion follows by raising $1+q_iwz$ to $Q$. For $4\le k\le Q$ the coefficient of $z^k$ has order $(k-1)r-2v_p(k)>2r$. Also $v(\beta)=r$ and $\gamma-\beta^2=-(Q^2-1)(q_iw)^2/12$ has order $2r$, since $p\ge5$.

**First replacement.** In normalized units replace $H_i C_{jc}$ by

$$
 H_i C_{jc}-C_{ic}H_j-\beta C_{ic}C_{jc}.
$$

For the original columns the middle subtraction needs a factor $w^{l_j-l_i}$. The last needs $\beta/w^{l_i-1}$, a unit. Thus this change of basis is integral and invertible. After division by $H_iH_j$ the pure terms begin with $(\gamma-\beta^2)z^3$. The earliest error is $-w^e E_{ic}$. In the actual range $e\ne2r$, since equality would require $p^{d_i}=6d_i+3$. At $d_i=1$ this would require the prime 9, and for $d_i\ge2$ even $5^{d_i}>6d_i+3$. The exact gain is therefore $\min(e,2r)$. The new leading term is a nonzero scalar times $\bar Z_c^3$ or the indicated error coordinate.

**Second replacement.** For $c<b$ replace $C_{ic}C_{jb}$ by its difference from $C_{ib}C_{jc}$. The two original orders are equal. In the same units the first pure difference is $\beta(z_{ic}z_{ib}^2-z_{ib}z_{ic}^2)$. The first error difference after division by $w^e$ reduces to $\bar E_{ic}\bar Z_b-\bar E_{ib}\bar Z_c$. Parity excludes $e=r$. The gain is $\min(e,r)$. Both sets of subtractions use only retained columns.

**Independence.** After removing these orders, retained unit-index products give $1,\bar Z_c,\bar Z_c\bar Z_b$ with unordered pairs including the diagonal. Pure corrections give distinct cubes or differences on disjoint pairs of cubic monomials. Error corrections are independent over the residue field by comparing coefficients of each independent $\bar D'_{ic}$, then the constant and linear terms in the $\bar Z_b$. The common nonzero rational factor in the errors cancels in that comparison. The remaining products introduce the nonunit indices. Each normalized $D_{ab}/H_a$ introduces a fresh coordinate from $V_{ab}/w$ with a nonzero coefficient depending only on $X$ and $\bar P_{a0}$. Compare first products with two fresh coordinates and then those with one. Their respective coefficients are nonzero scalars in the fraction field or a common nonzero factor times the independent list $1,\bar Z_c$. This proves independence of the entire normalized list. It gives a unit maximal minor, completing the Smith calculation.

## Checks and limit

[Direct sparse expansion](g31-pairs.py) constructs the products before elimination and tests twelve frame and distance choices, including both correction types and nonunit columns. Four cases use the permitted odd distances 1 and 3. The other eight include even distances as algebraic tests only. These are algebraic examples with $M=B$ and do not constitute complete instances of the surrounding RH inputs. The [digit restriction at the consumer](g31-smith.md#where-the-calculation-stops) matters. Transferring the list requires checking which combinations of columns are available and how the local maps enter the same global lattice. The order of the global period does not follow from this result.

### Realizing the odd examples locally

The four odd-distance cases admit the following realization of the hypotheses of [kW_ord](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L157-L161). Set the [cycle length](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L14-L32) to 10 with $TT=\{0,1,3,6\}$. The segment from 0 to 6 has [distances](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjSeg.lean#L300-L315) 1 and 3. The other data in Loc are unrestricted at this lemma. Take the Witt ring of $\mathbf F_{p^{10}}$ and adjoin $w$ with $w^2=p$. The starting ring is a complete DVR with uniformizer $p$. The quadratic is Eisenstein. More explicitly every nonzero $a+bw$ has order $\min(2v_p(a),1+2v_p(b))$ because after extracting that power of $w$ the constant coefficient is a unit. Completeness follows from the finite free basis and $w^2=p$. This gives the required DVR and structure map.

The sparse integer matrix in [the test](g31-pairs.py) has determinant $-1$. Take $g$ to be its inverse over the [Witt ring](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L309-L323). All [the maps used on its entries](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/FrobeniusPaths/LiftSubstitutionCoeffDivisible.lean#L91) preserve integer constants. Hence $M=B$ at both positions and the valuation computed in the smaller coefficient ring agrees with that in the required DVR. This realizes the local hypotheses only. The test does not construct the later admissible digit family.
