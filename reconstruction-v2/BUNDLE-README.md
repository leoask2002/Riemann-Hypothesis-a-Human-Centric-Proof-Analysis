# Historical reconstruction of the Alpöge–Claude release

The original mathematical statements are classical RH for ζ and GRH for Dirichlet L-functions. This audit asks which parts of the route to the five public Lean declarations can be reconstructed using mathematics recorded before the original release of 20 November 2026. It applies to commit `40e56bab026552e089d7afcfeff08d2defb9c005`. [Original source](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) · Version-two Notion edition (workspace edition)

## Read the audit

Start with [the final scoreboard and manuscript claim](reconstruction-v2/final-scoreboard.md). The two CSVs give a row per decision. Their `report` links open the detailed writeups. The compact source-first supplements and JSON include source locations, earlier comparison passages, exact obligations and sampled declaration paths.

- [Operation decisions](reconstruction-v2/operations-v2.csv) and [junction decisions](reconstruction-v2/junctions-v2.csv)
- [Common host and quantifiers](reconstruction-v2/G17-common-host.md) and [chain length and error terms](reconstruction-v2/G31-writeup.md)
- [Backward route from the five statements](reconstruction-v2/backward-route.md) and [specialist input boundaries](reconstruction-v2/specialist-import-boundary.md)
- [Original 58-card crosswalk](reconstruction-v2/rh-methods.csv), [original 27-join concordance](reconstruction-v2/rh-junctions.csv) and original replay instructions (workspace edition)
- [Sources read back from Notion](reconstruction-v2/notion-readback.json) and [audited cone receipt](reconstruction-v2/cone-replay/cone-receipt.json)

The 63 operation records comprise 42 local derivations at the stated inputs, 20 open historical inferences and one correction of scope. The 34 tested junctions comprise 23 derived and 11 open. The two inventories can depend on the same unresolved inference. The five endpoint deductions remain conditional on the shared arithmetic and geometric input. The version-two scoreboard controls descriptions of the final decisions throughout the bundle. Full local notes reproduce earlier layers as evidence, including first-pass scores and study-register text. A Lean source excerpt or a directed formal edge does not establish that a historical passage supplied the requisite proof.

## Verify and replay after extraction

Run these commands from the extracted archive root. Python 3.8 or later suffices for the portable checker. `MANIFEST.json` lists the path, byte count and SHA-256 of every payload file. The independently published SHA-256 of the outer ZIP authenticates that manifest.

```sh
python reconstruction-v2/verify_bundle.py .
python reconstruction-v2/check-v2.py reconstruction-v2/operations-v2.csv reconstruction-v2/junctions-v2.csv --crosswalk reconstruction-v2/rh-methods.csv --negative-controls
```

These commands verify the contents, identify any missing or changed required file and reproduce the disjoint ledger arithmetic. Two deliberately altered ledger copies exercise the inventory and historical-pair checks in memory. Full instructions for further modes are in [Portable replay](reconstruction-v2/portable-replay.md). Native Notion attachments (workspace edition)

## Replay with the source and compiled graph

Use a clean working copy when regenerating outputs. The following optional commands use the measured Python 3.12 environment and large external datasets.

1. Obtain the published rankings database recovery parts from the project graph page. The small manifest and recovery utility are bundled. Place the parts in one directory and supply its path to the command below. The frozen database SHA-256 is `aec73f1b3024beb2e60fe1d362c97fe7eb0e9c1933875a454d4a4c4188e62875`. The [graph provenance record](analysis/data/graph_provenance.json) describes the underlying projection and its public source. Project graph and recovery kit (workspace edition)
2. Obtain `formal-proof-sources.zip` from the iteration-five PDF attachment described in the [source appendix](proof-comprehension-v5/formal-appendix.md). Place it in `proof-comprehension-v5/.build/formal/`. The full checker reads the ZIP directly. The source-first workspace scripts also require its `project/` subtree unpacked inside the same directory. The original author archive parts and public source checkout give independent alternatives for checking declaration headers. [Fourteen-part release and hashes](https://github.com/tamnd/riemann-lean/tree/af705e0d9a5904326eb0693310e36d9484df7f8f) · [Original release verification](https://math.mit.edu/~drew/grh/)

```sh
python analysis/restore_rankings.py database --manifest analysis/publication/manifest.json --parts PATH_TO_PARTS --output analysis/results
python reconstruction-v2/check-v2.py reconstruction-v2/operations-v2.csv reconstruction-v2/junctions-v2.csv --crosswalk reconstruction-v2/rh-methods.csv --database analysis/results/rankings.sqlite --archive proof-comprehension-v5/.build/formal/formal-proof-sources.zip --negative-controls
python reconstruction-v2/check-rh-crosswalk.txt reconstruction-v2/rh-methods.csv reconstruction-v2/rh-junctions.csv --database analysis/results/rankings.sqlite --archive proof-comprehension-v5/.build/formal/formal-proof-sources.zip
```

The expanded checker tests each of the 63 pairs on the actual compiled relation, compares every frozen pair and mask, and verifies the pin, cited lines and source-file hashes. The historical checker separately tests the 58-card/27-join crosswalk and its wider set of cited lines. The full graph and the complete formal source are distributed separately. This archive carries the reports and the small reproducibility inputs.

## Recompute the graph and source-first results

For the 26-pair replay, point `PATH_TO_PINNED_SRC` to the checkout's `src/` directory at the commit above. Alternatively, use `--parts analysis/data` instead of `--source-root PATH_TO_PINNED_SRC` after obtaining the fourteen original source parts. The part-reading helper verifies the original part hashes.

```sh
python proof-comprehension-v3/checks/verify_cones.py analysis/results/rankings.sqlite --out rerun-cones
python proof-comprehension-v3/checks/junction_paths.py analysis/results/rankings.sqlite --source-root PATH_TO_PINNED_SRC --out rerun-paths.json
python reconstruction-v2/replay_analytic_probe.py
```

Compare `rerun-cones/cone-receipt.json` to the bundled receipt. The large per-declaration index is regenerated by the cone program. Compare the `checks`, `nodes` and `source_files_sha256` objects in `rerun-paths.json` with [the saved result](reconstruction-v2/independent-paths.json). The `source_check` label depends on whether you provided the original parts or a checkout.

To regenerate the version-two evidence files inside a disposable working copy, unpack the source kit's `project/` subtree as described above and run the following from the archive root. The local evidence generator only reads RH rows from the cross-study register; the included register is the RH-only projection of its input. The source-first draws use their recorded seeds. The ledger builder serializes the recorded historical judgments. These programs do not infer historical decisions from the graph.

```sh
python reconstruction-v2/replay_reconstruction.py
python reconstruction-v2/replay_joins.py
python reconstruction-v2/probe_source_first.py
python reconstruction-v2/render_ledgers.py
python reconstruction-v2/build_decision_tables.py
```

The author-supplied manuscript, external historical sources and contemporaneous statements of credit have distinct roles. Computational receipts concern inventory, source bytes and Lean declaration references. The historical conclusions in the audit come from the documented mathematical readings.
