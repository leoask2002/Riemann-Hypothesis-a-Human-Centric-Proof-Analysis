# What one saved route can and cannot certify

A route provides a list of pairs. It does not say that the proof used its inputs jointly. A second problem runs the other way. A summary that preserves every reachable declaration can still lose actual calls. The two tests below address those problems separately.

## 1. Recover the earlier records

[The parser](route-inputs.py) reads [16 saved sources](receipts/route-sources.csv). Use only consecutive hops with an explicit type, body or combined mask. The assertion of the two inputs to the boundary in the earlier replay contributes its proof input once here. Its statement input is already listed in the endpoint table. Empty, null and failed paths contribute no edges. Offsets in the regenerated route-hops.csv are zero-based within each route. Array indices are zero-based, TSV row numbers one-based including the header. Distinct sources can repeat the same exported data.

All 18,937 occurrences reduce to 707 directed pairs with **no internal label conflicts**. Two are 15286 and 15287 into 247090. The [earlier adjacent route](../../reconstruction-v3/adjacent-route.json) explicitly gives this parallel consumer no path to any export. Exclude both. Of 705 retained, 633 are in the successor register and 67 in the explicit register, including 65 in both. The union already counted is 635. This adds **70** to 807,670. Known typed pairs increase from 2,345 to **2,983**, since 638 have a label recovered outside the explicit register. The two figures answer different questions.

[The 70 new rows](receipts/route-added.csv) give archival IDs and directions, supplier and consumer kernel IDs, names, line ranges, both export masks and the independent projection. [Hashes](receipts/route-hashes.csv) cover 16 inputs and 91 distinct source spans at the release. Flag 1 means statement, 2 value, 3 both. The field plain uses only the two named endpoints, known permits recorded helper ownership, and f also permits tentative prefix matches. No new row needs the last approximation. This is recovery of previously reported observations. The original full database was unavailable for fresh extraction.

| Role at the recorded scope | Pairs | How to read it |
|---|---:|---|
| Theorem body referencing a theorem | 17 | All 17 also occur directly in the theorem graph and survive its cover test. |
| Statement only | 8 | An object occurs in a type. This does not establish a proof of the object's properties. |
| Statement and value | 23 | The same object occurs in both. |
| Remaining value references with a non-theorem endpoint | 16 | Inspect the definitions before attributing a proof step. |
| Shared helper only | 6 | The consumer uses a generated proof. Do not attribute the whole generating declaration. |

