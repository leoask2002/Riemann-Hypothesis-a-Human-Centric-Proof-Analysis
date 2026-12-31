# Which sign does the later proof control?

**The later estimate covers the original odd-prime minus term at the window step.** It leaves the plus and dyadic estimates to be supplied on the same window. This changes what a reconstruction can aim for. It is a mathematical comparison with a later AI-assisted version, outside the pool of earlier human applications. The whole-proof claim remains conjectural.

## The deductions and their limits

1. [G08, J09 and J12](g08-signed.md). For a fixed field of degree n, positive weights below t and target budget B, take the common torsion level
   $$r=3+\lfloor\log_2(n(t-1))\rfloor+\lfloor B/\log 2\rfloor.$$
   Testing the weighted strict finite-kernel orders there is equivalent to the original bound at **all** primes. Finiteness follows from the test. Primes above exp(B) must contribute zero, so checking a finite initial segment alone is insufficient. The local data and algebraic closure do not change these lengths. This corrects the applicability of the earlier [abstract example](arithmetic.md) to the actual proof. The note also gives a way of choosing one interval for all permitted pages from the stronger suppliers before specialization to cutoff 401.
2. [G14 and J14](g14-signed.md). At exterior primes the integral character projectors give equality of the signed lengths with the corresponding character sums. The quotient order must be a unit. The nontrivial odd-order part of Case III can be read on a single totally real field fixed by the initial character. The reduction still requires estimates there. Two auxiliary primes congruent to one modulo four can be chosen before the host. Neither is a host prime. The note retains the different treatment of primes dividing the quotient order and the simultaneous interior and exterior costs.
3. [Later proof to original consumer](odd-transfer.md). At odd p and positive weight, unweighted odd cocycles at level n identify with the p-to-the-n torsion of the original strict minus group. This assertion differs from identifying strict kernels computed with two different coefficient modules. In the later finite model the zero condition is imposed only on the local cyclotomic kernel. The reverse argument takes a primitive in the divisible module. Using the positive-weight product before the class-number term gives an upper bound of $(Nt)^{43}$ at conductor N. The final consumer can absorb it by increasing its exponent. The finer standalone minusBound remains unproved by this comparison.
4. [Three historical applications](signed-history.md) and [two further constituents](odd-history.md). Stacks uses a signed multiplicity in the commutation of Cartier divisors. Its 2018 argument works in that application, though a general periodic-complex step needed correction in 2024. Kedlaya supplies two different cancellations. Stein and the Sage developers give a descent and a sign-lattice application. See [source versions, exact targets, next uses and missing hypotheses](signed-uses.csv). Shared authors and repeated sources remain visible. None proves the complete arithmetic comparison.

**Why these fit together.** The original strict group is split only at odd primes. At two the whole length is charged. G14 pays for the plus component on odd primes, separating the exceptional primes from the others. The later estimate controls the other sign after aggregation. A valid replacement at this consumer must preserve the same field, weights, signed conventions, dependence on the scale, and the order in which the pair, window and tested prime set are chosen. It need not reproduce every stronger intermediate estimate.

## Checking the later editions

We used the [readable](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L1-L21) and [compact](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L1-L13) versions at 72fead102f663d5c7a407964a13dc0cf9d977207. The five exported names agree in order, and the two Statements.lean files agree byte for byte. The [inventory](variants.py) resolves explicit local import lines against the pinned trees. All files are reachable from the corresponding Main by imports. This does not establish which declaration each theorem reads or replace a Lean build.

| Published comparison | Readable | Compact |
|---|---:|---:|
| Lean source files | 803 | 794 |
| Local imports | 1,733 | 1,398 |
| Bibliography rows | 228 | 196 |
| Place compared and confirmed by the authors | 66 | 57 |
| Place confirmed at second hand | 35 | 30 |
| Work found, no place supplied | 119 | 102 |
| No comparison and no place supplied | 8 | 7 |
| Files named in those rows | 125 | 104 |
| Files listed for unexamined citations | 122 | 76 |
| Files appearing in both lists | 0 | 3 |

The [424 rows](receipts/variant-references.csv) reduce to 228 distinct literal citation labels, 190 shared by the versions. Davenport and Milne each appear with different statuses for different file uses. In the [unexamined file table](receipts/variant-unsampled.csv) 68 readable and 43 compact files carry a place marker. The compact overlaps are [proper base change](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L172) at [221](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L221), [holomorphic extension](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L95) at [227](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L227) and [the theta lift edge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L114) at [265](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L265). Preserve both records. One file can contain several citations. In 556 readable and 617 compact files neither list supplies a file entry. This is a coverage statement about those tables alone.

