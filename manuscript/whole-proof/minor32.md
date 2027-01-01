# J20 · Exact divisibility for the whole family of local minors

[The minor](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132-L155) has **zero** named project-theorem suppliers on the projected graph. Its 70 direct imported theorem references include the quotient argument. At [its use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L157-L220) in the coefficient calculation we can say exactly when one power of the uniformizer is sharp. We can also determine the elementary divisors of the list as a whole. These are deductions on the local hypotheses. The rest of [the route to J20](j20-review.md) remains required.

## First work over the original commutative ring

Write $q=p^e$ and reduce modulo $p=w^2$. For columns 0 and $c$, the two rows in the determinant become
$$
 u' N,\qquad (u_b^q)_b N
$$
on those columns, since entrywise $M^q=N$ after reduction and $q$th powers distribute over sums in characteristic $p$. The order of the two columns only affects the sign. Thus **for fixed input vectors**, divisibility by $p$ for every allowed matrix and every column is equivalent to
$$
 u'_i u_j^q = u'_j u_i^q \pmod p\quad\text{for all }i,j.
$$
Sufficiency follows by expanding the two-column minors. For necessity put distinct standard vectors $i,j$ in columns 0 and 1 of a permutation matrix, using it for both matrices. In dimension one the condition is empty. This argument does not divide by any entry. For $e>0$ the stated off-axis divisibilities simplify the condition to $p\mid u'_i u_0^q$ for each $i>0$. Modulo $w$ the original divisibilities already annihilate the minors. In particular the release obtains that weaker conclusion without any invertibility requirement.

## Specialize to the actual coefficient calculation

