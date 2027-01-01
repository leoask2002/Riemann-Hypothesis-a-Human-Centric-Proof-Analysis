# What remains once the recorded dependency queue is empty?

**Every one of the 803,528 previously unassigned declarations now has a structural disposition.** All 807,670 individually recorded pairs also have one. This includes explicit reasons for excluding a candidate from the live proof. There are still **7,389,975 pairs** outside the two detailed registers. We do not know the total number of substantive mathematical operations. The full historical explanation of all five paths remains conjectural.

The [new historical evidence](receipts/source-pins.csv) includes one whole comparison at the recorded J24 test. [The 34 compatibility checks](receipts/source-junctions.csv) therefore have two tests with whole applications and 32 still lacking one. [A separate search across 197 wider methods](wider-sixteen.md) shows exactly how two additional applications change which sources can be assigned without reuse.

## What changes in the mathematical argument?

**G31 and J20.** [A weighted bound before projection](g31-sixteen.md) uses the sum of orbit masses in the source instead of a maximum over them. It bounds the aggregate period charge by a factor of order $x^{-8}$ times $m n_T b$ on the chosen family. At primes with share at least $x^{-8}$, the lower test on the lattice then suffices for this contribution. At smaller positive shares a single product and separate rank tests on individual slots suffice under the stated rationality hypotheses. At zero share the bound allows no exceptional rank at positive gain. The construction still needs the common witnesses, the unserved and level estimates, heights and frame. This is a sufficient replacement for part of the signed comparison, with no change to its other costs.

**G13, G14 and J14.** [A common Gaussian prime](odd-sixteen.md) permits one integer per host and positive weight on the large dyadic range of Case V. It is chosen before the coefficient primes. The prime congruence forces the square norm to act trivially for the entire host family. The orientation at the coefficient prime and separation at the other places distinguish characters even if residual traces alone do not. The two embeddings and length normalization cost a factor of four. This uses the original deformation, automorphy, rigidity, counting and local inputs. The remaining small-conductor estimates, other terms on one interval and unrestricted G13 construction remain open. Keep the [earlier failed comparison at 73](trace-cost.md) and [the separate Case I argument](budget-fifteen.md).

**G08, J09 and J12.** [The trace support calculation](row-inputs.md) still requires the same normalized local and global row, simultaneous finite lengths and the uniform weighted estimate. **G17, J16 and J18** still need [arithmetic selection](prime-next.md), admissibility at the native host and control of sections and evaluation on the same grid. None of the five operations or six joint uses is marked newly reconstructed.

## Historical scope and remaining gaps

| Register | Comparable evidence | Still missing |
|---|---|---|
| Fixed 65 through 2019 | 30 whole, 33 constituents, two trade-offs | 35 whole uses |
| Fixed 65, all fixed dates | 32 whole, 31 constituents, two trade-offs | 33 whole uses |
| With G16 and G35 additions | 33 whole, 31 constituents, one trade-off | 32 whole uses |
| Wider 197 | 98 provisional whole, 99 constituent | 99 provisional whole gaps. Under the separate distinct-address test 23 rows must take ungraded leads. |
| Compatibility 34 | 28 local reconstructions. J24 and J26 have whole comparisons at the stated tests. | Six local and 32 historical gaps. No independently derived pair certified. |
| Five paths | 60 of the 65 recorded reconstructions. All five structural closures. | Independent segmentation of all arguments and alternative proofs, and a source audit at that granularity. |

All 65 have broad comparisons. Retain the [122 fixed placements](history.md) with two failed comparisons and [the supplemental register](second-uses.csv) with two broad addresses for 65, two whole ones for 11. The earlier distinct-address test allows at most 49 simultaneous broad pairs. Distinct passages do not establish independent derivations. Keep the withdrawn G07 in the raw count of 297 IDs. Edition 16 is unchanged.

The [source checker](source-pins.py) verifies locations for eleven graded applications. The comparisons below explain the grades.

* [The character transfers](transfers-sixteen-uses.csv) add one whole use and four constituents. In [Murata’s notes](transfers-sixteen.md), induction preserves the zeros of Dirichlet functions away from the imaginary axis at regular points. The principal pole is treated separately. The strict factor inequality and the pullback of a principal character are implicit. This source also occurs at J26. If the test required the source to prove the primitive hypothesis as well, it would fail. The separate stricter register for full enclosing implications remains at zero of 34. The new calculation of orders on the exceptional axis is a deduction in this audit only.
* [Flat intersection](g31-sixteen-uses.csv) and [the unramified character argument](odd-sixteen-uses.csv) are constituents. Neither supplies the whole priority operation.
* [Two translations](copy-sixteen-uses.csv) support part of the [newly located copying operation](copy-sixteen.md). [Two tutorial applications](wider-sixteen-uses.csv) support S05 and S06. Neither pair establishes independent origins.

## How the last 361 individually recorded pairs were reviewed

[The structural register](receipts/source-roles.csv) gives both archive and environment locations and the exact witnesses. A link runs from a consumer to its prerequisite in the compiled table. A stored arm is a list of successive node IDs and reference flags starting at one named endpoint. Flags 1, 2 and 3 mean signature, body and both. Only nodes without their own declaration record can be internal vertices. The central link is $c\to p$. The prefix experiment in [the previous review](environment.md) nominated candidates. A name prefix alone never supplies either arm.

