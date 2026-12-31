# Repeated exchanges of finite sums in earlier proofs

Three applications available by 2019 compose adjacent exchanges in the same nested sum. One contains the exact exchange of two pairs and a fifth swap giving the inverse of the order 4,3,1,2. The other two establish different permutations. Dates refer to inspected source snapshots. Orders list original binder positions from outermost to innermost, keeping every argument of the summand in its original role.

## John Harrison · HOL Light · 13 February 2010

[Harrison's file](https://github.com/jrh13/hol-light/blob/e736197400af93326c411dcc19d821f37a4f50cf/Multivariate/clifford.ml#L1-L5) in the [initial check-in](https://github.com/jrh13/hol-light/commit/e736197400af93326c411dcc19d821f37a4f50cf) defines [`Product`](https://github.com/jrh13/hol-light/blob/e736197400af93326c411dcc19d821f37a4f50cf/Multivariate/clifford.ml#L368-L373) by two sums over the powerset of the coordinate indices. In [`PRODUCT_ASSOCIATIVE`](https://github.com/jrh13/hol-light/blob/e736197400af93326c411dcc19d821f37a4f50cf/Multivariate/clifford.ml#L403-L434), the proof expands a component of each bracketing. Each side now has four finite real sums. Lines 411–420 specialize [`SUM_SWAP`](https://github.com/jrh13/hol-light/blob/e736197400af93326c411dcc19d821f37a4f50cf/iterate.ml#L1485-L1491) to the powerset and apply it at specified binder depths. Lines 426–428 perform the exchanges.

On the right, label the outer two indices p,u and the inner two s,t. The outer p indexes a component of the product of x and y. The inputs x,y,z have indices s,t,u. The first two right-side swaps bring s out. After fixing s by `SUM_EQ`, the same two depths bring t out. The last right-side swap exchanges p and u.

| Step | Right-side order, retaining fixed prefixes | Original positions |
|---|---|---|
| Initial | p u s t | 1 2 3 4 |
| Swap at depth 1 | p s u t | 1 3 2 4 |
| Swap at depth 0 | s p u t | 3 1 2 4 |
| Fix s, swap at depth 1 | s p t u | 3 1 4 2 |
| Swap at depth 0 under s | s t p u | 3 4 1 2 |
| Fix t, swap at depth 0 under s,t | s t u p | 3 4 2 1 |

The four-swap prefix exchanges two pairs. Reading the full right-side permutation backwards gives 4,3,1,2. This table reconstructs the binder order in one proof. The author interleaves left-side exchanges and applies congruence as prefixes align. All four indices remain accounted for until the subsequent delta evaluation at line 432. The proof assumes closure and associativity of the index operation and a multiplicative identity for the weights. [`GEOM_ASSOC`](https://github.com/jrh13/hol-light/blob/e736197400af93326c411dcc19d821f37a4f50cf/Multivariate/clifford.ml#L466-L486) applies it to geometric multiplication.

This is a comparable whole use of the pair exchange. The four domains here are the same nonempty finite powerset and the component sums are real. The source does not quantify over four arbitrary finite sets or all additive commutative monoids. The prefix and its extension count as one application.

## Odd Order project · Coq · 17 April 2018

The [listed contributors](https://github.com/math-comp/odd-order/blob/ffd7e3a87c9f57ce6dae91512ca6931cf8fbb7ac/AUTHORS#L1-L15) are credited collectively in this [initial import](https://github.com/math-comp/odd-order/commit/ffd7e3a87c9f57ce6dae91512ca6931cf8fbb7ac). Under the [Dade hypothesis with A the nonidentity part of H](https://github.com/math-comp/odd-order/blob/ffd7e3a87c9f57ce6dae91512ca6931cf8fbb7ac/theories/PFsection7.v#L227-L233), [`invDade_seqInd_sum`, Peterfalvi (7.7)](https://github.com/math-comp/odd-order/blob/ffd7e3a87c9f57ce6dae91512ca6931cf8fbb7ac/theories/PFsection7.v#L261-L280) computes the self-inner product of the inverse Dade image. The [proof at lines 321–334](https://github.com/math-comp/odd-order/blob/ffd7e3a87c9f57ce6dae91512ca6931cf8fbb7ac/theories/PFsection7.v#L321-L334) names the summand F(ξ,μ,x). Line 329 uses `exchange_big`, fixes ξ by `eq_bigr`, then uses `exchange_big` again. The order goes from x,ξ,μ to ξ,x,μ to ξ,μ,x. The innermost sum over x supplies the character pairing with the identity contribution removed. [`Dade_Ind1_sub_lin`, Peterfalvi (7.8)](https://github.com/math-comp/odd-order/blob/ffd7e3a87c9f57ce6dae91512ca6931cf8fbb7ac/theories/PFsection7.v#L426-L433) substitutes this norm formula for νζ.

This is a whole use of the three-index rotation. The domains are a finite group subset and two copies of a sequence S of class functions, under a permutation hypothesis, with `algC` coefficients. It supplies a constituent of a four-index exchange.

## Affeldt, Hagiwara and Sénizergues · Coq · 29 December 2019

The [file header and paper attribution](https://github.com/affeldt-aist/infotheo/blob/449b55665f02c0ad1279c7681e7979cd292807d9/information_theory/channel_coding_direct.v#L1-L22) identify the authors and project. The [checked revision](https://github.com/affeldt-aist/infotheo/commit/449b55665f02c0ad1279c7681e7979cd292807d9) of [`second_summand`](https://github.com/affeldt-aist/infotheo/blob/449b55665f02c0ad1279c7681e7979cd292807d9/information_theory/channel_coding_direct.v#L482-L511) compares two orders of four finite real sums. The [three exchanges at lines 557–562](https://github.com/affeldt-aist/infotheo/blob/449b55665f02c0ad1279c7681e7979cd292807d9/information_theory/channel_coding_direct.v#L557-L581) take the left order j₀,j₁,jᵢ,j₂ to j₁,j₀,jᵢ,j₂ and the right order j₁,j₂,j₀,jᵢ through j₁,j₀,j₂,jᵢ to that same order. This groups the two tuple ranges separately from the two selected words, enabling factorization at lines 563–572. [`random_coding_good_code`](https://github.com/affeldt-aist/infotheo/blob/449b55665f02c0ad1279c7681e7979cd292807d9/information_theory/channel_coding_direct.v#L753-L769) consumes the resulting identity at line 768.

This is the four-index permutation 2,4,1,3. It supports repeated exchanges with distinct finite domains and a fixed summand. It does not supply a second exact pair exchange. The two Coq applications share the Mathematical Components [`exchange_big` rule](https://github.com/math-comp/math-comp/blob/a06d61a8e226eeabc52f1a22e469dca1e6077065/mathcomp/ssreflect/bigop.v#L1581-L1587), shown here in a December 2019 snapshot for comparison. No exact dependency lock or independent derivation is inferred.

**Negative check.** The [28 December 2019 Isabelle snapshot](https://github.com/isabelle-prover/mirror-isabelle/blob/08fd352199c2ee44c100befd2dda488c0d9e891a/src/HOL/Analysis/Finite_Cartesian_Product.thy#L1051-L1062) has two nearby `sum.swap` calls. One belongs to matrix multiplication associativity and one to matrix-vector associativity. Neither proof composes the two calls.

## A repeated proof and another failed comparison

Li, Shi, Guan, Wang and Ma give a [geometric algebra development](https://github.com/jrh13/hol-light/blob/b05f1d7db1ed75795f234f969aacea68ee8cc540/Geometric_Algebra/geometricalgebra.ml#L1-L10) in the 22 October 2018 HOL Light version. Its [pair of sums](https://github.com/jrh13/hol-light/blob/b05f1d7db1ed75795f234f969aacea68ee8cc540/Geometric_Algebra/geometricalgebra.ml#L678-L683) leads to [PRODUCTGA_ASSOCIATIVE](https://github.com/jrh13/hol-light/blob/b05f1d7db1ed75795f234f969aacea68ee8cc540/Geometric_Algebra/geometricalgebra.ml#L713-L742) and the same five right-side swaps in lines 734–736. [GEOMGA_ASSOC](https://github.com/jrh13/hol-light/blob/b05f1d7db1ed75795f234f969aacea68ee8cc540/Geometric_Algebra/geometricalgebra.ml#L775-L777) and [OUTERGA_ASSOC](https://github.com/jrh13/hol-light/blob/b05f1d7db1ed75795f234f969aacea68ee8cc540/Geometric_Algebra/geometricalgebra.ml#L834-L836) consume it. Use the H rows and their target and consumer links in [the comparison table](receipts/finite-matches.csv) for this identical schedule. It has the same restriction to real components and powersets. The file imports Harrison's work. We retain it as a reuse control and grant no additional lineage or permutation credit.

The 28 December 2019 [list factoring argument](https://github.com/isabelle-prover/mirror-afp-devel/blob/6924deccc1ecf856f9e0f8e3dac046437c5010e3/thys/List_Update/List_Factoring.thy#L1848-L1881) exchanges an index with a constrained pair at line 1857, then with a different variable in another summand at line 1877. These exchanges do not compose on the same summand.
