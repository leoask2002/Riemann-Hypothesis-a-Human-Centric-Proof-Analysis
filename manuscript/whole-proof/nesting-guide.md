# N2 · Where the proof uses two results together

**Review 25 · 1 January 2027** · [Previous register](grid-guide.md) · [All 297 identifiers](receipts/grid-status.csv) · [Earlier applications](applications-twenty-five.md) · [Reproduce](nesting-replay.md)

**The universal historical thesis remains conjectural.** Two readings now exist for every pair in the original selection. One more consumer adds 36 pairs. The selections cover 5,016 out of 4,880,686 candidate pairs. The stronger mathematical estimates below are conditional on the actual upstream results. The eight historical comparisons add three constituent uses and five exclusions. None warrants a whole-use promotion.

## Why reading the consumer matters

Take [unitary approximation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsUnitaryApproxPoincareSeries.lean#L94-L131). The result first fixes a positive multiplier. Only then are the prime, point, trait and exponent chosen. The argument [obtains closedness and chooses a theta system](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsUnitaryApproxPoincareSeries.lean#L106-L110). Closedness licenses the choice. The proof of the theta result also reaches the closedness lemma internally through **35** edges, the longest shortest path between any two indexed inputs. These facts answer different questions. The local composition is visible even without expanding any of those 35 edges.

The [first reading](nesting-addition-a.tsv) grouped A and F because one feeds the other. The [second](nesting-addition-b.tsv) records the intermediate conclusion separately. Keep two stages at 108 and 109, with a directed connection. At [114–115](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsUnitaryApproxPoincareSeries.lean#L114-L115) keep C, D and H together because the action bound and weight positivity are immediate arguments to a single application. At [117–131](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsUnitaryApproxPoincareSeries.lean#L117-L131) preserve the dependence of the approximant on the chosen trait and exponent. The conclusion for other traits allows a second bound. There is no uniform choice of that approximant established here.

This extends the frozen selection by [nine inputs](receipts/nesting-extra-inputs.csv) and [36 pairs](receipts/nesting-extra.csv), with three joint, 25 distinct and eight contextual dispositions. The exact site of the implicit finiteness instance remains an inference from context. The theorem itself was present in the export. Its composition was missing from the earlier reading sample. It still needs a mathematical inventory and historical search before inclusion as a new method.

A second example warns against identifying a direct argument with a necessary premise. [The standard Siegel–Weil conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/SiegelWeilStandard/SiegelWeilStd.lean#L8-L8) passes two proofs to [the splitting lemma](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/SiegelWeilActions/CtSplitOf.lean#L10-L11). That lemma ignores both arguments in its body. Keep the calls in the transcript. Its displayed derivation of the splitting conclusion does not depend on the values supplied. No conclusion about dispensability elsewhere follows.

## Two readings and their limits

[Combined register](receipts/nesting-register.csv) · [Four readers’ notes](readers-twenty-five.md) · [Decisions](receipts/nesting-disputes.csv) · [Roles](receipts/nesting-roles.csv) · [Per-path coverage](receipts/nesting-coverage.csv)

| Subset | Pairs with two readings | Contextual | Other disagreements | Other agreements |
|---|---:|---:|---:|---:|
| [Earlier priority review](priority-decisions.md) | 1,680 | 186 | 442 | 1,052 |
| Remaining [signed](receipts/signed-pairs.csv) and [descent](receipts/address-descent.csv) | 3,300 | 177 | 165 | 2,958 |
| Added consumer | 36 | 8 | 1 | 27 |
| Combined | **5,016** | **371** | **608** | **4,037** |

The original review compared relation types and supporting inputs. Even when the type agreed, 139 named cases differed in support. The later comparison asks whether the first visible tasks form one local stage. We keep these criteria separate. The 608 is the sum of two kinds of disagreement. It cannot estimate inter-reader reliability across the proof.

Three fresh model readers, without the prior groupings, split the remaining 92 consumers between them. Their 597 supplier descriptions comprise 182, 217 and 198 records. Fourteen implicit inputs account for the 177 contextual pairs. For the other pairs the readers and the earlier record agree 104 times on a common stage and 2,854 times on different stages, counting the two earlier “separate” labels as different. Of 165 disputed pairs in 38 consumers, 126 went from same to different, 39 the other way. [Line-by-line review](nesting-decisions.tsv) favors the first grouping in 52 and the second in 113. The [proposed partition](receipts/nesting-pairs.csv) leaves 131 common and 2,992 different. Each proposed grouping is transitive within its consumer. A common application can take several independent premises. Two different stages can depend tightly on one another.

Every recorded disagreement has a proposal. These are model readings, without independent human confirmation. A pair of first uses can also hide a later reuse, a branch or a second composition. Some are elaboration context. Do not equate a row with an idea or count agreement as a prior application.

## A check over all five dependency paths

Starting from the [verified export](address-replay.md), follow theorem-body references through generated theorem helpers and stop at the first named project theorem on each branch. In the graph of 651,774 named project theorems this gives 1,438,979 edges, of which 12,343 require a helper. The shorter retained distance is the number of such edges between suppliers. The original edge depth through helpers is stored separately. In this export each edge decreases the declaration ID. Thus only the higher input ID can reach the lower one. A breadth-first search and a separate induction on IDs agree on **all 4,880,686** queries.

| Reach from a supplier to its partner | All pairs | Original 4,980 | Added 36 | Without these readings |
|---|---:|---:|---:|---:|
| One edge | 294,897 | 210 | 1 | 294,686 |
| At least two edges | 207,098 | 222 | 2 | 206,874 |
| No path in this graph | 4,378,691 | 4,548 | 33 | 4,374,110 |
| Union | **4,880,686** | **4,980** | **36** | **4,875,670** |

A structural positive is a way to prioritize reading. It cannot classify a local combination. In the [3,300 comparisons](receipts/nesting-agreement.csv) just 7 of 131 proposed joint steps have a path, against 247 of 2,992 different steps and 59 of 177 contextual pairs. Among 253,435 consumers with two or more suppliers, 145,221 have no such path, 54,998 have maximum distance one and 53,216 a longer one. [All 435 selected positive paths](receipts/nesting-paths.csv) use 1,071 edges at [707 source locations](receipts/nesting-nodes.csv), including consumers. Eight traversals use an edge through a helper.

| Root | Candidate pairs | With two readings | Remaining |
|---|---:|---:|---:|
| riemannHypothesis | 4,880,681 | 5,015 | 4,875,666 |
| riemannZeta_eq_zero_re | 4,880,681 | 5,015 | 4,875,666 |
| LFunction_ne_zero_of_half_lt_re | 4,880,680 | 5,014 | 4,875,666 |
| LFunction_eq_zero_re | 4,880,684 | 5,015 | 4,875,669 |
| LFunction_eq_zero_re_of_isPrimitive | 4,880,681 | 5,014 | 4,875,667 |

The roots share 4,880,680 pairs, so the table cannot be summed. A pair is keyed by consumer as well as by suppliers. Dropping the consumer gives 3,691,532 combinations of which 342,641 have a path. The frozen sample saw 4,914 combinations occurring at 11,390 pair addresses. Its 6,410 additional occurrences get no automatic reading credit. The [most frequent combination](receipts/nesting-frequent.csv) occurs 2,205 times and only three were in that sample. The expanded sample covers 4,950 distinct combinations.

[Review 22](address-guide.md) counted 196 selected declarations including 165 named project theorems and 119 consumers with pairs. The extension gives 197, 166 and 120 respectively, with 893 references including 32 at single-input sites. These 197 declarations and the 197 wider methods are different populations. Another archived inventory still has 807,740 dispositions including exclusions out of 8,197,645, leaving **7,389,905**. The two inventories overlap. Neither enumerates every operation within a proof or the routes through definitions.

## Consequences at the priority steps

* [G31 and J20](flags-twenty-five.md) now retain the actual projected maps. A dual subspace measures how much rank can be lost for a given number of discarded directions. Nested optimal spaces realize the vertices of the concave bound together. Keeping a separate budget for each word gives an exact optimum for freely assignable flags. Two Gaussian examples separate the bounds. Realizing arbitrary flags by arithmetic lattices is a stronger condition. No uniform gain on the actual period family has been established.
* [G13](depth-twenty-five.md) keeps one character across split probes. The refined divisor bounds the same length sum. At the actual Case I hosts, primes dividing the level that survive the exclusions are 3 modulo 4. An inverse competitor would require 1 modulo 4. A finite set of residue classes therefore separates candidates without the unrestricted inertia argument. The countertests in the broader setting still matter. In particular a single representative can overstate a depth. Equality of depth and deformation length is not claimed.
* The [earlier derivations](grid-guide.md) give **60 derived and 5 conditional operations**, **28 derived and 6 conditional compatibility arguments**. This leaves zero gaps at the immediate implications with named inputs allowed. Under independent derivation the gaps remain **5 and 6**, overlapping. G08 requires the foundational comparison, duality and arithmetic lengths. G13 needs the deformation and lifting inputs at the marked points. G14 needs the rank estimates, tower, Stickelberger and Lemma K inputs. G17 needs uniform progressions, moving fields, design and functional estimates. G31 needs the joint geometric, signed height, frame and compression inputs.
* [J09, J12 and J14](signed-junctions.md) need the row and endpoint, uniform obstruction estimates and all terms of the prime budget on one interval. [J16](design-twenty-four.md) needs uniform host and design inputs. [J18](grid-twenty-four.md) needs functional, integral and [volume](volume-twenty-four.md) estimates at the same point. J20 still needs quantitative geometric and compression data for the signed comparison.

## Historical counts and remaining work

| Rule for the 65 operations | Whole | Constituents | Trade-off | Missing a whole use |
|---|---:|---:|---:|---:|
| Fixed through 2019 | 30 | 33 | 2 | 35 |
| Fixed across dates | 32 | 31 | 2 | 33 |
| Add G16 and G35 | 33 | 31 | 1 | 32 |
| Add A16 at published scope | 34 | 30 | 1 | **31** |
| Also accept reconstructed A19 | 35 | 29 | 1 | 30 |

The supplemented gaps are **A01 A03 A06 A07 A08 A12 A14 A19 A20 A21 · G01 G02 G03 G04 G06 G08 G09 G13 G14 G15 G25 G31 G35 G49 G50 G51 · R02 R04 R06 R07 R08**. G07 remains withdrawn. G17 has a whole precedent at its recorded scope. Its stronger reconstruction remains open. All 65 have two broad addresses. Only 11 have two whole applications, leaving **54** without a second. Independent derivation remains unverified for all 65.

Among 34 checks, only J24 and J26 have whole precedents for the test, leaving **32** without one and **34** enclosing implications without one. Of 197 wider methods, 98 have provisional whole applications and 99 have constituent evidence alone. [Distinct source assignment](antecedents-eighteen.md#independent-assignment-check) can retain 178 graded rows including 89 whole, or 177 including 90 whole. The [wider target reconciliation](grid-guide.md) still has 180 without release anchors, including project methods, discovery records and alternatives. Later simplifications and [port-specific omissions](companions-twenty-four.md) require separate scope.

An independent mathematical inventory must split individual declarations into operations and compositions, assess the omitted 501,560 structurally nested pairs as well as the 4,374,110 others, and reconcile omissions and exclusions. Each candidate needs a verified earlier human application with the relevant hypotheses. Historical availability does not identify the source of an idea during discovery. The [prompt and decision record](protocol-twenty-three.md) remains incomplete. Preserve that distinction when transferring this procedure to other proofs.
