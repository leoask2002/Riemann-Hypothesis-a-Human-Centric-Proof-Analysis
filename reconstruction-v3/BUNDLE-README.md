# Historical reconstruction audit, version 3

[Results and manuscript claim](reconstruction-v3/results.md) · [Open implications](reconstruction-v3/frontier.md) · [31 reopened records](reconstruction-v3/residual-decisions.md) · Notion edition (workspace edition)

This edition audits the five exports of the original 20 November 2026 release. The source pin is `40e56bab026552e089d7afcfeff08d2defb9c005`. Its mirror commit records the SHA-256 of the authors' original tar and the stripping of its top-level directory. The frozen version-two payload is included with its original inventory and historical source register. [Mirror receipt](https://github.com/leanprover-community/riemann-hypothesis/commit/40e56bab026552e089d7afcfeff08d2defb9c005)

The two original-inventory CSVs preserve the prior text, producer and consumer, decision and source links on all 63 operations and 34 junctions. The new columns give the decision at the stated hypotheses, the outstanding implication, alternative route, mathematical reports and attribution status. A third CSV records additional operation R06, with the two on-route consumers of the adjacent-rank theta comparison. Across all 64 operations the audit derives 55 and leaves eight open, with one scope correction. It derives 28 of the 34 junctions. All five exports still depend on the unproved historical reconstruction of the common bound. The original whole-operation counts are frozen. The reports give pre-release primary passages and substitutions. They record review by researchers from the same AI team.

## Replay with the supplied files

Extract the ZIP to a directory and run from its root with Python 3.9 or later.

```sh
python reconstruction-v2/verify_bundle.py .
python reconstruction-v3/check_v3.py
python reconstruction-v2/check-v2.py reconstruction-v2/operations-v2.csv reconstruction-v2/junctions-v2.csv --crosswalk reconstruction-v2/rh-methods.csv --negative-controls
```

The first command validates all file lengths and hashes against `MANIFEST.json`. The second recomputes all disjoint totals against the frozen CSVs, checks every report and residual anchor and rejects four deliberately corrupted records or routes. The third independently replays the earlier inventory. To inspect how decisions were transcribed, use `build_ledgers.py` and `publish_reports.py` in a disposable copy. The generators assemble recorded judgments; the mathematics is in the linked reports.

## Replay with the full project graph and original source

Follow `FROZEN-README.md` for the graph parts, restoration procedure and independently published source. Place the reconstructed graph at `analysis/results/rankings.sqlite` and the full source ZIP at `proof-comprehension-v5/.build/formal/formal-proof-sources.zip`. Extract that source archive's `project/` directory next to the source ZIP. These large inputs are distributed separately.

```sh
python reconstruction-v3/check_v3.py --database analysis/results/rankings.sqlite --archive proof-comprehension-v5/.build/formal/formal-proof-sources.zip
python reconstruction-v3/route_audit.py --output routes-rebuilt.json
python reconstruction-v3/replay_adjacent.py
python reconstruction-v3/check_report_sources.py
python proof-comprehension-v3/checks/verify_cones.py analysis/results/rankings.sqlite --out cones-rebuilt
python reconstruction-v2/replay_analytic_probe.py
```

Compare the rebuilt route JSON with `reconstruction-v3/route-evidence.json`, and the rebuilt cone receipt with `reconstruction-v3/cone-replay/cone-receipt.json`. Text line endings can differ across operating systems. Compare decoded JSON if byte hashes differ. The stored route regeneration used Windows. The graph checker reads the original type/body edge flags, the archive block bytes and each recorded declaration header. The separate source-link checker verifies all original Lean locators in the version-three reports. The 384 unreachable pairs in the reachability matrix are allowed because the table also asks about intermediate nodes on other branches; every residual anchor has a path to every export. The compiled graph does not encode the date or scope of a historical mathematical argument.

The supplementary R06 record covers the adjacent-rank constant in both directions and is reported outside the immutable 63-operation denominator. Its dedicated replay checks declarations 555558 and 555072 against the off-route parallel 247090. The `replayed-*.txt` receipts are stdout of the original historical and version-two checkers. The original version-two ZIP's manifest is retained as `FROZEN-MANIFEST.json`. The outer ZIP's SHA-256 is recorded on the Notion replay page. No Lean recompilation is claimed.
