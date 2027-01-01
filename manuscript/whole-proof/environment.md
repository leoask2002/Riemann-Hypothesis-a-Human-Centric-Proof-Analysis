# What can a matching proof inventory establish?

**Two earlier works use the exterior zero exclusion required at J26.** One classifies the zeros of ξ and the other assigns the residues in a prime-counting formula. The latter has transcription errors, so the exact passage doing the work matters. The [first comparison](end-combined.md) and [second comparison](j26-second.md) distinguish the use from the proof of the larger theorem. Neither source supplies the all-character hypothesis. Whether the two derivations are historically independent is unverified.

The five-path historical thesis remains conjectural. This review also tests what can be learned about attribution from the archived graph. Two synthetic graphs agree on every published declaration mask, distance, next consumer, body-reach flag, cut flag and explicit pair, yet they disagree on **52 pairs and 460,548 pair-or-label entries**. The test below gives the minimum changes to one plausible reconstruction. Neither synthetic graph is used as historical evidence.

## Which arithmetic deductions survive?

**G31 and J20.** [Pay for the period only at places that retain gain](cost-fifteen.md). On the chosen moving family take the positive part after summing the local gains and subtracting the shift. A second period test on the full ramified lattice protects the other places. The local share times the remaining gain bounds the defect away from the level, up to the rank ratio. The resulting coefficient retained at each place is at least $1-O(x^{-\varepsilon})$. Keep the level contribution and use the smaller of this estimate and [the earlier absolute cost](period-next.md). The proof checks the four height inputs before projection, the rank inequality, and the limiting argument for the real shifts. Recovering only a fraction of the gain may still overspend the available margin. The construction of the common witnesses and the whole historical precedent are open.

**G13, G14 and J14.** [Disjointness across characters](budget-fifteen.md) changes the conditional Case I upper bound. With $Y=N(e+1)$ the factor multiplying $Y^A e$ can be taken of order $a+1$ in place of $2^a$. Only the exponent and thresholds precede the host. Two auxiliary primes chosen later have norms acting trivially on the same quotient. Distinct characters have disjoint residual traces as functions, including when the coefficient prime divides the host level. Each available classifier slot can be charged just once at that prime. The stronger sorted bound chooses one linear combination of tests after enlarging the residue field. This addition uses properties inside the proof of the one-character estimate. It cannot be inferred just from its conclusion. The earlier [failure at 73](trace-cost.md) still applies to the weaker data. The argument retains the automorphy, counting, rigidity and local algebra inputs. It bypasses part of the original cost at this consumer and leaves the general G13 assertion and the other J14 cases open.

**G08, J09, J12 and G17, J16, J18.** The [trace support test](row-inputs.md) and [fixed-power selection](prime-next.md) remain conditional. Outstanding are simultaneous normalized local data, signed and uniform length control, the upstream arithmetic estimates and the same geometric grid and period comparison. Neither a source label nor an alternative proof of a different statement closes these obligations.

