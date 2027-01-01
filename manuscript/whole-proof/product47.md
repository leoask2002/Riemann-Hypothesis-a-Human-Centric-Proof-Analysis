# What an integer product can certify

[Two source records](product47-uses.csv) extend the [earlier failed transfers](local34.md). Both primary TeX versions were archived on 5 October 2026. The date is an upper bound on availability, not an original submission date. The W is for one local application of the method. Withholding the equality case leaves the previous gap unchanged.

## What has to be applied

[vl_bound, body 1361233](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L54-L68) starts with a nonzero integer N, a prime p, finite groups of nonzero factors in an algebraic closure of the p-adics, and a comparison of norms. With v(p) = 1 it proves

$$
|N|_p\leq\prod_o\prod_{r\in X_o}|f_{or}|_p
\quad\Longrightarrow\quad
\sum_o\sum_{r\in X_o}v(f_{or})\leq v_p(N).
$$

Both sides of the norm comparison are positive. Applying the negative base-p logarithm reverses order and splits both finite products, including empty products. [The caller](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110-L172) selects the sets, obtains nonvanishing and the comparison, invokes the result on line 167, reindexes the sum and pays a factor of two. A source using equality exercises the full local input and output at that specialization. It gives no instance of the strict comparison. For example N = p² and one factor p give strict inequality and cannot satisfy the same product identity.

## One whole local use in two examples

Gambheera and Vallières, arXiv:2508.07373v1, [starting_pt1](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/183011/source0.tex#L1915-L1919), set N = −2χ(Xₙ)κ(Xₙ). Under [connectivity and negative Euler characteristic](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/183011/source0.tex#L2021-L2031), the tree number is positive and N is nonzero at the levels in question. The product in the identity consists of the trivial derivative as a singleton and the nontrivial character values grouped by exact order. The identity precludes a zero factor. These finite character values use roots of unity, so the calculation inside the completed field restricts to algebraic values. See the [grouping by order](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/183011/source0.tex#L1989-L2017). No individual integrality assumption on the valuation is needed.

* [Example 1](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/183011/source0.tex#L2118-L2132) has p = 2 and n ≥ 2. The derivative is 2ⁿ − 2, the order-two value is 2ⁿ⁺¹, the two order-four values are 2ⁿ each and all higher factors are 1. The authors take the valuation of the product to obtain 1 + 2 + v₂(κ) = 1 + (n + 1) + 2n. Dividing the integer product directly by −8(1 − 2ⁿ⁻¹) gives κ = 2^(3n − 1).
* [Example 2](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/183011/source0.tex#L2133-L2147) uses the odd prime 3 for n ≥ 1. The derivative 4·3ⁿ⁻¹ − 2 is a unit even at n = 1. The two values 5·3ⁿ each have valuation n. The higher series is a unit because its constant is 1 and the argument has positive valuation. As χ = 3(1 − 2·3ⁿ⁻¹), one gets 1 + v₃(κ) = 2n.

This supplies **one W** under the method rule. The source does not select one integer before varying the auxiliary prime, let alone bound all required lengths by that integer. G13, its connections and the narrow rule receive no new credit.

## A condition missing from the general argument

The [series lemma useful_p_s](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/183011/source0.tex#L493-L516) as printed allows P(T) = T. The term of order 1 then evaluates at zero. Its valuation is infinite or undefined. Even dropping that level leaves the counterexample P(T) = Φ_{pᵃ}(1 + T) for a positive integer a. It vanishes at level a. The worked examples above need neither assertion.

**Corrected deduction for the tail.** Retain complete levels j > j₀ and require nonvanishing at every retained argument. This holds in the application whenever the evaluated factors belong to the nonzero product. Divide a nonzero integral series by pᵘ where u is the minimum coefficient valuation. Let λ be the first index with unit coefficient and e = φ(pʲ). At a primitive root ζ of order pʲ the argument ζ − 1 has valuation 1/e by the Eisenstein polynomial Φ_{pʲ}(1 + T). When e > λ the term at λ uniquely minimizes the valuation. Earlier nonzero terms have valuation at least 1, later terms have valuation at least k/e > λ/e at index k, and the series converges. The strict comparison with the coefficient alone on line 511 fails for k = 0. Distinctness of zero terms is also unnecessary.

Each large layer therefore contributes eu + λ. Earlier retained layers give finite integers since the product over a layer is Galois invariant in the local cyclotomic field. Summing φ(pʲ) telescopes and gives u·pⁿ + λn + a fixed integer for large n. The strict threshold matters. At e = λ use Φ_{pʲ}(1 + T) + p². Its first unit index is e and the evaluated valuation is 2 instead of 1, even with nonvanishing on that layer.

## Why a second source stays at C

Ray and Vallières, arXiv:2209.04890v2, [pow_ser_ev and prod_fo](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/130542/source0.tex#L570-L587), factor ℓⁿκₙ. Their [three-loop bouquet](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/130542/source0.tex#L1182-L1185) has [explicit counts and an order](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/130542/source0.tex#L1214-L1222). The intervening theorem is credited to McGown and Vallières III, Theorem 6.1. The branched paper [names the same lineage](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/183011/source0.tex#L157). The example does not display the intermediate valuation sum. A shared author and shared derivation block independent credit.

**Our check.** For N = 2ⁿ the lift is a cycle with three choices at each step. A spanning tree omits one step, giving N·3ᴺ⁻¹ trees, also correct for N = 2 with six parallel edges and N = 1 with a single vertex. The twisted factor is 3(1 − ζ)(1 − ζ⁻¹). Evaluating (Tᴺ − 1)/(T − 1) at 1 gives N for each product over nontrivial roots. Thus the total is 3ᴺ⁻¹N² with valuation 2n, also obtained by summing 2/φ(2ʲ) per root in each level. Removing the leading N leaves order n. [Exact arithmetic](product47.py) checks these calculations and tree cofactors. Our reconstruction adds no historical use.
