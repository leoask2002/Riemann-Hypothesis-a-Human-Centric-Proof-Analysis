# Frobenius and coefficient change in Review 49

The [source ledger](frob49-uses.csv) adds ten comparable local applications, seven constituents and two withheld comparisons. It gives exact source and consumer spans for each comparison. Dates identify a pinned Mathlib snapshot or the recorded retrieval of a versioned manuscript. Names follow file headers or article metadata. Earlier priority and independent derivation remain unverified.

| Candidate | Review 48 whole | Added whole | What survives |
|---|---:|---:|---|
| F05 | 0 | 2 | Prime transfer by transitivity, two clients of one proof |
| F06 | 0 | 2 | Inert quadratic base change |
| F07 | 1 | 1 | Read a unit exponent from the power action |
| F08 | 0 | 0 | Exclusion and evaluation found separately |
| F15 | 0 | 2 | Good-prime determinant values |
| F16 | 0 | 0 | No reciprocal trace transported through the coefficient isomorphism |
| F17 | 2 | 1 | Pointwise cancellation, same header author |
| F18 | 0 | 1 | Exact-order injection in cyclic coordinates |
| F19 | 0 | 1 | Coprime-power lifting in the same application |

On these nine candidates, first gaps go from seven to two and second gaps from eight to four. Withhold the two cyclic-coordinate matches and the counts become four and four. Withhold the quadratic specializations as well and they become five and five. These are overlapping local readings. There is no new whole precedent for the combined argument.

## One place and two coordinates

In [frob_val](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L34-L53) the equality of contracted ideals in the place hypothesis gives membership of p upstairs. This is exactly the part of transitivity used by the norm and localization proofs. Extracting the other clauses of placeBasic supplies tools for later steps. Neither source uses those clauses. If the distinct coefficient prime l belonged to w, its image would also lie in the maximal ideal above w. A Bézout combination of p and l would put 1 there. Now the cyclotomic evaluation applies. The denominator valuation proof uses the exclusion, while Zerman and Ray evaluate at primes already assumed away from the coefficient prime. Joining these separate sources would overcount F08.

Changing base keeps the place and residue exponent q fixed. If a rational prime r is inert in a quadratic field, q = r². A compatible rational Frobenius squared fixes the quadratic field and acts on the residue closure by the q-power. Conversely the relative Frobenius has this same image modulo inertia. Zerman uses this for triviality and Castella, Grossi and Skinner for localization. Equality of arbitrary absolute lifts would be too strong. For 3 inert in the Gaussian field, cubing sends i to −i in the residue field while the ninth power fixes it. For F07, q is coprime to N because q is a power of p. Two powers of a primitive Nth root agree exactly when the exponents agree modulo N, including the one-element case. Arlandini and Loeffler read the unit from this action and use their inverse convention twice.

## A local calculation and a boundary test

The [consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L151-L163) supplies both values to [t_eq](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L84-L93). Its own hypotheses suffice even without the Frobenius construction. The image of q modulo N is a unit by h1 and q in the l-adics is a unit by h2. Hence q is positive and ψ(q) is a unit. Write u for the complex image of ψ(q) and d for q to the power e. The transported value of P(g) is du. The homomorphism takes the inverse argument to the inverse value, and the field isomorphism preserves sums, products and inverses. Thus the right side transported forward is

$$
 (du)^{-1} + 1 + du = d^{-1}u^{-1} + 1 + d (u^{-1})^{-1}.
$$

This is [eis3](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L121-L121) at the inverse character value. There is no need for a compatibility of complex conjugation with the coefficient embedding. At q = 2, e = 1, N = 5, l = 13 choose the character sending the generator 2 to a fourth root mapping to i and take arithmetic Frobenius at 2. The answer is 1 + 3i/2. Forgetting the inversion in the input gives 1 − 3i/2.

Both determinant applications evaluate the product of finite and cyclotomic characters at good primes. Ray's three eigenvalues before twisting are α², αβ and β². Dividing by αβ would give α/β, 1 and β/α. That division is our observation. It gives no witness for F16.

A further restriction matters in [Ray's local comparison](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/160309/source0.tex#L546-L572). For a local test take coefficient prime 7 and place 29. The cyclic group of order 28 admits a character of order seven. Via the totally ramified cyclotomic extension at 29 this gives a tame inertia character with generator value ζ of order seven. Twist an unramified three-dimensional representation by it. Over the characteristic-zero field ζ − 1 is invertible, so inertia coinvariants vanish. At the prime above 7, ζ reduces to 1 since the seventh cyclotomic polynomial at 1 is 7. Residual coinvariants instead have dimension three. For a trivial starting representation and a Frobenius lift in the twist kernel the two polynomials are 1 and (1 − X)³ modulo 7. Using the literal Dirichlet value zero at the conductor also precludes the [reciprocal step](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/160309/source0.tex#L588-L595). This tests the local substitution only. It does not check global Selmer assumptions. The F15 comparison stays away from the twist conductor.

## Why exact order encodes the kernel

The [character equivalence](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L94-L109) assumes a representative ψ₀ with kernel H. Let G be the unit group modulo N. The quotient G/H embeds by ψ₀ into the multiplicative group of a field, hence is cyclic. Fix a generator of this quotient of order m. Evaluation on it identifies characters of exact kernel H with primitive mth roots in the coefficient ring. Indeed a primitive root gives a well-defined faithful map by taking powers on the quotient, then pulling back and extending by zero on nonunits. These constructions are inverse. They also commute with injective coefficient change.

Order is preserved and reflected because equality of a power with one can be tested after the injection. Two roots with identical images agree by cancellation. For the reverse direction every primitive root upstairs is a power of the image of the chosen primitive root with exponent coprime to m. Taking that same power downstairs preserves exact order. This includes m = 1. The [integral cyclotomic product](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/NumberTheory/NumberField/Cyclotomic/Ideal.lean#L198-L219) uses both directions in comparing factors. The coordinate identification is ours. The source works with primitive roots and already has integral representatives. The Kummer ratio may have smaller order, so it earns only constituent credit. Dropping the seed fails for the inclusion of integers into complex numbers at order three. Dropping injectivity identifies ±1 modulo two.

[The final consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L154-L172) uses the forward map at line 160, its inverse at 166 and reindexing at 172. These are three uses of one equivalence. Run `python3 frob49.py` to check the inert example, local polynomial distinction, 264 exact reciprocal traces and 19,432 ordered pairs of equal-kernel characters on cyclic groups through order 48. These finite checks supplement the arguments above.
