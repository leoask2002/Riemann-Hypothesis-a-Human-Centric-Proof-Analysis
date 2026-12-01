# Reproducing the publication evidence

Run commands from the repository root. The offline audit requires Python 3.11 or later with assertions enabled. The measured numerical analysis used Python 3.12.14, NumPy 2.3.5 and pandas 3.0.1. Use an isolated environment for the optional numerical tools. A complete Lean checkout is needed only for the formal jobs.

## Check the shipped evidence offline

The [v1 manuscript companion](manuscript/v1/) gives the inputs and commands for the paper’s paired comparison of coding rules, partition tables and worked historical comparisons. The root verification command below also runs the three compact manuscript replays.

```sh
python scripts/verify.py
```

This rebuilds the reader tables in memory for comparison, regenerates the offline atlas, checks its 112 operation/junction anchors and 213 internal links, verifies the complete declaration audit and checksums for the clustering replay package, and parses the five axiom lists in the independent transcript. Inspect the original entries directly in [the historical ledger](backwards-audit/operations.csv). Check the attribution column separately from the historical match. The [review manifest](data/review-snapshot.json) distinguishes distributed inputs from the hashes of the earlier private working edition.

| Reproducibility question | Command or input | Expected observation |
| --- | --- | --- |
| Can I rebuild the review tables? | `python scripts/export_atlas.py --check` checks a projection of the rich public ledgers. Remove `--check` to regenerate. `python scripts/review.py` renders the HTML. | 78 operation rows across three populations; 34 junction rows; 133 grouped or individual citation entries. |
| Can I check the complete stored backwards traversal? | `python backwards-audit/package_audit.py --verify backwards-audit/rh-backwards-audit.zip` | 807,003 reachable declarations, 801,901 body-only, 464,354 after the illustrative edge cut, 1,124 accepted forwarding aliases and five endpoint wrappers. |
| Can I read a specific formal declaration? | Follow its pinned URL or open its numeric ID in the analysis SQLite database. [Arguments and columns](analysis/reproduce.md) | IDs disambiguate duplicate displayed names. Graph reachability shows a formal dependency at the given projection. |
| Can I check the source without compiling Lean? | Fetch the 14 archive parts and run the [complete source verifier](lean/README.md). | The Git tree, all member contents, line count and combined archive digest match the original release. |
| Can I inspect the Lean proofs? | `git submodule update --init --depth 1`; see [Lean instructions](lean/README.md). | Original and two shorter projects are available as complete sources. Each retains its pinned dependencies. |

## Recompute the graph from the publisher’s input

```sh
python -m pip install -r requirements-analysis.txt
python analysis/extract_inputs.py graph
python scripts/prepare_graph.py analysis/data/alp-declaration-graph.json.gz graph-cache
python scripts/check_graph.py graph-cache
```

The compressed graph has SHA-256 `e36b1a4774c55d042706f5f3bacdefc411d5baa9b7c2d32c51855bcfcfca4c96`. Expect 10,944,946 release pairs, 8,197,645 pairs in the five-target cone and 56 distinct example pairs removed in the sensitivity test. [Source graph](https://proofsandreasons.io/rh-graph.html)

## Refit the statistical model and reproduce the multi-method comparison

Build the database in an empty results directory. The commands below show the original layout for the C# shell calculation driven by PowerShell. The SQLite file is about 829 MB. Allow additional disk for graph inputs, intermediate arrays and output. To avoid replacing shipped summary tables, run the full research pipeline in a disposable clone.

```sh
python analysis/extract_graph.py analysis/data/alp-declaration-graph.json.gz
python analysis/score_graph.py analysis/data/nodes.tsv analysis/data/edges.tsv analysis/results
pwsh -File analysis/reach_all.ps1 -Results analysis/results -Threads 6
python analysis/complete_shells.py analysis/results
python analysis/clustering/statistical/cluster.py analysis/results/rankings.sqlite build/refit
python analysis/clustering/statistical/validate.py analysis/results/rankings.sqlite build/refit
python analysis/clustering/check_reproduction_kit.py
```

The refit validates all 818,755 memberships against 1,699,281 distinct body-reference pairs. Compare `build/refit/partition-comparisons.csv` with [the frozen scores](analysis/clustering/statistical/output/partition-comparisons.csv). The last command extracts the curated membership kit into a temporary directory, uses the SQLite graph read-only, and compares eight regenerated files and the browser explorer with frozen hashes. For the original graph parsing, field analyses, source filters and alternate algorithms, see [the data-science guide](RESEARCH.md). The full pipeline uses different tools from the offline verifier; the PARI/GP witnesses and optional Node-based browser checks have their own historical entry points.

## Evidence and limits of this release

The original source census and its complete Git tree were reproduced directly from the authors’ 14 authenticated archive parts. The statistical model was refitted and validated, obtaining the same partition-comparison scores; the comparison kit reproduced its eight outputs and HTML explorer. Lean 4.33.1 elaborated the three independent reading examples. The verification record includes SHA-256 hashes for the upstream logs and identifies the heavyweight original kernel/build results as external. [Run record](verification/README.md)

Figures can be redrawn with `python scripts/plot_evidence.py` after installing matplotlib. The earlier reading companion preserves its pagination and mathematical text; workspace navigation links were removed for distribution. Its source is under [proof-comprehension-v5](proof-comprehension-v5). The source and its mathematical reading are anchored to the release even where a historical derivation remains conditional.
