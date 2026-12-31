# Which lattice estimate reaches the zero test?

**The main result is conditional.** At G31 the scalar comparison can test one weighted sum of defects in minors of the actual period maps. It can use the discarded ranks of the original frame before bounding them, eliminating a logarithmic loss. At G17 the zero test needs an integrated bound on selected scales. These reductions narrow the mathematical task. They supply neither a historical application of the full combination nor a construction of all its arithmetic inputs. The universal reconstruction thesis remains conjectural.

## Follow one estimate

1. [What has to be integral?](lattice-live.md) Keep the actual maps, frames and places. For each minor size sum the local orders with their norm weights, then take the maximum deficit over sizes. Independent local maxima would overcharge the bound. With the original unrounded period estimate a ceiling eliminates the old rounding charge even over the original field. With just the rounded estimate this argument fails. A rank-two example has determinant one and unitary archimedean map while its finite deficit grows without bound.
2. [How much rank can be lost?](lattice-later.md) Integrate the actual discarded fractions across slope thresholds and center both trace inequalities. The resulting bound has no logarithmic loss in the width. Using the full frame can also charge the lost dimension linearly. The two later Sernau presentations pass through a determinant of one independent family instead. They share ancestry and postdate the pinned source.
3. [What happens before the scalar simplification?](before-scalar.md) Keep the arithmetic errors separate at the call which still has the eleven hypotheses. Bound only what reaches the signed error. The stronger estimate requires the original upstream inputs.
4. [How often is the estimate needed?](window-cost.md) At fixed character and zero line use the signed upper caps at selected translates, lift by $y\log y$ and form their lower convex hull. This gives the exact largest necessary integral in the relaxed class. The cost of one missed interval is cubic in its length with an explicit scale weight. The source already displays the intermediate $21/8$ scalar loss. A saturating example explains why a better worst exponent needs additional inputs.

### Six references and one arithmetic call

