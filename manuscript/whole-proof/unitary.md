# R04 · A finite span argument on the actual coefficient algebra

[The source](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/CenterLocalUnitaryGroupFinitePlaceScalar.lean#L37-L105) recovers commutation with each skew matrix from one Cayley transform. [The shift and centralizer argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/CenterLocalUnitaryGroupFinitePlaceScalar.lean#L108-L172) leads to the [local scalar conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/CenterLocalUnitaryGroupFinitePlaceScalar.lean#L198-L224). See also [the earlier comparison](residual.md).

## Earlier use and the precise overlap

Jireh Loreaux, [mathlib PR 30308](https://github.com/leanprover-community/mathlib4/pull/30308), version of 10 October 2025. In a unital complex C*-algebra the [self-adjoint contraction lemma](https://github.com/leanprover-community/mathlib4/blob/81a5aaaa78feb2bebe504ec4ba2fa42064f2484f/Mathlib/Analysis/CStarAlgebra/Unitary/Span.lean#L28-L48) makes $a+i\sqrt{1-a^2}$ unitary. The [normalized decomposition](https://github.com/leanprover-community/mathlib4/blob/81a5aaaa78feb2bebe504ec4ba2fa42064f2484f/Mathlib/Analysis/CStarAlgebra/Unitary/Span.lean#L65-L76) applies it to the real and imaginary parts of the same normalized element, takes half sums with their adjoints and recovers the element. [The four-term theorem](https://github.com/leanprover-community/mathlib4/blob/81a5aaaa78feb2bebe504ec4ba2fa42064f2484f/Mathlib/Analysis/CStarAlgebra/Unitary/Span.lean#L80-L97) supplies [the unitary span theorem](https://github.com/leanprover-community/mathlib4/blob/81a5aaaa78feb2bebe504ec4ba2fa42064f2484f/Mathlib/Analysis/CStarAlgebra/Unitary/Span.lean#L102-L106).

For complex matrices with coefficient conjugation, $J=I$ and $\delta=i$, the two skew pieces below are precisely $2i\,\mathrm{Im}(X)$ and $2i\,\mathrm{Re}(X)$. The real and imaginary parts here are the operator parts $(X+X^*)/2$ and $(X-X^*)/(2i)$. Lines 95–105 of the target apply the split to $JX$ and multiply by $J^{-1}$. **C at this scope only.** Splitting and recovering arbitrary elements through adjoint pieces is applied in the earlier span proof. The functional calculus, order and norm estimates need hypotheses absent from R04. That proof does not apply a Cayley shift to a unitary centralizer. If the comparison requires the Cayley step, omit this placement.

## Deduction in this review

Under the hypotheses of `scalar_of_comm_UJ`, every $N$ by $N$ matrix, $N\ge1$, is an $A$-linear combination of at most $2N-1$ unitary matrices for $J$. This bound concerns the number of summands for each matrix. It makes no assertion that one common list spans the whole algebra.

Let $A$ be a commutative finite-dimensional algebra over a characteristic-zero field $K$. Let $\sigma$ be a ring involution, $J$ an invertible Hermitian matrix and $\delta$ an invertible scalar with $\sigma(\delta)=-\delta$. The adjoint $X^\dagger=J^{-1}\sigma(X)^tJ$ is an anti-involution. Put
$$
B_1=X-X^\dagger,\quad B_2=\delta(X+X^\dagger),\quad X=(B_1+\delta^{-1}B_2)/2.
$$
Both $B_i$ are skew. Choose a positive integer $s$ outside both finite spectra on the underlying finite-dimensional $K$-space $A^N$. An $A$-linear bijection has $A$-linear inverse, so both $sI-B_i$ are units. The integer $s$ is fixed by $\sigma$ even when the involution is not $K$-linear.

For either $B$, write $C=(sI+B)(sI-B)^{-1}$. Taking adjoints exchanges the factors $sI\pm B$ and proves $C^\dagger=C^{-1}$. Then
$$
D=I+C=2s(sI-B)^{-1},\qquad B=sI-2sD^{-1}.
$$
Over **$A$**, write the characteristic polynomial of $D$ as $d_0+tq(t)$. Since $d_0=(-1)^N\det D$ is a unit, Cayley–Hamilton gives $D^{-1}=-d_0^{-1}q(I+C)$. Thus $B$ lies in the span of $I,C,\ldots,C^{N-1}$. The two lists share $I$. Every power is unitary. No reducedness is required. A matrix commuting with all unitaries consequently commutes with every matrix unit. The diagonal units force diagonality and the other units force equal diagonal entries. At size zero the unique matrix is already scalar.

## Where this argument can fail

* With $J=\mathrm{diag}(1,2)$ and $X=E_{12}$ the ordinary difference $B=X-X^t$ gives $B^tJ+JB$ with off-diagonal entries $-1$. The adjoint must use $J$.
* Keep characteristic zero, $\delta=i$ and coefficient conjugation, but take $A=\mathbb C[t,t^{-1}]$ over $\mathbb R$ and $J=\mathrm{diag}(1,t)$. Both $J$ and $\delta$ are still units. At every positive real $t$ the first column of a unitary obeys $|a(t)|^2+t|c(t)|^2=1$. For nonzero Laurent polynomial $c$, boundedness at zero forces its lowest exponent to be at least zero, and boundedness at infinity forces its highest exponent to be at most $-1$. Hence $c=0$. Orthogonality then forces the other off-diagonal entry to vanish. Even $E_{11}$ centralizes every unitary. This shows that abandoning finite dimensionality without replacement can destroy the conclusion.
* In characteristic two take $A=K=\mathbb F_2$, $J=I_2$, $\delta=1$ and the identity involution. The only unitaries are identity and swap. The swap belongs to the centralizer and is nonscalar.

The [exact examples](secondary-tests.py) check signs, reconstruction and two finite controls. The general proof above is a mathematical deduction checked by a second model reading. No historical credit is assigned to it.
