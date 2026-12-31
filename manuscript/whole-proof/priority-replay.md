# How to check a recorded connection

The [priority review](priority.md) uses the [pinned five-path inventory](reproduce.md). The supplementary graph keeps project constants and direct type and body references only. It omits imports, self references and implicit block steps. This graph has 14,180,138 distinct ordered pairs. Its five-root union has 1,265,264 project constants, 4,920 fewer than the project portion of the full traversal. All results below concern this particular test unless explicitly stated.

## Reproduce

After the [base commands](reproduce.md), retain the same shell variables and environment. The source and arithmetic checks can also be run separately. The matrix checks use only the Python standard library.

~~~sh
set -eu
git init -q "$work/shore"
git -C "$work/shore" fetch --depth 1 https://github.com/james-shore/rh-proof-dependencies.git 70fbb2fc21fed8de3c02d9f6df0b6067bf22e879
git -C "$work/shore" checkout --detach FETCH_HEAD
extra="$work/priority"
python -B "$p/connections.py" "$work" "$out" "$extra"
python -B "$p/diagnostics.py" "$work" "$out" "$extra"
for f in connections.csv connections.json owners.csv legs.json leg-nodes.csv leg-flags.csv priorities.csv cuts.csv diagnostics.json
do
  cmp "$extra/$f" "$p/receipts/$f"
done
for f in g13 g31-history g31-smith-independent g31-pairs
do
  python -B "$p/$f.py" > "$extra/$f.txt"
  cmp "$extra/$f.txt" "$p/receipts/$f.txt"
done
python -B "$p/priority-pins.py" "$work/lean"
python -B "$p/g31-history.py" --check-pins
~~~

The last two commands read pinned text from raw GitHub. The [source table](receipts/priority-pins.csv) records full file digests and the digest of each specified line interval with LF separators and no added final LF. The checker reads RH files from the local pinned checkout. The three prior manuscript links use files unchanged from the base commit. The two graph programs hash inputs, use separate reference queries and check every reported step. Two runs gave identical CSV and JSON output and no row differences in either direction for the Parquet files. The supplementary method and historical tests were run locally. The repository workflow has a smaller remit.

## Units and direction

The original list has 224 anchor occurrences and 157 distinct named constants. Take the Cartesian product of distinct left and right anchors within each entry. The 65 operation IDs yield 86 pairs. The 34 compatibility IDs yield 45 pairs. G07 adds one forwarding pair. These are 132 pair tests on 100 labels, run with and without type references. They do not count the 197 wider candidates. They do not convert a pair of annotations into a new operation.

Start at a prerequisite and traverse toward users. Report equality first, then forward reachability, reverse reachability and finally convergence. For convergence minimize the sum of distances, then the maximum distance. Preserve every tied meeting in [the pair table](receipts/connections.csv) and use the least kernel ID to display one pair of paths. A path of length zero includes the starting node. A missing path has length −1. The [edge lists](receipts/legs.json) show the original masks, 1 for type, 2 for value and 3 for both. The [node list](receipts/leg-nodes.csv) maps kernel IDs to source and owner IDs. A separate SQL query checked all 336 and 337 displayed steps respectively, 202 distinct edges in total.

| Population and test | Direct | Longer forward | Direct reverse | Longer reverse | Meet later | Same node | Separate |
|---|---:|---:|---:|---:|---:|---:|---:|
| Operations, either test | 70 | 8 | 0 | 0 | 8 | 0 | 0 |
| Compatibility, either type or value | 8 | 9 | 1 | 2 | 20 | 4 | 1 |
| Compatibility, value only | 7 | 9 | 1 | 2 | 21 | 4 | 1 |
| G07, either test | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

The change is J17. ThetaIntegralsAgree enters the type of twisted_theta_integrals_agree. With value references the two meet at test_vector_at_datum_of_join, kernel 411760, lines 20–31. J27's two named nodes, riemannHypothesis and DirichletLZerosOnLine, belong to masks 1 and 8. They have no common downstream project consumer here. This is consistent with separate exports.

## Why the older direct pairs differ

