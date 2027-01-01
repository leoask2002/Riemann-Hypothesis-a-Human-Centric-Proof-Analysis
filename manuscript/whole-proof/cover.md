# Which inputs need to be read together?

Across the 36 priority locations common to all five exports, **293 distinct input and consumer pairs** survive at least one of two dependency tests. [The reading list](receipts/cover-priority.csv) includes the supplier declaration, file, span, consumer ID and both tests. A pair says where to look. Whether the proof combines the inputs into one new inference requires reading the body, including steps hidden inside a single declaration. The universal historical explanation remains conjectural.

## What changed at the five open operations?

| Operation and overlapping checks | Result under the source hypotheses | Still needed |
|---|---|---|
| G31 · J20 | [The cost away from the level prime](period-next.md) is at most $\tfrac12\sigma_u L_x m n_T b x^{-8}$ for the actual selected weights. Keep the level contribution. A further improvement requires carrying the same stronger choice through the construction. | The joint height, lattice and period hypotheses, signed comparison and one host satisfying all losses. The weaker projected predicate alone cannot recover the choice. |
| G08 · J09 and J12 | [A product test](row-inputs.md) bounds the distances to the distinct traces in a polynomial witness. It gives a uniform congruence for one trace and a sharp lower bound on support at prescribed error. [The cutoff test](prime-next.md#why-the-repeated-j12-call-matters) has two uses. | Construct the normalized row with simultaneous local conditions, length control and vanishing at the required marks. The example proving sharpness is at the trace step only. |
| G13 · J14 | [One mark](mark-inputs.md) suffices in Case I at nontrivial odd part. [Two lifts](two-lifts.md) recover the original CountI from that restriction. The second order must be allowed to vary in this construction. At conductor one, every prime-conductor cubic lift preserving the auxiliary quadratic prime misses 13. | Prove the restricted arithmetic estimate, trace and height inputs. The two levels can use different integers. Retain [the failed interchange at 73](trace-cost.md). |
| G14 · J14 | [At the final window](mark-inputs.md#a-lossless-cubic-extension-for-the-missing-characters) one cubic extension suffices for the reduction. | Case V needs its own trace estimate. The [odd minus comparison](odd-transfer.md) still leaves plus, exceptional, interior and shared cutoff conditions. |
| G17 · J16 and J18 | [For each fixed real power](prime-next.md) $R\ge2$ the same interval $[Z,Z^R]$ works for a positive fraction of first primes and a positive fraction in each retained fibre. Eventually both fractions can be at least $1/(2m+2)$, with $m$ independent of $R$. | The upstream uniform arithmetic and analytic suppliers and the J18 common grid. Thresholds and host parameters may depend on $R$. This argument does not allow a moving power. |

These are mathematical arguments and finite controls. They have not been formalized or recompiled as Lean proofs. The [earlier substitution test](statement.md) already placed all 36 locations on all paths under every admitted equal-statement choice. This review reads the dependencies of the pinned original. Alternative bodies still need separate historical analysis.

### Why keep both direct and indirect references?

Write an arrow from consumer to input. A **cover** is a reachable lower vertex with no intervening vertex in the specified order. Consider the J12 reference from `supplyOfAdmOf` to `VVle` in both signature and body. Ten other raw starting blocks reach the input, seven of them covers. Only one maximal **named** input reaches it. The [shortest chain](receipts/cover-alternates.csv) in the named cover graph is

```text
240310 supplyOfAdmOf → 238747 winPairs → 238746 VVle.mono → 88181 VVle
```

The caller itself uses `VVle.mono` a second time. Removing an edge can preserve reachability while hiding a separate application. At the earlier use the rescaling changes the cutoff and the bound. At the later use the frame inequality changes the cutoff and the scale identity identifies the bound. The [two strong law comparisons](additional-uses.csv) preserve nonnegative finite-sum estimates only. They share a source family.

At G31 the [definition of ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L114) takes `SizeData₂` at line 109. The distinct path 142831 → 142800 → 142799 passes through a generated proof to the [nonempty word instance](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L13). It is the only full cover at these sites requiring a hidden intermediate block. Count this as bookkeeping. It adds no independent period argument.

[The site list](receipts/cover-sites.csv) gives 3, 14, 5, 2 and 14 full named inputs respectively at the right endpoints of G08, G13, G14, G17 and G31. After taking both endpoints and all six checks and deduplicating, there are 289 full and 214 theorem-only covers, with four appearing only in the latter. Of [42 priority route links](receipts/cover-routes.csv), 41 are direct full covers. J12 above is the exception. Across all 337 placements, 309 are direct named covers, 26 have an alternative raw start, and three lack the named comparison. One of the 26 involves a hidden endpoint. G20 has a same-block recursor and two G50 links touch the hidden projection `Ranks.toFrame`.

## A reproducible structural inventory

The [extraction](cover-input.py) checks all 20,606,289 references into project constants in the pinned Shore export. No path through an imported constant can return to the project. Every block has a single origin, and project theorem blocks are singletons. Source and destination IDs are c and p, block IDs v and u. Type contributes 1, body 2, both 3. Among 14,180,180 distinct raw pairs keep the 17,045 within a single block in the raw table and remove them from the ordered graph.

| Relation | Original block links | Block covers | Named blocks | Covers after hiding helpers | Named blocks with at least two inputs |
|---|---:|---:|---:|---:|---:|
| All type and body references | 13,994,041 | 3,005,432 | 804,910 | 2,022,995 | 438,589 |
| Value references between theorems | 3,022,595 | 2,176,993 | 651,774 | 1,158,587 | 239,049 |

Use the export's `aux_rule=self` for visible project names. There are 804,911 names on 804,910 blocks. Neither last column measures the number of mathematical compositions. [The largest theorem example](receipts/cover-large.csv) has 142 inputs. A proof can combine many ideas within one body, and definitions may expose bookkeeping. The two cover orders differ even between theorem endpoints. There are 47,530 theorem-only covers absent in the full order and 2,564 in the other direction. Adding paths can introduce intermediate vertices as well as new comparisons.

1. [The first computation](cover.cpp) visits blocks in increasing order and each block's inputs in decreasing order. An input is dominated precisely when an already kept input reaches it. A discarded input is itself below a kept one, and a later input cannot reach an earlier one. Thus the retained inputs are exactly the covers. Union their reachability sets and the block itself. Release storage after the last user.
2. [The second computation](cover-check.cpp) independently builds reachability by union over **every** original link, with sparse pages of 1,024 bits. For each link it counts all other immediate inputs reaching its endpoint (`other`). Among maximal inputs it checks the count (`heads`) and greatest witness (`via`) against the first computation. Zero alternative starts characterizes covers.
3. For the induced order on visible blocks, take each visible child itself or the maximal visible descendants of each hidden child. Discard duplicates and dominated vertices. Induction works because every visible descendant is below a candidate and the omitted vertices are already dominated. Store a shortest hidden expansion for a surviving edge. [The checks](cover-review.py) require an original link at each step and a strictly decreasing remaining length to the same endpoint.
4. [Breadth-first search](cover-walks.cpp) checks the answers on the resulting cover graphs. The full test has 804,545 questions including 24 additional route pairs. It finds 802,239 paths. The theorem test finds 632,076 of 633,425. The longest returned path in each has 39 steps. Shortest here refers to the number of named cover steps. Expanding it need not minimize raw distance.

### What is still missing from the archive?

Of 806,998 archived nearest-successor pairs, 804,521 have named endpoints and 802,215 have a path. This includes 165 formerly unresolved pairs. Withhold two paths touching the same two-name mutual block. [The ledger](cover-ledger.py) classifies the structural role of the remaining 802,213 pairs already present in the archive. A successful path does not reconstruct an original direct reference. [The disposition table](receipts/cover-reasons.csv) preserves the older evidence labels and every failed test.

| Structural queue | Previously pending | Newly classified | Pending | Original denominator |
|---|---:|---:|---:|---:|
| Declarations | 331,881 | 327,354 | **4,527** | 803,528 |
| Pairs | 7,579,594 | 184,832 | **7,394,762** | 8,197,645 |

The four declaration lists are [2,441 missing an endpoint](receipts/open-missing.csv), [1,219 with reversed order](receipts/open-order.csv), [865 disconnected](receipts/open-disconnected.csv) and [two with mutual ownership](receipts/open-mutual.csv). These are pending declarations, a different unit from the 2,477 missing, 1,348 reversed and 958 disconnected archive pairs. The cumulative pair credit is 802,883 including prior stages. The complete archived pair table and expression export remain unavailable. Preserve the earlier credit and request those artifacts for a direct comparison. Never infer the old pair set from the new reduction.

## Historical evidence and the remaining distance

* [Trace comparison](row-uses.csv), [two prime selection comparisons](further-uses.csv), [five comparisons outside the recorded proofs](outside-uses.csv) and [seven additional applications](additional-uses.csv) give **15 placements, three local W and twelve C**. W requires a comparable whole use at the stated scope. C preserves a constituent. Two W concern the audit's own transitive reduction and one concerns a teaching diagram. None closes a priority row. Each record identifies target and consumer, earlier date, authorship evidence, version and line range, preserved inference, missing conditions and independence status. Dates identify evidence available by that date. They do not establish priority. The two local source references resolve in this revision.
* [The outside examples](outside.md) distinguish six unreachable sites in five entries from 26 reached constants and 18 checked body edges. Compare the original hypotheses before admitting substitutions. [The wider audit](wider-audit.md) reconciles 197 entries, including 55 project methods, and tests distinct-address assignments. Its 98 provisional W and 99 C remain separate.
* On the fixed **65**, zero lack a broad comparison. At the 2019 cutoff the counts are 30 W, 33 C and two trade-offs, with 35 lacking a whole match. At all fixed dates the counts are 32 W, 31 C and two trade-offs, leaving **33**. The separate G16 and G35 additions give 33 W, 31 C and one trade-off, leaving **32**. [Two broad addresses](second-uses.csv) exist for 65 and two whole addresses for 11. At most 49 broad pairs coexist under the older distinct-address test. Independent derivation remains unverified.
* Local reconstructions stand at **60/65** and **28/34**. All 34 joint checks still need comparable historical certification. [The 68 leads](receipts/junction-review.csv) and the withdrawn G07 remain recorded. The 297 recorded IDs include that withdrawal. The total number of substantive operations and compositions on the five paths is unknown. An independent reader must segment bodies and cross-declaration combinations, reconcile omissions and test the original conditions of each earlier application. The counts above cannot establish the universal claim or infer how a particular proof was discovered.

## Replay

First run [the statement review](statement.md#replay) and keep the shell variables. Use absolute paths for the work directories. Run on little-endian Linux with the earlier pinned Python dependencies, assertions enabled, g++ with C++17 and at least 16 GB available. The dense computation used about 9.23 GB at peak. The historical checker fetches uncached pinned sources.

~~~bash
set -eu
cov="$work/covers"
python -B "$p/cover-input.py" "$work" "$cov"
python -B "$p/cover-questions.py" "$out" "$new" "$cov"
for a in cover cover-check cover-walks
do
  g++ -O3 -std=c++17 "$p/$a.cpp" -o "$work/$a"
done
(
  cd "$cov"
  for f in proof full
  do
    "$work/cover" "$f.bin" "$f.out"
    "$work/cover-check" "$f.bin" "$f.out" "$f.alt" "$f.visible" questions.bin "$f"
    "$work/cover-walks" "$f"
  done
)
python -B "$p/cover-review.py" "$out" "$stat" "$cov"
python -B "$p/cover-ledger.py" "$out" "$stat" "$cov"
python -B "$p/wider-index.py" "$cov"
for f in "$cov"/cover*.csv "$cov"/open*.csv "$cov"/*.json "$cov"/method-spans.csv "$cov"/address-components.csv "$cov"/wider-*.csv
do
  cmp "$f" "$p/receipts/$(basename "$f")"
done
python -B "$p/outside.py" "$work/lean" "$work" "$stat"
python -B "$p/cover-pins.py" "$work/lean" "$later" "$work/cover-sources"
for f in period-next prime-next row-inputs mark-inputs two-lifts
do
  python -B "$p/$f.py"
done
~~~

[Source receipts](receipts/cover-pins.csv) check file and range hashes. Both graph runs and the wider allocation gave the same 45 outputs, compared by multiset differences in both directions for Parquet and byte comparisons otherwise. Use `checked.parquet` for successor paths, `queue.parquet` for the remaining declaration work, and `credits.parquet` for pair roles. The two `*-walks.csv` files expand the named paths. In `*_paths.parquet` filter on `named` for the induced covers, follow w toward u and use d for the remaining distance. In `*_blocks.parquet`, negative via means a cover. Join to the original constants through block IDs before interpreting names.
