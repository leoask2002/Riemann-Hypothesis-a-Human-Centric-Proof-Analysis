# How much of a finite reordering has a precedent?

The five proofs share at least [56 explicit identities](receipts/finite-methods.csv) reordering three to five finite sums and [68 direct calls](receipts/finite-consumers.csv) to those identities in 66 named project theorems. They give a controlled test of how to count reassembly. A mathematical operation may occur many times. Two proofs of one identity can use different compositions. This test leaves the fixed Edition 16 register unchanged.

## A source-first denominator

Start with 6,099 reached, named project theorem bodies having direct value references to both Finset.sum_comm and Finset.sum_congr. Search the conclusion for a literal equality between nests of three to five sums with distinct names, the same indexed bounds on both sides, unchanged application of one function to the same variables in the same argument order and a nonidentity permutation of the binders. Exclude bounds mentioning an index variable. The [filter](finite-sites.py) uses a narrow grammar. Alternative formulations, other notation, indirect calls and proofs with different inputs fall outside it. The 6,043 exclusions have no negative historical grade.

All 38 bodies having just these two named theorem inputs pass, as do 18 with additional inputs. Every selected declaration has mask 31. Each direct consumer has both a kernel reference and a written occurrence of the supplier's terminal name within its source span. There is one archived nearest consumer per identity. Of those 56 pairs, 22 already passed the stricter marker test, 26 had ambiguous suffixes and eight had no recognized marker. [Only the latter 34](receipts/finite-added.csv) earn additional structural credit. The other 12 calls go to additional consumers. Their earlier inventory membership is outside this count.

## Reconstructing the inference

In an additive commutative monoid with independent finite ranges, two neighboring binders can be interchanged. Fix the outer indices, apply the double-sum identity with the remaining inner sum as summand and lift back through the fixed binders by congruence. Bring the desired first variable left one step at a time, then repeat on the remaining variables. Each step removes exactly one inversion relative to the target order. Every adjacent exchange changes that count by one. This proves the construction is shortest **among adjacent exchanges**.

The sum of these minima across the 56 occurrences is 208. One identity, 852251, has just one exchange. The other 55 require composition in this model. Literal counts of sum_comm agree with the minimum 54 times. That comparison does not recover a proof term. Two discrepancies show why the distinction matters.

* [110041](receipts/finite-methods.csv) reverses the first three binders by calling 110040, then makes two written exchanges. The resulting order 3421 is used by 110043, mvZ_mvZ_comp, at line 42 in FockSubstitutionIdentities. The comparison tests the resulting order. Harrison's first three exchanges do not implement this same helper.
* 705329 packages two indices as one product, swaps two products once, then expands the sums. The order 3412 is consumed at line 37 by 705330, conj_hTens. A historical four-exchange proof aligns with the resulting order. The packaging and expansion still require a separate precedent.

The [consumer table](receipts/finite-consumers.csv) links each target to the receiving command by declaration ID. Each reconstruction also compares multisets of summand arguments on unequal finite ranges and with an empty range. Two negative controls reject unwarranted generalizations. Summing j+1 over 0 ≤ j ≤ i < 2 gives 4. Replacing that domain by 0 ≤ i ≤ j < 2 gives 5. Concatenating the four strings a,b,c,d in row order gives abcd, while column order gives acbd. The proof depends on preserving the domain and on commutativity.

## What the earlier authors actually did

The [source readings](finite-history.md) identify the intervening equalities and the theorem that uses each result. In the [source table](receipts/finite-sources.csv) H is Harrison on associativity in 2010, O is the Odd Order project on inverse Dade images in 2018 and A is Affeldt, Hagiwara and Sénizergues on coding in 2019. A's chain goes from the left member to the common expression and then backwards along the right member. For H the two members have different summands before delta evaluation. Joining their exchanges would be invalid.

Number initial positions from the outside. A W in this **order comparison alone** means the entire permutation occurs on a contiguous interval of one recorded chain, forwards or backwards. Only a prefix or suffix fixed throughout that interval may be suppressed. We compute relative positions afresh at the interval's start. A C means only an exchange constituent has been verified. This test permits different shortest decompositions and restricted coefficient types. It cannot certify the complete argument of a consumer.

| Order | Occurrences | Earlier sources passing the order test |
|---|---:|---|
| 1324 | 1 | H, A |
| 231 and 312 | 2 and 5 | H, O, A |
| 3142 | 1 | H, A |
| 321 | 11 | H |
| 3412 | 26 | H |
| 3421 and 4312 | 4 and 2 | H |
| 4231 | 1 | None located |
| 4321 | 2 | None located |
| 34512 | 1 | None located |

For example, H goes from p,u,s,t to s,p,u,t in two steps. With s fixed, the final three carry p,u,t through p,t,u and t,p,u to t,u,p. This is the three-index reversal. The first four swaps exchange the two pairs. The full five-swap permutation and its inverse do not give 4231.

The [168 comparisons](receipts/finite-matches.csv) join to the source table on key, to targets on producer = declaration_id and to calls on producer and consumer. Chain endpoints are zero-based and binder positions one-based. The [check](finite-history.py) finds at least one full order for **52 of 56 occurrences, eight of 11 distinct orders**. Nine occurrences have multiple sources. There are four order gaps, 568618, 211236, 252214 and 1061032. All four have constituent evidence. The historical use of the full receiving argument remains ungraded across this family. A further 2018 proof repeats Harrison's schedule and imports his work. No independent second derivation is inferred from a new author, language, or application.