Of these rows 52 are common to every export and 18 are in the earlier endpoint table. The latter include five shared helpers. The sixth shared case is instructive. [ChTT_at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/Chosen.lean#L18-L19) bounds a cardinality. [BoundsAtX](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/Chosen.lean#L38-L40) bounds two analytic expressions. The environment attributes the shared term to ChTT_at._proof_1. There is no named link from the former definition to the latter in the separate graph. Treating this as an application of the cardinality bound would invent mathematical content.

**Two checks that matter to reconstruction.**

* G13 has three newly recovered theorem inputs at [one call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49-L54). In line 53 the one-character argument takes main_holds, mprime_holds and lemmaP together. It also needs the cohomological data, both rigidity arguments, Kato, admissibility and automorphy. A witness for one of the three cannot supply this composition.
* At G17, [supplyOfAdm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostOfField.lean#L17-L23) has a statement-only reference to VVle. [supplyOfAdmOf](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L13-L135) uses it in statement and value. Preserve [the two actual threshold changes](cover.md) inside the second declaration. Finding a type in the wrapper does not provide the arithmetic estimate.

Across all 705 retained pairs there are [23 differences](receipts/route-labels.csv) from f, all involving an additional statement label in the projection. Two overlap previously known disagreements. The union of the original four conflicts and the 21 additional ones is 25. Four of the 23 occur among the 70 new pairs. The archived label is retained in this register. Agreement on direction does not settle the statement label.

## 2. Recheck identifiability after adding the recovered labels

[The strengthened construction](route-switches.py) runs [the earlier model test](env-models.py) with all 2,983 fixed labels, the 806,998 nearest steps, the ordered breadth-first traversal, distances, masks, body and 56-pair cut, and the total counts by kind. It now also checks both inputs of allChi and the five full and body-only sizes after removing its proof input, including exact equality with the 41 surviving directed pairs in the full union. It does not assume that other paths recorded as shortest in a separate experiment would be shortest in every model.

The [two models](receipts/route-models.json) still attain the [earlier minimum edit counts](environment.md#two-optimal-counterexamples-to-identification-by-summary) against the candidate projection. There are 20 additions, 29 removals and $25+230243$ relabelings. Each relabeling withdraws and replaces one record. That gives 230,297 withdrawals and 230,288 additions with labels. They differ from each other at [52 pair positions](receipts/route-differences.csv) and on 460,506 positions including label differences.

**A stronger negative test.** Start at the first model and keep its entire body graph fixed. [Each certificate](receipts/route-switches.csv) lists a middle vertex $v$ and two consumer–supplier pairs $(c_1,p_1),(c_2,p_2)$. Both type-only edges may be crossed. This yields **at least $2^{1851}$** graphs consistent with the above tests. They also agree with each other on every vertex's in- and out-degrees by kind, and on all reachability both before and after the cut. These extra degree and reachability data are common to the constructed graphs. They are not known degrees of the historical database.

1. For every $i,j$ the directed route $c_i\to v\to p_j$ already uses two unchanged body edges outside the cut. The replacement therefore cannot change reachability, including under the 56-pair deletion. The separate 41-pair endpoint traversal is also unchanged. None of the five vertices in any switch is among the 27 it visits. Each consumer and each supplier still has one of these type edges.
2. The old edges are outside all protected lists and the witness forest. The crossed edges are absent, nonloops, and satisfy $d(p_j)\le d(c_i)$. A new edge cannot shorten a recorded path or win an equal-distance tie. The old parent still occurs when its child is first discovered. This preserves the original queue order by induction.
3. The 7,404 positions are disjoint. The code rechecks the model with all switches together after sorting the adjacency lists again. Every subset works by the same argument. The all-switched model need not attain the earlier minimum edit count.

These are combinatorial examples, with no claim that the changed pairs are emitted by Lean or belong to the historical database. They refute recovery from the specified summaries. They have no historical credit.

## 3. Keep every first named input in the theorem graph

[The computation](first-inputs.py) uses the [same 3,022,595 theorem-to-theorem body links](cover.md). For each visible theorem follow every branch, passing through generated theorems until the first visible theorem. Visibility means the existing project rule aux_rule=self. No traversal through definitions is allowed here. In particular the two G31 endpoints outside this relation still need their own review. Roots and membership are those of the full project inventory. A theorem's membership in a path does not require a theorem-only route from its root.

For each consumer $c$ and terminal input $p$ record every possible first hop and shortest and longest lengths for that hop. The block order decreases strictly, so the recursion terminates. An independent reverse traversal starts at the inputs, stops at each named consumer, and recovers the identical set of 1,477,988 triples. There are 1,438,979 distinct $(c,p)$ and 18,227 with multiple first hops. All 1,158,587 named cover edges reappear with the same minimum lengths. A cover discards an input when another named theorem intervenes in the reachability order, even if there is also a direct reference.

For each $c$ with $n$ inputs count $\binom n2$ unordered pairs. To count pairs forced to share a first hop, group the inputs whose first-hop set is a singleton by that hop, then sum the same binomial counts. Necessity follows by varying either choice separately. Sufficiency follows by equality of the two singleton sets. This test says nothing about whether the downstream arguments are disjoint. Higher-arity families remain intact in first-inputs.parquet.

| Theorem-body rule | Inputs | Consumers with at least two | Pairs of inputs at a consumer |
|---|---:|---:|---:|
| Direct named calls | 1,426,636 | 251,495 | 4,821,145 |
| Named covers | 1,158,587 | 239,049 | 2,535,647 |
| First named hits through generated theorems | 1,438,979 | 253,435 | 4,880,686 |

Of the last set 1,490 pairs are forced to share a first hop and 4,880,680 belong to consumers common to all five paths. Keeping only direct calls would miss 12,343 inputs and 59,541 pairs. Keeping only covers would lose 280,392 inputs and 2,345,039 pairs. There are 14,386 consumers with at least two first inputs but fewer than two covers. None of these counts is an estimate of the number of mathematical ideas.

[All five export totals](receipts/family-totals.csv) use root order in [Main](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L12). [The site table](receipts/family-sites.csv) links back to the earlier register and [the per-ID totals](receipts/family-summary.csv) include all 34 compatibility checks. Blank counts mark locations outside this relation. The wider locations in that table are a subset of the broader audit. They do not change the denominator of 197.

## 4. Replay and interpretation

Use the [prior inventory](source-evidence.md), [cover extraction](cover.md) and [environment comparison](environment.md) at the same pins. The following commands run from manuscript/whole-proof. Use empty output directories and ordinary Python with assertions. Set inv to the directory with constants.parquet and declarations.parquet, cov to the one with raw-pairs.parquet and proof_paths.parquet, envout to the one with env-tests, env-join, env-nodes and env-links, and prior to the Review 16 directory with credits.parquet. Set lean to the release checkout, cache to a local historical file cache and out to a fresh output directory.

~~~sh
python -B route-inputs.py "$inv" "$envout" "$prior" "$lean" "$out"
python -B first-inputs.py "$inv" "$cov" "$out"
python -B input-cuts.py "$inv" "$cov" "$out"
python -B route-switches.py "$inv" "$envout" "$out"
python -B route-ledger.py "$out"
python -B classes-seventeen.py
python -B period-seventeen.py
python -B cases-seventeen.py
python -B route-pins.py "$lean" "$cache"
~~~

The 21 data outputs agreed in two runs, comparing text bytewise and Parquet as multisets in both directions. The two synthetic outputs in the results directory are stored here as route-models.json and route-differences.csv to keep the earlier experiment intact. [Location checks](route-pins.py) compare both whole-file and line-span hashes against [the receipt](receipts/route-pins.csv). Those hashes certify text locations. The inference comparisons must be read. The finite controls are independent checks of stated consequences, with no re-elaboration of the full Lean project.
