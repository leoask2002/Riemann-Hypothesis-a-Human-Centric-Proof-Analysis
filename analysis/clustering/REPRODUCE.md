# Reproduce the proof-clustering comparisons

The integration kit preserves the directory layout in this README. Extract it to a new working folder. It includes the exact intermediate assignments used for the join. All node numbers refer to the compiled project graph for revision `40e56bab026552e089d7afcfeff08d2defb9c005` of `leanprover-community/riemann-hypothesis`.

## Rebuild the joined matrix

1. Restore `rankings.sqlite` from the full proof-mapping database (workspace edition) and place it under `analysis/results/`. Its SHA-256 is `aec73f1b3024beb2e60fe1d362c97fe7eb0e9c1933875a454d4a4c4188e62875`. Use Python 3.12 with NumPy and pandas. Run subsequent commands from the extracted folder.
2. Generate the three sorted arrays from the database. Skip this command when those three arrays already exist. The script refuses to overwrite them.

```shell
python analysis/clustering/restore_graph_arrays.py analysis/results/rankings.sqlite analysis/results
```

3. Join the included method assignments by numeric ID, build the interactive matrix and verify the results using an independent SQLite aggregation.

```shell
python analysis/clustering/consensus/compare.py
python analysis/clustering/consensus/flow_view.py
python analysis/clustering/consensus/verify.py
```

This produces the full table, the cross-method agreement and flow tables, a self-contained browser matrix and the named source anchors. `verify.py` checks all theorem IDs and target masks, the matrices and the edge witnesses. The published inputs include the statistical model profiles and assignments, the two graph-community resolutions, the strongest recurring families, and the nested PBS assignments. The original method pages also supply the full overlap and witness tables. Labels are local to the named algorithm. Compare them by joining IDs.

4. Recreate the finite search over 14 substantive anchors and the full pairwise context matrices for all 36 landmarks.

```shell
python analysis/clustering/landmarks/landmark_context.py
```

5. To repeat the source-level filter as well, place all 14 original `lean.tar.gz.part01` through `lean.tar.gz.part14` files under `analysis/data/`. The selector authenticates every part before reading any declarations. The expected joined SHA-256 is `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. The source archive and commitment (workspace edition) document the original release.

```shell
python analysis/clustering/selection/select_results.py
```

## Refit the underlying models

Each method directory contains its own executable source and instructions. Start with the statistical model, which produces the labels used in the graph-community comparison. The family and hierarchy models can run independently. Their native pages hold complete result tables including assignments that belong to multiple families and raw witness trees.

- Statistical models (workspace edition)
- Direct proof-link communities (workspace edition)
- Exact theorem contexts (workspace edition) and overlapping families (workspace edition)
- Target-rooted hierarchies, objectives and witness checks (workspace edition)

The weighted overlap and hierarchy programs include C# code and their supplied scripts describe compilation. Direct comparison and source filtering require Python only. Browser QA is optional and has a separate Node/Playwright check. The human-readable SHA-256 manifest in the archive records the substantive input and source file checksums.
