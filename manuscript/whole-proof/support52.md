# When can one frame improve several minors?

**G31 and J20.** Consider a single local frame in [the simultaneous order test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L222-L226). A frame that improves one of its minor estimates may rule out an improvement of another. The following count also imposes contraction precision at several positions of that same frame. It is a deduction in this audit. There is no historical credit for it.

## The exact local count

Use the [matrix, shifts and coefficient valuation of Review 51](witt51.md). Write $Q=p^f$ for the residue field size and $N=m+1$, $m>0$. Sample the inverse frame $H$ uniformly in $\mathrm{GL}_N(W_n(\mathbf F_Q))$. Inversion preserves the uniform law. Interpret orders on a full Witt lift of the frame. A high-order polynomial can be zero in a truncated ring. The conditions below are independent of the higher digits of the lift once $n$ is large enough.

Choose finitely many positive distances $d_i$ with positive integer thresholds $b_i$ and require $\alpha(d_i)\ge b_i$ at all of them. Use at least one test. Here $\alpha$ measures the coefficient order of the normalized contraction error. Separately, for $c$ in a prescribed subset $C$ of $\{1,\ldots,m\}$ require the order of $W_c$ to be $p^d+1$ at one or more positive distances where that minor is used. The zero minor at $c=0$ is excluded. The same first row serves all positions. Define
$$
L=\max_i\lceil b_i/2\rceil,\quad
R=\max_i\lceil(b_i+1)/2\rceil,\quad
T=\max(0,\max_i\lceil(b_i-2d_i-1)/2\rceil).
$$
Take $n\ge\max(1,L,R,T)$. Let $r=N$ for empty $C$, and $r=m-|C|$ otherwise. If any $b_i>p^{d_i}-1$ the fraction is zero. In all other cases it is
$$
\frac{Q^{-(L-1)-m(R-1)}}{Q^N-1}
\left[
 r(Q-1)Q^{-mT}
 +{\bf 1}_{\{\forall i,\ b_i\le 2d_i\}}
 (Q^r-1-r(Q-1))\right].
$$

**Proof.** The [individual order calculation](g31.md) uses the two distinguished entries of the first row. The exceptional order holds precisely when entries 0 and $c$ both vanish after reduction. Frobenius preserves each zero and each nonzero entry. Thus $r$ coordinates remain available for the support. Every nonzero initial row has the same number of completions, by the transitive action of the general linear group or by extending an independent list one row at a time. There are $Q^N-1$ possibilities in the denominator. Exactly $r(Q-1)$ allowed rows have one unit, and $Q^r-1-r(Q-1)$ have more.

Fix such a row and a unit pivot. Its higher digits can be specified by the pivot and the $m$ ratios to it. The contraction formula requires $L-1$ fixed higher digits of the pivot and $R-1$ for each ratio. This gives the common prefactor. If the row has at least two units, the only additional cap is $2d_i$ at each position. If the row has one unit at column $j$, the complementary $m$ by $m$ submatrix must be invertible after reduction. Expansion of the determinant along the first row proves this condition is sufficient. The $m$ entries below the pivot are completely free, including their residue digits. All must vanish modulo $p^T$. Their cost is $Q^{-mT}$. This exponent includes the residue digit because we average over all residual frames. [With the reduction fixed](witt51.md), that digit is already determined. The disjoint coordinates justify multiplication of these factors. The two support cases are disjoint and exhaustive.

**A test that fails under independent sampling.** Take $p=5$, $f=4$, $m=4$, $n=3$, $d=1$ and $b=4$. For $C=\{1,2,3\}$ only column 4 remains. The fraction is $(Q-1)Q^{-13}/(Q^5-1)$, which is positive. A permutation swapping 0 and 4 realizes the local conditions. The individual condition for column 4 also has positive probability. Requiring all four together is impossible, because it would force a zero first row. This example meets the prime, parity and dimension restrictions with $N_1=1$ in [the first numerical clauses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean#L65-L71). It makes no assertion about the other size parameters or their realization by a family.

For a product, the coefficient orders add because the residue polynomial ring is a domain. Thus all the high orders in a specified set can be obtained together exactly when the count above is positive. The count concerns one frame. The identity frame still attains the ordinary order for every minor. A sum of key products can cancel, and existence at a frame cannot replace a bound at every frame. The construction must also pay the [signed costs on the same actual chain](g31.md).

## Earlier argument and tests

The [finite field basis count](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/LinearAlgebra/Matrix/GeneralLinearGroup/Card.lean#L39-L58) is applied to [count invertible matrices](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/LinearAlgebra/Matrix/GeneralLinearGroup/Card.lean#L72-L93). After transposition it supplies the equal-completion step of this count. The [failed comparison](boundary52-uses.csv) preserves that limited use. It gives no historical example of the joint lift in G31.

[The enumeration](support52.py) checks 8,316 support and digit counts, every one of the $5^9$ three-by-three residue matrices at 5, and 132,806 admissible first rows modulo 25 or 49. [A separate expansion](expand52.py) tests coefficients directly for 300,000 two-by-two frames modulo 25 and 48,000 three-by-three completions with prescribed first row shape at 5. Of the latter, 1,920 achieve precision four, giving $1/25$ after the other row choices. These small prime-field tests exercise the local algebra. The original column system imposes additional conditions, including even residue degree. No full Lean build is claimed.
