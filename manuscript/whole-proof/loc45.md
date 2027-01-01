# Exactly how many powers does the local factor supply?

**N2 · Review 45 · J20** · [Source of the question](nested28.md) · [Entrywise congruence](frob45.md) · [Executable tests](loc45.py)

Following a different caller of B44-063 gives an exact order formula for the **whole local polynomial**. It sharpens the pointwise input to one product estimate. This is a mathematical reconstruction outside Lean. It earns no historical match.

## Original hypotheses

Use the [local numeric conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L65-L69), $p\ge5$ prime, $f=n'\ge2$ even, at least two segments, the [uniformized DVR](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L9-L21) $O$ with $w^2=p$, and [an invertible Witt matrix](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L319-L323) $g$ of size $m+1$. Put $q=p^f$ and write $z_a$ for the first-row entries of $g^{-1}$ after reduction in $\mathbb F_q$. The [plane for rank one](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L354-L356) is the line of $z$. We first allow the distinguished line.

Use [the actual lift](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/LiftSubstStart.lean#L9-L34) at each start $s_j$. [The letter](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L224-L226) is a vector, so [the diagonal scaling](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/FrobeniusPaths/LiftSubstitutionCoeffDivisible.lean#L245-L246) gives
$$
 U_{ja}=B_{j0a}X_{j0}+w\sum_{b>0}B_{jba}X_{jb},
 \qquad B_j=\sigma^{s_j}(g^{-1})\text{ mapped into } O .
$$
Start variables are [distinct](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/TopOddNeEndAny.lean#L66-L70). For [positive gaps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/BinomialRatio/OtherStart.lean#L53-L67) put $e_j=p^{\mathrm{segG}_j}-1$, $E=\sum_j e_j$, $P_a=\prod_j U_{ja}^{e_j}$. Thus
$$
 F=U_{j_0,0}\prod_{a=1}^m(P_0-P_a)
$$
is precisely locExpr. Let $k=\#\{a>0:z_a\ne0\}$. Its coefficient order, the least valuation among its coefficients, is
$$
 \boxed{\nu_w(F)=
 \begin{cases}
 k & z_0\ne0,\\
 1+E(m-k)&z_0=0 .
 \end{cases}}
$$

## Why the answer depends only on the line

Reduction on the Witt ring through either $O/(w)$ or $O/(w^2)$ has kernel $pW$. Indeed $p=w^2$ and elements outside $pW$ are units. Both images are copies of $\mathbb F_q$. Thus the [residue alternative](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/Loc4DivOf.lean#L9-L21) remains valid for the same coordinate witness in $O/(w^2)$. This argument works inside the common field image. The larger quotient itself need not be a field. In particular [the cyclic telescoping identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/Loc4ResOfLine.lean#L80-L115) gives $\prod_j\overline{B}_{j0a}^{e_j}=1$ for $z_a\ne0$ by cancelling the nonzero product over the rotated starts. The identity for these coefficients even holds modulo $w^2$. The [polynomial reduction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/Loc4DivOf.lean#L23-L37) discards terms with one factor $w$ and cannot do so modulo $w^2$.

The reduced columns of each $B_j$ are independent since Frobenius is an automorphism of the residue field. If $z_a\ne0$ then $\nu_w(U_{ja})=0$. Otherwise its first coefficient is divisible by $w^2$ and at least one lower coefficient has order one. Thus $\nu_w(U_{ja})=1$. Coefficient orders add under multiplication by factoring out each minimal power and multiplying nonzero reductions in a polynomial domain.

Fix $a>0$.

* **One nonzero leading entry.** The two products have orders zero and $E>0$. Their difference has order zero.
* **Both zero.** Divide both products by $w^E$. In each block the two surviving lower linear forms are independent, since deleting the common zero coordinate preserves independence. Assign values one and zero to the two forms in every block. The reduced difference evaluates to one, so its original order is exactly $E$.
* **Both nonzero.** Both products reduce to $\prod_j X_{j0}^{e_j}$. For one fixed $j$, replace a single $X_{j0}$ in that monomial by $X_{jb}$, $b>0$. In $(P_0-P_a)/w$ the reduced coefficient is
$$
 e_j\left(
 \frac{\overline B_{jb0}}{\overline B_{j00}}-
 \frac{\overline B_{jba}}{\overline B_{j0a}}
 \right).
$$
Because $e_j\equiv-1\bmod p$ and the two columns are independent, some $b$ gives a nonzero coefficient. Hence the difference has order one.

Adding these orders and the prefactor proves the formula even for a nonprime field and arbitrary Witt lifts. Only the distinguished line has order zero.

## What survives the product and the normalization

For each line other than the distinguished one, [the power estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/NormalWeightCovectorZero.lean#L234-L239) may use $n\nu_w(F)$ in place of $n$. In [the cleaned product](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/RigFactorWeightedHomogeneousLetter.lean#L82-L123) the local power has exponent $X.c$ and all other lower bounds sum to $\mathrm{ordFam}$. Use the same factorization at lines 93–101 and the same estimates at lines 112–121. The pointwise lower bound becomes
$$
 \mathrm{ordFam}+X.c\,\nu_w(F).
$$
[Division by the common order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/StandardPolynomials/MultidegAdd.lean#L228-L236) leaves at least $X.c\,\nu_w(F)$. This last bound need not be exact, since the other factors may contribute more.

Every residue line is possible for the isolated matrix condition. Extend any nonzero row to a residue basis and lift it entrywise. Its determinant remains a unit. For $m\ge1$, counting projective lines with the first coordinate normalized to one, or normalizing the first nonzero trailing coordinate to one, gives

| Class | Lines | Order |
|---|---:|---:|
| $z_0\ne0$, $0\le k\le m$ | $\binom mk(q-1)^k$ | $k$ |
| $z_0=0$, $1\le k\le m$ | $\binom mk(q-1)^{k-1}$ | $1+E(m-k)$ |

Exactly $m(q-1)+(q-1)^{m-1}$ lines have order one. For example $(1,1,0,\ldots,0)$ shows the original local minimum is sharp. An improvement uniform over all other planes cannot come solely from this factor. Actual global frequencies or correlated savings from the remaining factors require a further argument.

The finite test enumerates 408,339 normalized row labels over four choices of $(q,m)$ and tests 66 integer inverse frames at $p=5$, $f=4$, $m=2$, starts zero and two. For each frame it expands both differences exactly, then multiplies their leading forms with the prefactor for both starts. The resulting 132 orders are zero, one, two or 49. These polynomial samples lie over the prime subfield. They test the local hypotheses alone.
