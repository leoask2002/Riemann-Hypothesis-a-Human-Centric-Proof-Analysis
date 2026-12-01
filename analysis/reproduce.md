# Reproducing the Alpöge release analysis

## Recover the published rankings

Download the recovery kit and the ZIP parts for the product you want. Extract the recovery kit, keeping all product-part ZIPs intact. From a terminal in the unpacked kit, give the directory containing the downloaded parts and the desired output directory:

```sh
python restore_rankings.py database --parts "/path/to/downloads" --output "/path/to/output"
python restore_rankings.py table --parts "/path/to/downloads" --output "/path/to/output"
```

On Windows substitute `py -3` for `python` if that is your Python launcher. On macOS/Linux `python3` is often the appropriate executable. Replace the example paths with local paths. The recovery script requires Python 3.11 or later and only its standard library. Choose `all` to restore both. The kit includes `manifest.json`. The script checks every part’s byte count and SHA-256, the joined stream, and the restored output. It recognises already-correct outputs and stops if an existing file differs. The two products have separate part lists.

`rankings.sqlite` is a self-contained SQLite database. Open it read-only. The `ranked` view lists the complete declaration inventory and computed scores. In the `edges` table a row runs from the prerequisite to the declaration that uses it. `kind_mask` is 1 for signature/type references, 2 for value/proof references, or 3 when both occur. The `id` column, not the displayed name, is the stable join key within this projection. `all-rankings.tsv.gz` is the same full per-declaration view as compressed UTF-8 tab-separated data. It omits the edge table. For example:

```sql
SELECT name, file, line, direct, shell2, shell3, shell4, reach4
FROM ranked
WHERE is_theorem = 1
ORDER BY reach4 DESC, id
LIMIT 20;
```

## Recompute from the source datasets

Unpack the **analysis code** ZIP and run the following commands from the directory containing the `analysis` subdirectory. The measured run used 64-bit Python 3.12.14, NumPy 2.3.5 and pandas 3.0.1. Python's SQLite module and a PowerShell runtime with `Add-Type` are used in the full run. Run into a fresh results directory. The code refuses to overwrite an existing base SQLite database.

```sh
python -m pip install numpy==2.3.5 pandas==3.0.1
python analysis/extract_inputs.py graph
python analysis/extract_graph.py analysis/data/alp-declaration-graph.json.gz
python analysis/score_graph.py analysis/data/nodes.tsv analysis/data/edges.tsv analysis/results
pwsh -File analysis/reach_all.ps1 -Results analysis/results -Threads 6
python analysis/complete_shells.py analysis/results
python analysis/fields_flow.py --results analysis/results --out analysis/fields_output
```

The input graph comes from the compiled Lean release as projected by the publisher. Its SHA-256 is `e36b1a4774c55d042706f5f3bacdefc411d5baa9b7c2d32c51855bcfcfca4c96`. The processing code checks the underlying source-release identifier and writes input/output hashes to `analysis/data/graph_provenance.json`. The analysis uses source-owned declarations into which the publisher folded various compiler-generated helpers. The graph omits external Mathlib and Lean core constants. The five target flags are computed independently on that projection. [Graph description](https://proofsandreasons.io/rh-graph.html) · [Original graph download](https://photos.proofsandreasons.io/alp-graph/alp-declaration-graph.json.gz)

`score_graph.py` computes direct uses, typed uses, walk counts, target membership, PageRank and ranking measures. `ReachShells.cs`, invoked through `reach_all.ps1`, computes distinct downstream declarations at minimum distance one through four. `complete_shells.py` checks direct-degree agreement across all rows and previously calculated leader shells, verifies deterministic sample searches in Python, updates the SQLite view and regenerates exports. `fields_flow.py` and `fields.py` classify source paths and tabulate cross-field use. Read `analysis/fields.md` for the classification boundaries. The accompanying summary and manifests identify the delivered run. SQLite file bytes and gzip timestamps can differ on an independent rebuild even when table contents agree.

## Independent source-file and graph checks

For the physical line and module-import inventory, acquire the author's fourteen original archive parts and run the independent archive census. The per-part and joined SHA-256 hashes are embedded in the audit program and the reconstructed per-file manifest must match the pinned Git blob. Results go in `analysis/source_audit`.

```sh
python analysis/extract_inputs.py source
python analysis/audit_source.py
python analysis/fields_inventory.py
```

A second projection preserves some auxiliary constants separately. Its comparison script uses James Shore’s v0.2.1 declaration inventory and typed edge files. These files can be retrieved independently from the release with the included checksum-validating downloader. Then run:

```sh
pwsh -File analysis/fetch_shore.ps1 -FileName decls.csv.gz
pwsh -File analysis/fetch_shore.ps1 -FileName decl_edges.csv.gz
python analysis/crosscheck_shore.py analysis/data/shore-v0.2.1 analysis/shore_results
```

[Shore release](https://github.com/james-shore/rh-proof-dependencies/releases/tag/v0.2.1) · [Publication source](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005)

## Checks and packaging

The tests exercise dependency direction, repeated and overlapping references, weighted field assignments and small graphs. The packaging step runs SQLite's full integrity check, reconciles row counts with the completed summary and exported TSV, verifies compression by recovering the original database digest, and checks each ZIP wrapper by reading it back.

```sh
python analysis/test_score_graph.py
python analysis/fields_test.py
python analysis/package_rankings.py analysis/results analysis/publication
```
