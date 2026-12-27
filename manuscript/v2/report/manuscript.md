# The historical design of a proposed proof of the Riemann hypothesis

## Abstract

We identify earlier mathematical precedents for every one of 58 operations selected from a route through the 20 November 2026 Lean release. Each operation has two dated applications under a comparison rule that permits indirect uses. We connect each to the source declaration that supplies an input and the declaration that uses it. The distinction between resemblance and proof matters most when several estimates must concern one object. We show how the same fixed character can survive changes of field, why reflection changes the character, and where a local divisibility estimate must be compared with a global height. The resulting historical account covers the selected design end to end. Its independent mathematical reconstruction remains conditional on an explicit bound for a weighted prime-power sum.

## 1 · The object that stays fixed

Begin with a primitive Dirichlet character ψ. Imagine a zero to the right of the critical line. The task is to turn that zero into a contradiction for a single real-valued function. The construction changes the ambient field, level and geometric space. If it also changed the function under test, a bound assembled at many points might have no bearing on the zero we started with.

Take the primitive representatives of the powers of ψ, once each. The principal member gets weight 1. Every other member gets weight 1/(3o+1), where o is the order of ψ. Use the centered sum defined in the [analytic deduction, §1](../notes/analytic-reconstruction.md). The exact identification with the arithmetic expression is the point of [LevelFamily, lines 22–46](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelFamily.lean#L22-L46). In this family, a shared zero contributes positive multiplicities times one common complex factor to the Mellin residue. The terms cannot cancel. For a real pole in the strip, the residue is positive.

A bound on a single point of an interval will not do. In the simplified comparison, if every late interval contains some point with value at least $c x^\gamma$ and a chosen interval has an upper bound $C x^\theta$ everywhere, the inequalities conflict as soon as $x>(C/c)^{1/(\gamma-\theta)}$, provided $C,c>0$ and $\gamma>\theta$. A large negative excursion causes no such conflict. The actual argument must also handle real poles and a supremum of pole abscissae that need not be attained. Sections 2–5 of the analytic deduction give the Mellin calculation, the real-pole correction, the sign-change argument and a second route via a differentiated moment. The historical input is [Kaczorowski and Pintz (1986), Theorem 1 and Corollary 1](https://doi.org/10.1007/BF01949062). The comparison with an absolute-value oscillation result is retained in [the v1 worked evidence](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/manuscript/v1/anc/worked-evidence.csv).

## 2 · Where methods meet

The arithmetic side asks how much a locally invisible global cohomology class can cost. In the trace comparison, distinct admitted characteristic-zero systems give differences from a prescribed trace. Nonzero integer norms convert local valuations into a common global budget. One still needs enough valuation at the very element where the inequality is asked. Existence of witnesses at many other elements does not establish this. [Galois argument and trace product](../notes/flexible-arithmetic.md) · [The integer and its price](../notes/trace-integer-volume.md)

The geometric side asks how much divisibility is gained by a sequence of differentiated theta lifts. A local gain matters only after choosing integral lattices and charging the global height with its correct sign. For a full-row-rank integer matrix A the integral kernel has covolume equal to the square root of the Gram determinant divided by the gcd of the maximal minors. Multiplying one row by $5^h$ increases each of those two quantities by the same factor. The kernel has not changed. Leaving out the denominator would create apparent growth out of a choice of coordinates. [Worked determinant and slope comparisons](../notes/flexible-geometry.md) · [Zhang and Cheng, Theorems 2.4, 2.6 and 2.7](https://arxiv.org/pdf/1707.05941#page=3)

The two sides must meet. At a given x the arithmetic estimates must apply to the field used to construct the geometric object. The field may change at the next x. The observable does not. The relevant order of choices appears in [WinPairs, lines 4–34](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L4-L34) and [the arithmetic-to-analytic step, lines 14–28](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L14-L28). A single host for the entire interval is one sufficient construction. Requiring it of every reconstruction would strengthen the claim unnecessarily.

## 3 · An unexpected connection to decoding

The decoding problem considered by Guruswami, Sahai and Sudan asks which integers could have produced partially corrupted residues. Their auxiliary polynomial is forced to vanish when its guaranteed divisibility exceeds its size. The arithmetic use of the same inequality can run in the other direction. If the integer is known to be nonzero, its size limits how much divisibility it can carry. [Theorem 3, §3.2 and Figure 1](https://people.csail.mit.edu/madhu/papers/2000/gss-conf.pdf#page=5)

Here is our finite illustration. Let $Q(X)=(X-2)^2(X+3)=X^3-X^2-8X+12$. On $|x|\le4$ the triangle inequality gives $|Q(x)|\le124$. Use residues 2, 4, 2 and 10 at primes 5, 7, 11 and 13. Give the 11-condition order two. The factor $X+3$ accounts for the matches at 7 and 13. At 5 the two roots are congruent. Independent prime powers multiply.

| Candidate | Product at order one | Weighted product | Conclusion at bound 124 |
|---|---:|---:|---|
| −3 | 455 | 455 | Both force zero |
| 2 | 55 | 605 | The stronger test forces zero |
| 4 | 7 | 7 | Neither settles it. The value is 28 |

In coordinates centered at 2, the constant term must be divisible by 121 and the linear term by 11. Relative to order one, the lattice index grows by $11^2$ while the guaranteed divisibility at a matching message grows by 11. The complete index is $5\cdot7\cdot11^3\cdot13=605605$. Translation is integral unitriangular, and the different prime conditions combine by the Chinese remainder theorem. The [exhaustive calculation](../checks/flexible-check.py) finds only Q and −Q among nonzero admissible degree-at-most-three polynomials of weighted coefficient sum at most 124. This example makes a quantitative trade-off visible. It supplies no estimate for a changing theta chain.

## 4 · What the numbers establish

In the [side-by-side matrix](matrix.md), the same 58 IDs refer to the same formal input and consumer in all three registers. The first manuscript recorded 48 whole-operation matches with at least one application. The live idea inventory classifies 49 as comparable and nine as component matches. The expanded investigation reports two dated direct or indirect applications per method. The two source lists share both literal URLs on 33 methods, one on 13, and neither on 12. Both the evidence and the rule changed. This is a descriptive case study of a selected route, with no sampling claim about all declarations or all proofs.

The separate [255-entry catalogue](../ideas/README.md) includes ways of discovering, reading and displaying the argument. Its 510 slots contain 365 distinct URL strings. It has 194 comparable-use judgments and 61 component judgments. The ledger preserves direct attribution and related mentions where recorded. Similarity by itself cannot establish what an author knew.

## 5 · Conclusion

We can reconstruct the design of the selected route in the language of earlier mathematics and name a precedent for every catalogued method. This makes a precise mathematical question visible. Do the earlier tools, with explicit new deductions, control the same weighted sum on the whole required interval? The [residual register](residuals.md) names the missing estimates. The [endpoint argument](../notes/endpoint-appendix.md) shows what would follow from them. A historical comparison is counted here even when the transfer still fails.