| Role | Pairs | Previously pending declarations | Meaning |
|---|---:|---:|---|
| Direct | 69 | 67 | The two endpoints have a compiled reference. |
| Mediated | 160 | 150 | A path through helpers reaches the input. |
| Shared input | 71 | 71 | Both reach the same input. This need not be a use of its named producer. |
| Unreferenced simplifier helper | 41 | 37 | A helper records the proposed lemma. No incoming project link reaches the helper. |
| Other proof body | 20 | 20 | The archived source mentions the input. That exact link is absent in the retained copy. |
| **Total** | **361** | **345** | Each producer counts at most once toward the declaration total. |

[Reach matters](receipts/source-totals.csv). Only 63 direct and one mediated row have both endpoint nodes in the kernel inventory. Even joint presence cannot identify a particular term. The [61 exclusions](receipts/source-exclusions.csv) remain available. For example [the matrix proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/CompanionTheory/RealGroups/GeneralUnitaryRepresentations/ArchimedeanJacquetSegments/ComapTwKer.lean#L161-L166) explicitly offers the injectivity rule to simplification, but its generated helper has no incoming reference in this project projection. Do not infer how many times a rewrite fired.

### Two locations for one name

See the [import order](https://github.com/leanprover/lean4/blob/819816b2e0a3bf405af45ae5c7af2491d8f5bee6/src/Lean/Environment.lean#L2199-L2229), [duplicate check](https://github.com/leanprover/lean4/blob/819816b2e0a3bf405af45ae5c7af2491d8f5bee6/src/Lean/Environment.lean#L2260-L2277), [insertion](https://github.com/leanprover/lean4/blob/819816b2e0a3bf405af45ae5c7af2491d8f5bee6/src/Lean/Environment.lean#L2332-L2344), [published pointer check](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/tools/routeb/DupRanges.lean#L31-L62) and [analysis](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/docs/method.md#L16-L31).

[The source traversal](source-order.py) compares each Lean file to its pinned git blob and replays the ordinary project import lines in depth-first postorder. It covers all 175,187 project modules and 753,569 project import occurrences, omitting external dependencies. Lean inserts a later compatible theorem while keeping the first module index. It checks the statement and related declaration data, and proof bodies can differ. The selected files here come from the published compiled ranges. Import order is an independent check on the proposed pairs of files. It cannot by itself select the body among unexamined copies.

For [all 63 different files](receipts/order-copies.csv) the archived location precedes the retained one. Reversing each list of imports still respects dependencies but flips 23 comparisons. In 21 cases a slice starting at the archived line with the retained span length has identical text. Two of the twenty excluded pairs, 489908 → 489909 and 1022192 → 1022193, are particularly informative. Identical text resolves to a private theorem in another file. The actual environment references, written consumer first, are 722212 → 1000589 and 2177 → 1045307. Another [proof of the coordinate algebra result](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/UnitaryCoordinateAlgebraDense.lean#L79-L86) delegates to a single theorem where the [archived copy](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ClozelCohomology/ContinuousEntryPairings/UnitaryCoordinateAlgebraDense.lean#L72-L108) calls five individual inputs.

[Five more location conflicts](copy-sixteen.md) concern generated statements. One additional reassociation was resolved in [the preceding review](location.md). This accounts for all 69 location exceptions. A search for printed theorem names alone misses the generated instances.

### Denominator check

[Rejoin the initial register](source-roles.py). Its 41,865 single-constant proofs, 12 endpoints and 13 bounded common readings precede the queue of 761,638. The [resulting partition](receipts/source-scopes.csv) totals 803,528. For pairs, the 806,998 successors and 2,345 explicit records overlap in 1,673. Deduplication gives 807,670. The [total check](source-totals.py) reconciles membership in both directions. All 361 outstanding entries have a disposition, including the 61 exclusions. This is a claim about the recorded queues. Reconstructing the remaining 7,389,975 of 8,197,645 pairs requires individual data. The original pair table and raw expression export remain unavailable here. The [earlier counterexamples](environment.md#two-optimal-counterexamples-to-identification-by-summary) rule out identifying them from summary totals alone.

## Replay

Start with the [compiled environment replay](environment.md#replay), retaining the working variables, the pinned git checkout and all earlier results. The first script requires the complete source tree at the pinned commit. The [independent checker](source-verify.py) expands the relevant subgraph separately. It also tests the private names, source occurrences, flags and five generated locations. The source hash check needs network access for historical files absent from the cache.

~~~bash
set -eu
lean="$work/lean"
inv="$out"
pack="$work/origin"
python -B "$p/source-order.py" "$lean" "$pack"
for f in transfer roles verify
do
  python -B "$p/source-$f.py" "$lean" "$inv" "$envout" "$pack"
done
python -B "$p/source-levels.py" "$pack"
python -B "$p/source-frontier.py" "$pack"
python -B "$p/source-totals.py" "$envout" "$pack"
python -B "$p/g31-sixteen.py"
python -B "$p/odd-sixteen.py"
for f in "$pack"/*.csv
do
  cmp "$f" "$p/receipts/$(basename "$f")"
done
python -B "$p/source-pins.py" "$lean" "$work/environment-sources"
~~~

Compare the CSV files byte for byte and the Parquet tables by multiset in both directions. All 19 outputs agreed over two runs. [The source index](receipts/source-files.csv) covers the 279 files from the last structural queue. [Passage hashes](receipts/source-pins.csv) refer to the notes and historical placements. These and the finite checks do not certify a fresh Lean build.

For the data files, use `all-declarations.parquet` for the full initial denominator. The field `source_scope` in `queue.parquet` supersedes earlier scope fields on the smaller queue. The field `phase` in `credits.parquet` records a review outcome, including exclusions. Use `order.parquet` for project module order. All files in this stage use archive IDs for producer and consumer. Graph node IDs in the arms and transfer tables belong to the environment.