For example, both editions list Greither as checked in the cyclotomic argument. The direct journal request was inaccessible in this pass. No new grade rests on that citation. The compact [Kaczorowski](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L124) and [Pintz](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md#L160) labels point to the one-sided selection discussed in the [previous comparison](../../backwards-audit/sernau.md). That nine-case study still has seven locally reconstructed and two open, C04 and C06 in its own numbering. The [wider 197](receipts/wider-targets.csv) use a different ID space.

## From proof markers to whole command spans

The previous screen missed names away from an initial token or tactic marker. [The broader pass](body-names.py) reads names anywhere after the accepted outer assignment, using each pinned command span and a hash of its file. Its candidates are the 16,134,262 direct named theorem references and additional archived nearest pairs with a direct value reference, including definitions. The union contains 16,264,720 pairs across 661,738 commands. Of these commands 651,569 were scanned. We retain 5,711 assignment exclusions, 4,448 unsupported texts and ten command exclusions. A missing position is not a failed historical comparison.

Of 4,374,342 candidate pairs with a matching token, 2,902,531 have a suffix unique among the 1,484,733 constants. Within the theorem denominator, this covers all 1,474,618 prior strict pairs and 1,391,567 additional ones. The rule records one representative position and counts appearances. It can include uses of a name as an argument, field or local annotation. It cannot by itself resolve local shadowing, prove relevance or recover an application tree.

| Named theorem coverage | Total |
|---|---:|
| Consumers with every direct named theorem input located, at least one | 65,123 |
| Of these, with at least two distinct such inputs | 9,727 |
| Previously pending declarations now covered by this rule | 8,435 |
| Of these, with at least two distinct inputs | 6,448 |
| Of the 8,435, with a repeated supplier token at a strictly located pair | 742 |

Among [all 337 route edges by occurrence](receipts/route-bodies.csv), 283 pass this test. The five additional empty-leg records remain placeholders. The [54 reviews of the rest](receipts/unmarked-legs.csv) cover 44 distinct pairs. They contain 21 body tokens, nine field-notation occurrences, one definition-body token, 11 statement tokens, three generated owners and nine occurrences without a terminal token. The latter nine require further elaboration-level work. The review classifies written evidence only.

All five priority anchor uses have locations, including nineAddFS_V at line 19, the G13 supplier at 52, sumOut at 18, supplyOfAdmOf at 23 and the G31 definition at 109. Among 37 occurrences in their six connections, 35 meet the strict rule. In J12, [VVle is printed in the conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L19-L23). The [body applies the window and weakens the bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L129-L135). In J20, [p15 is assigned in a where block](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GroupLattices/AdmissibleFamilyNoKernel.lean#L62-L74), excluded by the scanner. The five remaining open operations and six joint estimates should be judged at their [mathematical consumers](priority.md).

## Exact remaining queues

[Reconciliation](body-review.py) credits a pair only with archived membership, direct value evidence, a globally unique written suffix and no credit in a previous phase. There are 296,423 previously scoped successors and 208,192 new ones. The other 668 previous credits are outside the nearest-successor list. No new credit is taken for 185,038 ambiguous suffixes, 82,317 unlocated direct body pairs, 4,919 type-only pairs or 30,109 without direct corroboration. The 806,998 successors are a subset of the full archived pair population.

| Original structural queue | Prior remainder | Added this pass | Remaining |
|---|---:|---:|---:|
| 803,528 initially unassigned declarations | 746,963 | 8,435 | **738,528** |
| 8,197,645 archived pairs | 7,900,554 | 208,192 | **7,692,362** |

See [body totals](receipts/body.json), [route counts](receipts/leg-review.json) and [variant counts](receipts/variants.json). Structural dispositions now cover 65,000 of the initial unassigned declarations and 505,283 pairs. These are heterogeneous review scopes. They do not establish the number of mathematical operations or compositions.

The [fixed counts](history.md) stay at zero broad gaps and 35 whole-use gaps through 2019, 33 whole-use gaps across the fixed dates. [Supplementary pair coverage](second.md) remains 65 broad and 11 double whole. No independent-derivation count is certified. Local reconstruction stays at 60/65 and 28/34. The historical audit of the joint inference for each of the 34 checks remains unfinished. The 197 wider candidates retain their provisional 98 whole and 99 constituent placements and the [separate C16 proposal](wider-applications.md). This study does not infer an author's discovery process from a textual parallel.

## Reproduce the extension

First complete [the source-position run](sites.md) including its prerequisites. Use a fresh checkout for the later editions and keep the original source intact.

~~~sh
set -eu
now="$work/signed"
later="$work/sernau"
git init -q "$later"
git -C "$later" fetch --depth 1 https://github.com/lsernau/grh-lean.git 72fead102f663d5c7a407964a13dc0cf9d977207
git -C "$later" checkout --detach FETCH_HEAD
for f in body-names body-review
do
  python -B "$p/$f.py" "$work" "$out" "$new" "$audit" "$now" "$work/lean/src"
done
python -B "$p/leg-review.py" "$out" "$now" "$work/lean/src"
python -B "$p/variants.py" "$later" "$now"
for f in body.json leg-review.json route-bodies.csv unmarked-legs.csv variant-references.csv variant-unsampled.csv variants.json
do
  cmp "$now/$f" "$p/receipts/$f"
done
python -B "$p/signed-pins.py" "$work/lean" "$later" "$work/signed-sources"
for f in g08-signed g14-signed odd-controls
do
  python -B "$p/$f.py"
done
~~~

Two runs agree byte for byte on 12 text outputs. All four Parquet tables agree under EXCEPT ALL both ways. Use latest-queue.parquet for the remaining declarations, credits.parquet for the disjoint pair totals, archived-bodies.parquet for the successor review and body-summary.parquet for named theorem coverage. In name-positions.csv, c and p are consumer and producer kernel IDs. In the pair tables, producer and consumer are archived declaration IDs. The historical [range hashes](receipts/signed-pins.csv) verify the cited bytes. The analytical deductions were reviewed separately by model readers, with exact finite checks. No independent human replication or whole-project build is claimed.