For the 63 labels carrying an older direct mask, 61 agree at the named constants. The [owner comparison](receipts/owners.csv) tests a different convention. It groups all raw constants owned by each named declaration and takes the union of edge bits. A star on a pair indicates shared ownership. Grouping unshared constants recovers a value connection in all 63 cases. It also creates additional type bits. This explains how the apparent discrepancies can arise without assuming the older extraction used exactly this rule.

* **G20.** IsFinMaps 110293 and IsMatched 110296 meet at IsMatched.mk 110297 via types. See WeilTensorModels lines 458–470 and 493–496. The recursor and casesOn, 110298 and 329927, carry both type and value references back to IsFinMaps. The named direct mask is zero, the earlier mask two, the owner union three.
* **G50.** Ranks 89051 feeds Ranks.toFrame 89148 in Params lines 6–22. This projection enters the body of SmallSectionsInject 1087689 at VolumeEstimateHypotheses line 10. The named direct mask is zero and the unshared union two. Shared helpers add a type bit here and for G49.
* **G19.** The direct value mask already agrees. The generated theta.eq_1 331449 adds a type reference under grouping. Thus the two owner-mask disagreements are G19 and G20, distinct from the named disagreements G20 and G50.

[Deletion tests](receipts/cuts.csv) remove the stated distinct direct references, with no synthetic owner edges. Removing the five priority pairs loses 1,855 constants from the union. The 58 older labels request 56 distinct pairs, of which 54 exist here. The 63 labels request 61, of which 59 exist. Both broader deletions leave three nodes on export 4 after cutting its immediate supplier path. Such a cut tests connectivity. It cannot show how much mathematical work remains or which methods are indispensable.

## All projection differences retained

| Earlier comparison | Follow-up | Records |
|---|---|---:|
| Earlier only, same-file match | Only shared helpers reached | 839 |
| Earlier only, same-file match | No such shared helper | 1,272 |
| Earlier only, no same-file match | Name found at a different file in the other list | 49 |
| Earlier only, no same-file match | Exact raw constant only | 6 |
| Earlier only, no same-file match | No exact raw constant | 14 |
| Owned only | Reciprocal records of the 49 name candidates | 49 |
| Owned only | Other records | 40 |
| Both reached | Root mask differs | 1 |

This accounts for 2,270 exception **records**. The 49 reciprocal candidates are not established relocations. No declaration was merged. The full output exceptions.csv gives both filenames, candidate IDs, owners and masks. The earlier 807,003 and the 804,912 owned rows remain separate.

## Sensitivity to redundant data

The [Shore tables](https://github.com/james-shore/rh-proof-dependencies/tree/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/data) supply classifications and positions. These are external diagnostics, with no local proof reduction or independent reproduction of the underlying removal algorithm. Counts overlap. Equal statements can have different proofs. The literature flag counts matching statement names in that register and confers no historical credit.

| Scope | Definition groups, member rows | Statement groups, member rows | Restatements | Named in literature table | Flagged binder / including dead lets | Dropped binder / including dead lets |
|---|---:|---:|---:|---:|---:|---:|
| 804,912 reached owners | 6,694 | 167,248 | 183 | 169 | 64,689 / 65,002 | 494 / 2,147 |
| 157 anchor constants | 0 | 14 | 0 | 6 | 17 / 17 | 0 / 0 |
| 19 priority anchor constants | 0 | 1 | 0 | 2 | 3 / 3 | 0 / 0 |
| 227 displayed nodes | 0 | 26 | 0 | 7 | 22 / 22 | 0 / 0 |

See [node flags](receipts/leg-flags.csv) and [aggregate checks](receipts/diagnostics.json). Among priority nodes the flags concern VVle, hostOfFieldOf and key_minor_dvd. In the last case lines 132–155 reduce modulo $w$, use $w^2=p$ and the prescribed entrywise power relation, then cancel the two proportional products. The prime proof argument itself is unused in that lemma. Primality is essential to other calculations, including the binomial valuation proof in the [Smith analysis](g31-smith.md). The [J20 reading](j20-review.md) separately checks specialization and field selection. A binder flag alone cannot decide either question.

The full flags.parquet joins back to declarations.parquet by earlier declaration ID or, when absent, unmatched_name against decl. Its groups and flags are review leads only. The file cuts.parquet uses raw kernel IDs and one export bitmask per deletion test. No flagged row was removed from the historical denominator.
