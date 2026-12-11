# Reproduction guide and audit record

## 1 · Inputs and scope

The [formal target](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) is the original 20 November 2026 edition, not the later compact rewrite. The [baseline research repository](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/tree/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62) contains manuscript v1, the prior reconstruction ledgers, graph tooling and information on acquiring the formal sources. The historical cutoff is before 20 November 2026. Later observations about the formal target are evidence of placement, not historical inputs.

Use Python 3.11 or later with assertions enabled. From the project root, the first command checks the new companion against the earlier records. The second runs the complete publication suite including the first command.

```sh
python -B manuscript/v2/verify.py --repo .
python -B scripts/verify.py
```

The central script checks the release manifest, the generated text and roster, the agreement of formal producer and consumer IDs across the three registers, the conditional endpoint edge table, the census-derived line bounds and the selected finite example programs. For a portable copy containing only v2, run `python -B verify.py` from that folder. The standalone run uses frozen inputs and cannot compare them against a checkout of v1.

## 2 · Reproduce one assertion at a time

| Assertion | Command from manuscript/v2 | Expected result |
|---|---|---|
| Inventory coverage | `python -B ideas/build.py --check` | 255 IDs, 510 comparisons, generated chapters and recorded verdicts |
| Later comparison rule | `python -B methods/check.py` | 58 method cards and 116 selected applications, with the original and later decisions |
| Mathematical inference | `python -B route/verify.py --row G17` | Statements, location pairs and directed paths for a selected operation |
| Cross-register alignment | `python -B crosswalk.py` | All 58 join on the same formal input and consumer IDs. The 41 stored endpoint pairs reproduce the two endpoint projections. |
| Source placement | `python -B check_spans.py` | 363 distinct pinned ranges, counting repeated locations once, across 208 files |
| Worked examples | `python -B examples.py` | Fourteen entry programs including component checks. Review the [recorded output](../checks/finite-examples.txt). |
| Full source bytes | `python -B check_archive.py PATH_TO_PARTS` | Joined digest, SHA-256 for every cited file and nonblank line-range checks |
| Full dependency graph | `python -B route/verify.py --db PATH_TO_RANKINGS_SQLITE --full` | Recompute the five graph traversals, including the negative cases. |

The [original archive instructions](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/lean/README.md) identify the fourteen parts. Pass the directory containing lean.tar.gz.part01 through .part14. The optional replay holds the compressed stream in memory. For an untouched checkout instead, run `python -B check_spans.py --lean-root PATH_TO_ORIGINAL_LEAN_PROJECT`. Its src directory must keep the original line endings.

## 3 · Measurement and limits

The source archive check for this edition gave

```text
Archive SHA-256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc
Pinned files 208 nonempty ranges 363
Sorted source-span digest d69c7b343cd7bd8b6d8726a9e452e62e74d6a333d4b746d0fece968977081159
```

The lookup checks locate the claimed passages and their hashes. They cannot certify the interpretation of a theorem. The [census of cited ranges](../spans.json) names every record associated with each span. The archive omits third-party full texts. Primary source links and locators travel with their application. No claim is made that all external links will remain live or that every printed date has been independently re-established.

The local baseline replay recovered 807,003 backwards-reachable declarations and 801,901 body-only declarations, with five recorded axiom lists matching propext, Classical.choice and Quot.sound. The independent small-cut replay compared the larger projection with Shore, giving the [41 ordered pairs](../checks/endpoint-edges.tsv). Its portable counterpart recomputes reachability from this table. The full research replay in [endpoint-replay.py](../checks/endpoint-replay.py) additionally needs the graph SQLite file, Shore data, the v5 compressed source blocks and the original backward-review inputs in their research layout. See [upstream graph reproduction](https://github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis/blob/7ee3f23b95b8f4a4eee3be11c41e39f1a5389c62/REPRODUCING.md). The normal audit does not rebuild the upstream proof or rerun a Lean kernel.

## 4 · Inspect the finite evidence

The decoding example checks every coefficient vector in the stated weighted ball and every integer from −4 to 4. The local-cohomology examples check finite module and prime ranges. The trace suite tests the stated finite congruences and inertia patterns. The height tests include numerical quadrature, exact identities and finite grids. See the [code and outputs](../checks/finite-examples.txt) and the corresponding [technical chapters](notes.md). No finite run establishes an asymptotic theorem. Exact integer assertions and numerical tolerances are identified by the scripts.

## 5 · Updating evidence responsibly

Change the relevant source record and preserve the discarded reading in a correction note. Rebuild affected chapters with the documented generator, regenerate the crosswalk with `python -B crosswalk.py --write`, and regenerate source ranges with `python -B check_spans.py --census PATH_TO_FILES_TSV --write` against the pinned census. Inspect the changed passages and prior counts before updating the integrity manifest with `python -B verify.py --record`. Run the routine verifier again without --record. A revised digest alone cannot validate a mathematical change.