[G31's named package](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) has eleven conditions. The [six raw incoming references](receipts/g31-entries.csv) are present from each of the five conclusions.

| Caller | Role in the composition |
|---|---|
| [ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L114) and [CoreAtH](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreAtH.lean#L29-L41) | Include the package in the predicates. A reference in the value of a definition can express a requirement. |
| [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L290-L296) | Supplies the eleven components on the chosen data. |
| [tiedCore_of_chainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelGmLeOnFamilyScales.lean#L13-L26) | Identifies the finite set and transfers the package into the core witness. |
| [core_gm](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L30-L62) | Extracts the package and calls the arithmetic estimate at the selected preimage. |
| [ch_top](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37-L72) | Rewrites the gap, opens all eleven components at line 53, applies the word bound at 54 and the scalar error comparison at 55. |

The [five compiled calls](receipts/g31-calls.csv) each give the only entrance to the indicated prerequisite from every export. [The main-term identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L11-L35), [the word estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L175-L197) and [the scalar cap](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L613-L672) enter ch_top. That theorem enters core_gm, which enters [the window comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L17-L25). Removing just the first predicate's reference to the package preserves access through five other references. Those five cannot be counted as independent proofs of the required estimate.

## What a single deleted reference can show

Use the five exports in [Main](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean#L4-L12) in order, with bits 1, 2, 4, 8 and 16. Start from the [pinned reference graph](paths.py) including imports. Its 1,484,733 constants carry 160,315,873 typed references and 51,626 directed steps within mutual blocks, yielding 116,977,952 ordered pairs. An experiment removes the type and value references for one named consumer and prerequisite together. On the full graph the analogous test removes all external reference flags of one ordered pair. A step generated by common block membership is retained.

**Proof of the test.** Every block is strongly connected by construction. The number of strongly connected components is exactly the number of distinct block identifiers, 1,468,415, so the graph of blocks is acyclic. A reachable prerequisite block remains accessible after the removal if it contains the root, or if it has another incoming pair from a reachable external block. That other sender has a path avoiding the removed pair since leaving and returning to the prerequisite block would be a cycle. Conversely every route into a non-root block must use an incoming pair. Thus one external pair disconnects the block exactly when it was the sole reachable entrance. An internal deletion of reference flags preserves the block steps. Every predicted loss was also checked against the saved predecessor at that export.

[Across the full graph](receipts/entrances.json), **835,762** ordered pairs are sole entrances from every root reaching the input. Another [15](receipts/all-partial.csv) disconnect it from a proper subset. The corresponding within-project counts are 739,357 and 11. Among the 776,886 direct named pairs in the old successor forest, 425,087 are sole entrances, 351,797 have alternatives throughout and [two](receipts/partial.csv) lose only some roots. The separate calls to rhOfAll and allChi are visible in [the final wrappers](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Supplements/Kernels/MainTheorems.lean#L7-L16). The remaining 30,112 archived successors lack a direct named pair in this projection. Neither a lost route nor a surviving alternate route establishes mathematical necessity, logical redundancy or successful recompilation.

[Actual traversals after deleting each priority reference](receipts/entrance-cuts.csv) confirm all 25 predictions. Each column counts lost raw constants per export. These counts differ from the [earlier removal of whole anchor sets](host.md).

| Reference by archived IDs | 1 | 2 | 4 | 8 | 16 |
|---|---:|---:|---:|---:|---:|
| G31 · 936646 → 904346 | 0 | 0 | 0 | 0 | 0 |
| G08 · 673387 → 673388 | 135 | 135 | 135 | 135 | 135 |
| G13 · 500262 → 500574 | 15 | 15 | 15 | 15 | 15 |
| G14 · 482731 → 482677 | 15 | 15 | 15 | 15 | 15 |
| G17 · 552922 → 514617 | 1,716 | 1,716 | 1,716 | 1,716 | 1,716 |

### Two omissions a shortest-path list can hide

* **A different consumer.** Of 426,125 all-root sole entrances with two old named endpoints, [1,038](receipts/other-ids.csv) use a different consumer from the stored successor. The old selected pair has shared evidence only in 1,002 cases, generated evidence in three and unresolved evidence in 33. Just 64 of these actual consumers are one step nearer by old distance. For instance [KQuad](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/KernelLattices/BaseEx.lean#L21-L21) is the degree-two predicate at old distance 22. Its sole named entrance is the type of [kQuad](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/KernelLattices/KernelLocalFactors/BaseEx.lean#L198-L198) at distance 36. The old successor 799639 has shared evidence. The table includes four more partial losses outside the forest. Absence from a one-successor list does not imply absence from the full old edge file, which is unavailable.
* **A missing named owner.** The [2,180 older records](receipts/exits.csv) without a named match have 901 last unmatched nodes before a named successor. At 823 exits there are [1,658 shared auxiliary references](receipts/boundary-refs.csv), covering chains of 2,054 old nodes. Another 30 folded exits account for 30 nodes. The last 48 exits have a file and name mismatch and account for 96 nodes. Across all 69 name mismatches [55 short names occur elsewhere](receipts/name-hits.csv). No name-only merges were made. [stdSum_inj](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/CompanionTheory/RealGroups/GeneralUnitaryRepresentations/ArchimedeanJacquetSegments/ComapTwKer.lean#L161-L166) occurs in the simplifier list for one_std. The latter's only raw project prerequisite is GlobalTheory.SmGL.stdSum. Source mention, actual compiled reference and old ownership must remain distinct. All 2,177 of these records pending at entry stay pending.

### The 34 compatibility checks

[Full table](receipts/junction-summary.csv) · [All 109 positions](receipts/junction-entrances.csv) · [Targets and consumers](receipts/crosswalk.csv) · [The 68 historical comparisons](receipts/junction-review.csv)

The two inventories together contain 109 check–declaration memberships on 79 declarations. One membership is the export itself. Of the 108 remaining occurrences, 97 have sole entrances. Deduplicating gives 68 of 78. For J09, J12, J14, J16, J18 and J20 the respective figures are **5/6, 2/3, 6/7, 7/7, 7/7 and 11/11**. The recurring OneCharU_s link accounts for one alternative each at J09 and J14. VVle accounts for the other at J12. These are properties of the selected references. They leave the six combined mathematical reconstructions open.

### Two structural queues

| Population | Previously scoped | Newly scoped | Pending |
|---|---:|---:|---:|
| 803,528 initially unassigned declarations | 65,009 | 380,205 | **358,314** |
| 8,197,645 archived pairs | 505,290 | 111,029 | **7,581,326** |

The [new declaration assignments](receipts/lattice-review.json) consist of [six scalar readings](receipts/terminal-uses.csv), 379,162 sole entrances at a stored successor and 1,037 more at a different consumer, in that order without duplicates. All six readings already had a structural pair assignment. The only new pair assignments are previously uncredited sole entrances with **confirmed archive membership** at the stored successor. We retain 161,238 direct named successor pairs without a pair assignment. One structural property per declaration does not review its mathematics, all its users or its place in a larger composition.

## The historical question

[Four applied arithmetic comparisons](lattice-uses.csv) · [Source readings and failures](lattice-history.md) · [Four analytic comparisons](mesh-uses.csv) · [Signed trapezoid check](mesh-history.md)

All eight are constituents. Doyle's height selection keeps the ideal norm and archimedean cost on the same pair. Harrison's logarithmic inequality corresponds to the opposite direction for the curvature cost needed here. The two Platt comparisons share research context. An upper error bound for a smooth quadrature rule alone cannot be applied across prime-power corners. The new reductions, later proofs and examples receive no earlier-source credit.

The fixed 65 have zero unmatched rows at the broad level. Through 2019 the counts are 30 whole, 33 constituent only and two trade-offs, leaving **35 without a whole use**. Across fixed dates they are 32, 31 and two, leaving **33**. With the supplemental [second-use search](second-uses.csv) all 65 have two broad addresses and only 11 have two whole addresses. Under a distinct-address constraint across operations, the previous search reported at most 49 broad pairs. Independence remains uncertified. The wider 197 retain 98 provisional whole and 99 constituent classifications. The proposed C16 change remains separate. All 34 joint uses still need certification. Local derivations stand at 60/65 and 28/34. [The five open operations and their shared inputs](host.md) still require uniform arithmetic estimates. The number of substantive operations in the full paths is unknown. A comparison of methods alone cannot establish who supplied an idea during the actual discovery process.

## Replay

Follow [the preceding replay](host.md) first, retaining its shell variables. Use the pinned original and later source trees, and leave Python assertions enabled. Run from the same checkout.

~~~sh
set -eu
lat="$work/lattice"
python -B "$p/entrances.py" "$work" "$out" "$new" "$host" "$lat"
python -B "$p/lattice-review.py" "$work" "$out" "$new" "$host" "$lat" "$work/lean/src"
for f in entrances.json entrance-cuts.csv partial.csv all-partial.csv other-ids.csv exits.csv name-hits.csv boundary-refs.csv junction-entrances.csv junction-summary.csv g31-entries.csv g31-calls.csv terminal-uses.csv lattice-review.json
do
  cmp "$lat/$f" "$p/receipts/$f"
done
python -B "$p/lattice-pins.py" "$work/lean" "$later" "$work/lattice-sources"
for f in lattice-live lattice-later window-cost before-scalar
do
  python -B "$p/$f.py"
done
~~~

In all-cuts.parquet and entrances.parquet, p is the raw input ID and c its consumer. A bit of lost_mask denotes a loss at that export. The latter file includes concrete alternate entrances for the union. Join p and c to the initial paths and constants tables by id. The file other-names.csv gives the expanded 1,042-row table. In unowned.parquet, topid is the exit and dist is the number of old steps to it. The updated declaration field is lattice_scope in queue.parquet. Credits are disjoint in credits.parquet. Two runs agreed byte for byte on all fifteen CSV and JSON outputs and row for row in both directions on five Parquet tables. The [range hashes](receipts/lattice-pins.csv) verify the cited bytes. These tests do not construct a new Lean proof or replace an independent source audit.