**An additional in-body operation.** At G24 the continuation proof uses weak analytic tests to produce a uniform polynomial growth bound. [A smaller sufficient test family](location.md#a-smaller-test-family-for-g24) uses weighted sums of sampled values with a positive-measure set of signs, separately for each sample sequence. A fixed countable list of linear functionals can fail. The argument applies at the stated generality of the uniform bound. It supplies no common continuation theorem on its own.

## Historical denominators

| Register | Evidence now available | Work outstanding |
|---|---|---|
| Fixed 65 through 2019 | 30 comparable whole applications, 33 constituents, 2 trade-offs | 35 without a whole match |
| Fixed 65, all dates | 32 whole, 31 constituents, 2 trade-offs | 33 without a whole match |
| Separate G16 and G35 additions | 33 whole, 31 constituents, 1 trade-off | 32 without a whole match |
| [Wider 197](wider-audit.md) | 98 provisional whole and 99 constituent | Dates, scope and independent uses. Only 166 graded addresses fit under the separate no-reuse constraint. |
| [Compatibility 34](receipts/env-junctions.csv) | 28 locally derived, six open. Two whole applications for **one** stated test, J26 exterior exclusion. | 33 without a whole placement under this test. No independent two-source derivation certified. |
| Full paths | Five structural closures, 60 of 65 recorded reconstructions | Independent segmentation of complete proofs and substitutions, including omitted compositions. The total number of substantive units is unknown. |

All 65 have a broad historical comparison. Keep [the 122 original placements](history.md), including two failed ones, distinct from the [supplemental pairs](second-uses.csv) for 65 broad and 11 whole comparisons. Only 49 broad pairs can coexist under the earlier address test. The 297 IDs include withdrawn G07. [All 68 original compatibility leads](receipts/junction-review.csv) remain intact. We use their pre-existing target test for J26, exclusion of exterior zeros with the exact exceptions. A separate stricter test requiring the complete enclosing implication, including specialization from every character, still has **zero certifications**. The two historical J26 uses count as one covered test, with no retroactive change to Edition 16.

[The ten additional comparisons](receipts/environment-pins.csv) consist of two W and eight C at their stated scopes.

* [Eberl and the character transfers](end-combined-uses.csv) and [Murata](j26-second-uses.csv) give two W at J26 and three C at J24–25. Keep the Karatsuba reconstruction's conjugation error and the Jesacher near miss. Attribution to a transcription does not establish an original publication date.
* [The rank-four comparison](budget-fifteen-uses.csv) is a constituent at `diagAll` in the sibling branch. The check follows the imported functional choice into 1336198 and then the use of that declaration by 1336213. The use of a related argument in the new Case I deduction earns no retrospective credit.
* [Two adjugate transports and one uniform boundedness application](location-uses.csv) are constituents. [The cutoff comparison](cutoff-uses.csv) is confined to the newly introduced optimization. Its target and consumer spans refer to files in this revision. None is a whole historical match for the five priority operations.

## The compiled environment versus the five proof paths

[Shore v0.2.1](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1) also supplies a compiled-environment declaration file. Its [construction](https://github.com/james-shore/rh-proof-dependencies/blob/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/tools/decl_edges.py) keeps shared helpers separate. [Ingestion](environment-edges.py) verified 20,372,294 distinct labelled references on 14,077,093 ordered pairs, including 10,588,640 declaration-to-declaration pairs, among 1,063,284 declaration rows and 527,168 other nodes appearing in the links. This projection omits block and literal edges. It can include references from commands unused on any of the five paths.

**Location comes first.** [The 69 exceptions](receipts/environment-locations.csv) include 63 exact names in different files, five generated names on unlocated constant nodes and one reassociation command that groups two different names. [The adjugate example](location.md) shows the same proposition with two proof bodies and three applications across two actual consumers. A name-only match is retained only as a sensitivity experiment. The one resolved command has a matching raw name, file, source line and direct consumer.

[Three computations](environment-map.py) follow references from all five exports. The latter two deliberately allow shared auxiliary names to lead into source commands that need not themselves be used. This tests one possible cause of discrepancies. The 69 alternative locations are included in the diagnostic matching only.

| Treatment of shared nodes | All reached nodes | Reached declarations | Matching old export masks out of 807,003 | Matching successors out of 806,998 |
|---|---:|---:|---:|---:|
| Separate | 1,196,862 | 804,912 | 804,877 | 781,716 |
| Assign the 391,299 known shared helpers to their source labels | 809,553 | 806,853 | 806,819 | 806,587 |
| Also try 135,512 unverified dotted-prefix assignments | 807,203 | 807,007 | 806,973 | 806,963 |

[The results](receipts/environment-summary.json) have a useful control. With separate helpers the 1,196,378 projected kernel nodes all agree in mask, but 484 additional nodes become reachable. A merged declaration can expose references of other folded members. Treating its entire closure as the precise mathematical argument would be unsafe.

### Why the nine-pair difference understates the disagreement

Induce the prefix experiment on the **fixed** 807,003 old IDs, remove self pairs and combine flags. This counts 8,197,654 pairs. Do not confuse this restriction with the set reached by a new traversal. The table misses [20 recorded successors](receipts/environment-missing.csv) and has [seven further inconsistencies](receipts/environment-rejections.csv).

[The comparison](environment-compare.py) writes p for prerequisite and c for consumer. Every old reference requires the mask of c to be contained in that of p and $d(p)\le d(c)+1$. At equality the stored next consumer of p must be visited no later than c. The [original traversal](../../backwards-audit/audit_graph.py) fixes queue order by the five ordered roots and increasing input ID within each consumer. Inductively each next breadth layer is ordered by parent queue position then by child ID. Thus even the tie test is determined by the archived forest. A retained edge also propagates cut survival, and a body occurrence propagates body reachability.

* Two candidates shorten the old distance. For example 147103 has distance 14 and proposed consumer 679976 has distance 12. One more, 1036402 → 1036606, would win a breadth-first tie against the stored consumer 984594. All three are body-only links involving tentative source matches.
* Four labels are both type and body where the archive explicitly says body only. At G49 and G50 the named consumer alone gives the archived label. Assigning shared helpers to the consumer introduces additional signature occurrences. Keep all four conflicts visible.
* The counts for type only, body only and both are **638,608 / 3,832,737 / 3,726,309**. The archived counts are **629,782 / 4,063,022 / 3,504,841**. Matching total counts cannot recover the kind of use.

### Two optimal counterexamples to identification by summary

[The test](env-models.py) concerns only graphs on the archived union satisfying the listed summaries, without imposing archive byte identity, source semantics, or realizability by a proof assistant. It treats an ordered pair with its single mask as one labelled record.

1. At least 20 absent pairs must be added. Since the candidate has nine extra pairs, at least 29 must leave. For labels, the candidate has a surplus of 8,826 type-only and 221,468 joint records. The three impossible body-only links also have to go. At least **230,297 candidate records** must be absent and **230,288 records** added, counting a relabel as one of each.
2. Delete the three impossible links, supply the 20 required ones and restore the four explicit masks. All export masks, distances, first parents and cut flags now agree. The body cone misses 24 IDs. Promote eligible type-only edges into those nodes temporarily. A breadth-first witness retains 16 promotions. Every promotion has its prerequisite inside the old body cone. No body edge leads out of it.
3. Mark required spanning paths for the five masks, the ordered forest, the body and the cut, and protect all explicit records. Delete 26 additional unneeded type-only links. In total switch 8,800 remaining original type-only labels to body only, including the 16, and switch 221,464 other joint labels to body only. None of the latter changes body reachability. The original source search uses either all references or body references, with no traversal on signatures alone.
4. Choose from opposite ends of the candidate lists and [check both graphs](receipts/synthetic-checks.json) again. Both reach the lower bounds. They disagree on [52 unlabelled pairs](receipts/synthetic-pair-differences.csv) and 460,548 entries including label changes. Even fixing every other choice gives at least $16^{221464}$ feasible label choices. Partition 16 times 221,464 of the 3,726,302 eligible joint labels into groups of 16 and switch one per group.

These examples refute identification from the specified summaries alone. No synthetic pair is credited. The archived graph and raw expression export remain unavailable here.

## Progress on the structural queues

[The ledger](environment-ledger.py) records a structural role only for pairs already present in the archive. It uses the full environment or exact raw constant references for corroboration, independently of the two trial graphs. A shared-helper attribution explicitly says **which helper was used**. It does not certify use of the named command that generated it.

| New evidence | Declarations | Pairs |
|---|---:|---:|
| [Ambient declaration references in matching files](receipts/env-ambient.csv) | 1,282 | 1,305 |
| [Raw shared-helper attribution](receipts/env-raw.csv) | 2,899 | 3,116 |
| [Nested reassociation with an exact source match](receipts/env-locations-by-role.csv) | 1 | 1 |
| [Four previously uncredited explicit pairs](receipts/env-explicit.csv) | 0 | 4 |
| Total added | **4,182** | **4,426** |

The declaration queue falls from 4,527 to **345 of 803,528**. Of the 806,998 successors plus 672 further explicit pairs, 807,309 now have a structural role. All 2,345 explicitly tagged pairs are covered at that scope. [The remaining 361 known pairs](receipts/env-pending.csv) comprise 258 inferred prefix assignments, 91 disputed locations and 12 mixed references. Respectively 244, 89 and 12 of their producers are pending declarations. Another **7,389,975** pairs have no individual record in these two archived registers. Together this leaves **7,390,336 of 8,197,645** pairs structurally pending. [Earlier evidence and counts](receipts/environment-cases.csv) remain inspectable.

## Replay

Run [the cover replay](cover.md#replay) first and keep its variables and source checkouts. Use the same Linux dependencies with assertions enabled. The pinned file comes from the same Shore release. The source checker needs network access for uncached historical files.

~~~bash
set -eu
envout="$work/environment"
curl -fLsS -o "$work/decl_edges.csv.gz" https://github.com/james-shore/rh-proof-dependencies/releases/download/v0.2.1/decl_edges.csv.gz
python -B "$p/environment-edges.py" "$work" "$envout"
python -B "$p/environment-map.py" "$out" "$cov" "$envout"
python -B "$p/environment-compare.py" "$out" "$cov" "$envout"
python -B "$p/env-models.py" "$out" "$envout"
python -B "$p/environment-ledger.py" "$out" "$cov" "$envout"
python -B "$p/environment-review.py" "$work" "$envout"
for f in "$envout"/*.csv "$envout"/*.json
do
  cmp "$f" "$p/receipts/$(basename "$f")"
done
python -B "$p/environment-pins.py" "$work/lean" "$work/environment-sources"
for f in cost-fifteen budget-fifteen location
do
  python -B "$p/$f.py"
done
~~~

Both runs agreed on all 22 graph outputs, with bidirectional multiset comparison for Parquet and byte comparison otherwise. The [source receipt](receipts/environment-pins.csv) records 209 note and range pairs, 174 distinct ranges and 101 file hashes. A hash checks the text addressed. The mathematical review and finite tests do not certify a new Lean build. Join env-nodes and env-join by id. In env-links, c points to p in environment IDs. In env-tests, consumer and producer are archival IDs. In witnesses they are archival IDs while c and p are raw kernel IDs. Keep the three spaces distinct. Use queue.env_scope and credits.phase for the current structural work.
