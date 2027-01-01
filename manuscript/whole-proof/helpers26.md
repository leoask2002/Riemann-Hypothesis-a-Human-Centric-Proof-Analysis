# A recursive proof hidden by the theorem filter

**Review 26 · 1 January 2027** · [Graph comparison](graph26.md) · [Reproduce](scope-replay.md)

All 23 changes in the number of dominated inputs among the 5,806 reviewed pairs involve one consumer, `theta_tower_step_norm_identity` (396315), and one input, `Fit.down_left` (395406). The [consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/WittTowerNormStepOfLargeRank.lean#L76-L89) first uses the shared-base tower result. [Later](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/WittTowerNormStepOfLargeRank.lean#L116-L121) it also applies the one-step descent directly. This is a real instance of the same descent being used at two different levels.

[Fit.down_left](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/DownRight.lean#L60-L69) takes a fit at left rank parameter $b+2$ to one at $b$, preserving the right parameter. [fit_down_left_mul](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsRealEmbeddingsSharedBaseTowerStage.lean#L199-L203) iterates this step from $b+2k$ by induction on the natural number $k$. In the successor case the identity $b+2(k+1)=b+2k+2$ licenses the single step, after which the induction hypothesis applies. The [shared-base proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsRealEmbeddingsSharedBaseTowerStage.lean#L245-L249) rewrites both ranks and applies the left iteration inside the right iteration.

In the kernel the path runs 395409 → 395408 → 395407 → 395406. Vertex 395407 is the generated `_f` definition belonging to the recursive theorem at lines 199–203. The earlier traversal admitted only theorem helpers. Admitting this definition restores the last two edges as one contracted edge. [Removing 396315](receipts/scope-helpers-cuts.csv) now leaves a path from every root to 395406. The [23 affected counts](receipts/scope-helpers-focus.csv) fall by one each, matching the unrestricted value graph. Eleven fall to zero and twelve fall to one.

Across all 5,806 reviewed pairs, only [ordinal 634556](receipts/scope-helpers-distances.csv) changes its supplier distance. The prior zero denoted no path. Now the shared-base result reaches `Fit.down_left` in two contracted steps. Their separate uses at lines 89 and 119 still justify the original local reading.

## How large is the omission?

[The sensitivity test](scope-helpers.py) admits all 16,577 project definitions classified as `prefix` as intermediate vertices, retaining the same named theorem endpoints. It follows only value references, stops at the first named theorem on each branch and takes minimum path lengths. It excludes named definitions and other classes of definition. This mechanical boundary still requires source review.

* All 1,438,979 prior contracted edges retain their lengths. There are **2,792 additional edges** at 945 consumers, giving 1,441,771 total.
* Pairing each additional input with every other input at its consumer adds **6,521 distinct triples** at 610 consumers after deduplication. None occurs in the frozen index. An independent sum of the binomial coefficients of the new input counts gives 4,887,207 triples.
* The expanded count leaves 4,881,401 triples outside the 5,806 readings. The frozen comparison remains 4,874,880 outside 4,880,686. The new triples are candidates for review. No historical match follows from these counts.

[File hashes](receipts/scope-helpers-digest.csv) identify the generated additions in `prefix-arcs.csv` and `prefix-pairs.csv`. The [full rerun](scope-expand.py) keeps all original ordinals and assigns 4,880,687 through 4,887,207 to the additions in ascending order of consumer, left input and right input.

## What changes outside the sample?

Breadth-first searches and a separate induction on declaration IDs agree on the shortest distances for all 4,887,207 triples. Among the original triples, **1,164** input pairs gain a path and **33** paths become shorter. Another **667** pairs among the additions have a path. The expanded graph gives 503,826 pairs with a path, of which 455 have two local readings. A path measures dependency regardless of whether the inputs are used jointly.

| [Expanded traversal](receipts/scope-expand-counts.csv) | No path between inputs | One edge | Longer path | Consumer unreachable | Dominated count too high |
|---|---:|---:|---:|---:|---:|
| Original triples | 4,377,527 | 295,490 | 207,669 | 60,471 | 29,326 |
| Additional triples | 5,854 | 487 | 180 | 237 | 29 |
| Together | 4,383,381 | 295,977 | 207,849 | 60,708 | 29,355 |

The first three columns partition triples by the path between their inputs in the expanded graph. The last two compare the consumer's role from the common root against the graph of all value references. The two dominator algorithms agree for every root and for the common root. The common root reaches 634,445 named theorems, up from 632,048. The [comparison by count](receipts/scope-expand-matrix.csv) changes for 13,349 original triples. This includes 10,569 with newly reachable consumers. Of the 13,349, exactly 13,292 now agree with the full value graph. Agreement on the 5,806 reviewed triples therefore coexists with **89,797 unresolved differences among the original triples** and 266 more among the additions.

The [generated file](receipts/scope-expand-digest.csv) `expansion.csv` contains 14,399 original triples whose distance or dominated count changed and all 6,521 additions. Other original triples keep both earlier measurements. A prior value of −1 marks an added triple. Distance zero means unreachable between the inputs. Counts 0, 1 and 2 indicate how many inputs the consumer dominates. Code 3 means the consumer itself is unreachable. These differences measure how much the choice of graph matters to the audit. They give no historical credit.