Use [the DVR and its uniformizer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L9-L21), [invertibility and coefficient test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L323-L352), [the numerical conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L65-L65), [letters](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L224-L226) and [weights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/FrobeniusPaths/LiftSubstitutionCoeffDivisible.lean#L245-L246). Fix one segment and one odd position. Its [distance](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjSeg.lean#L293-L314) $d$ is positive. The start is even and [the second label](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/BinomialRatio/FinalTheorems.lean#L10-L11) is odd, so the two variable lists $X,Y$ are distinct. Now $q=p^d$, $p\ge5$. Write $\pi=w$, $v(\pi)=1$, so $v(p)=2$. The two matrices in [the substitution](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L163-L199) are invertible over the DVR since they are images of an invertible matrix under ring maps. Write
$$
 L_j=a_j X_0+\pi V_j,\qquad R_j=b_j Y_0+\pi W_j .
$$
Here $a_j,b_j$ are row-zero entries, $V_j,W_j$ are the remaining column forms and $b_j\equiv a_j^q\bmod\pi^2$. All column entries obey the same Frobenius congruence. For $1\le j\le m$ the substituted [polynomials](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/RestRawTail1Of.lean#L17-L20) are
$$
 P_j=R_j L_0^q-R_0 L_j^q .
$$
Use their coefficient vectors as columns. The content order is the minimum valuation of coefficients. Column zero of this family would be identically zero and is excluded as in [the selected use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/NormalWeightCovectorZero.lean#L144-L153).

**Result.** With a bar denoting reduction, set $s=\#\{j>0:\bar a_j\ne0\}$.

| Condition | Individual content orders | Smith exponents of the coefficient columns |
|---|---|---|
| $\bar a_0\ne0$ | All 1 | $m$ copies of 1 |
| $\bar a_0=0$ | 1 on the $s$ unit entries and $q+1$ on the others | One 1, then $s-1$ copies of $2d+2$, then $m-s$ copies of $q+1$ |

The second case forces $s\ge1$. If $m=0$ there are no selected minors. Thus for every admissible matrix with $m\ge1$ some selected minor has order exactly one. A larger common order cannot be supplied by this family alone. For a product with multiplicities, individual orders add because after dividing each factor by its content the reductions have nonzero product in a polynomial ring over a field. A change of basis on the list need not preserve the particular product used downstream.

## Proof of the two rows

Modulo $\pi$ the leading form of $P_j/\pi$ is
$$
 X_0^q(\bar a_0^q\bar W_j-\bar a_j^q\bar W_0).
$$
The pure term cancels modulo $\pi^2$ by Frobenius, and mixed terms of the powers also vanish modulo $\pi^2$. For a unit $a_0$, subtracting the appropriate multiple of column zero from every other column of the second matrix clears their first coordinates. Their tails stay independent. This proves the first row.

Suppose instead $a_0$ is a nonunit. Write $L_0=\pi A$, $R_0=\pi B$. Both $\bar A$ and $\bar B$ are nonzero since column zero is primitive. With a unit $a_j$ the first displayed leading form is nonzero. For a nonunit $a_j$ write $L_j=\pi A_j$, $R_j=\pi B_j$. The reduction of $P_j/\pi^{q+1}$ is
$$
 \bar B_j\bar A^q-\bar B\bar A_j^q.
$$
The $Y$-forms $\bar B$ and the $\bar B_j$ here are independent even after dropping $Y_0$, by independence of these columns with zero first coordinate. Projection modulo the line of $\bar B$ proves independence of these polynomials.

Choose one unit column $r>0$. Keep $P_r$ and for each other unit column replace $P_j$ by $P_j-(a_j/a_r)^qP_r$. This is an invertible integral change. In $R_j-(a_j/a_r)^q R_r$ the first coefficient vanishes modulo $\pi^2$ and the other coefficients are multiples of $\pi$. Its contribution after multiplication by $L_0^q$ has order at least $q+1>2d+2$. In $L_j^q-(a_j/a_r)^q L_r^q$ the pure term vanishes exactly. For $1\le t\le q$ the valuation of $\binom qt\pi^t$ is $2(d-v_p(t))+t$, since $\binom{q-1}{t-1}$ is a unit by the geometric expansion of $(1+z)^{q-1}$ modulo $p$. The unique minimum is at $t=1$ since $t-1>2v_p(t)$ for $t>1$ and $p\ge5$.

After multiplying by $-R_0$ and dividing by $\pi^{2d+2}$, the new leading terms are
$$
 -\bar B X_0^{q-1}\bar a_j^{q-1}
  (\bar V_j-(\bar a_j/\bar a_r)\bar V_r).
$$
The displayed tail differences are independent by column elimination on the first matrix. They contain no $X_0$, so their terms are independent also of the leading term $-\bar a_r^q\bar B X_0^q$ from $P_r/\pi$. The nonunit terms already separated on projection modulo $\bar B$. All divided columns therefore have independent reductions. A maximal minor is a unit and the divided columns extend to a basis over the DVR, proving the asserted elementary divisors. The argument needs both the first nonconstant binomial term and the exact cancellation of the pure term. Knowing just the individual valuations misses the middle exponents.

### Linear combinations and polynomial multipliers

At this one position, the divided leading forms are even algebraically independent. For a unit pivot they are independent linear coordinates in the $Y$-variables up to factors in the field of rational functions in $X$. Otherwise work first with the $s$ unit-column generators in the changed basis. Up to nonzero constants their leading forms are $\bar B X_0^q$ and $\bar B X_0^{q-1}Z_j$, where the $Z_j$ are independent linear coordinates in the $X$-tails. Setting $X_0=1$ already gives algebraically independent forms, since $\bar B$ and the $\bar B Z_j$ recover all those coordinates by division. Over the field generated by $X$ and $\bar B$, the other forms are independent affine coordinates in the independent $\bar B_j$.

Consequently for a polynomial with **scalar** DVR coefficients in the changed generators, its content order is the minimum of coefficient order plus the sum of the displayed Smith exponents with monomial multiplicities. Divide by the predicted power and reduce. Independence prevents cancellation. For an original linear combination $\sum c_jP_j$ in the nonunit pivot case, use $c_r+\sum_{j\ne r,\ a_j\text{ unit}}c_j(a_j/a_r)^q$ as the coefficient at $r$ and retain the other coefficients. If a bound must work for every $g$ with coefficients fixed in the original coordinates, identity gives equality in the lower bound with weight one on every variable.

**Failure across positions.** On a segment with two odd positions and $m=2$, take the inverse matrix with columns $(0,1,0),(1,0,0),(1,0,1)$, the same at both positions. In each list use $P_1$ and $P_2-P_1$. The two divided leading forms there are $-Y_1X_0^q$ and $-Y_1 X_0^{q-1}X_2$, with the position-specific $Y$ and shared $X$. Swapping which position supplies the difference leaves the product of leading forms unchanged. The difference of the two products of divided polynomials has positive order. This defeats any automatic rule of independence across positions. The matrix has determinant $-1$ and entries fixed by the two coefficient maps. The example needs a segment admitting both positions.

## Historical checks

**Constituent.** Jit Wu Yap, [arXiv 2312.05094v2](https://arxiv.org/abs/2312.05094v2), identifies coincidence of residue classes using [the normalized two-column determinant](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/151200/source0.tex#L275-L281). In [the reduction moving infinity](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/151200/source0.tex#L380-L389) he uses good reduction of $x\mapsto1/(x-M)$ to preserve relative integrality. The map is represented by an integral matrix of determinant $-1$ with integral inverse at finite places. It preserves the maximum norm and the absolute determinant. This is an actual application of the same residue test, with a unit normalization available. It supplies neither the Frobenius substitution nor the weighted coefficient calculation. Divisibility without primitive representatives need not imply coincident projective reductions, as $(\pi,0)$ and $(0,1)$ show.

**Excluded.** Asgarli, Csajbók and Yip, [arXiv 2608.17785v1](https://arxiv.org/abs/2608.17785v1), [identify a coefficient with a Moore determinant](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207933/source0.tex#L1165-L1183) and [use a nonzero value](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/207933/source0.tex#L1185-L1197) to force linear independence. Their permanent-to-determinant step uses characteristic two. More fundamentally, a Moore matrix stacks successive powers of one list. Here two weighted columns collapse to one residual direction. Even two elements $1,\alpha$ over an extension with $\alpha^q\ne\alpha$ give a nonzero Moore determinant. We retain the failed analogy without credit.

See the [tests](minor32.py) and [source register](applications32-uses.csv). No improvement of the global multiplicity estimate or whole use of J20 follows from this local result.
