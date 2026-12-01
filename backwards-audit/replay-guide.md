# Tables, file formats and replay

The audit archive links three machine-readable tables by stable declaration, operation and junction IDs. The declaration table has two gzip-compressed CSV shards sharing the same header. `operations.csv` preserves the historical and reconstruction columns independently. `junctions.csv` records both printed anchors and any checked intermediary or common consumer. The explicit pair table is an occurrence index across these files. A graph path through two rows establishes a dependency relation and has no force as a mathematical derivation on its own.

## Read the declaration records

An export mask of 31 marks all five targets. The bits 1, 2, 4, 8 and 16 follow the order of the five export IDs in the specification. `nearest_next_consumer` identifies one shortest successor toward a root, and each step lowers `min_distance` by one. Root successors are −1. Follow the references through definitions as well as theorem bodies. `via_body_only` reports reachability by a path whose every pair has a body occurrence. `survives_56_pair_cut` tests removal of the frozen 58 cards' 56 distinct example pairs. Pair masks 1, 2 and 3 mean type, body and both.

An unassigned declaration remains in the table with its graph metadata. `explicit-pairs.csv` contains only tagged pairs within the same stable ID space. Other projected dependency pairs are still present in the original SQLite graph with an implicit review-queue disposition. `--query` distinguishes such a pair from one that is absent. Neither an unassigned row nor one with an example link alone counts as a historical or mathematical resolution. This release does not assert that every cross-group edge has completed semantic review.

## Reproduce the graph and table checks

From the existing project workspace, using Python 3.12 or later:

```text
python backwards-audit/audit_graph.py
python backwards-audit/build_operations.py
python backwards-audit/build_junctions.py
python backwards-audit/package_audit.py --verify backwards-audit/rh-backwards-audit.zip
python backwards-audit/audit_graph.py --query 971786 601340
```

The full graph run checks the fourteen original archive parts and their concatenation against the pinned hashes. It counts actual newline-delimited Lean source lines, reads the declared Lean and package revisions, then computes type-and-body and body-only cones from a read-only graph. The graph was independently published with the compiled declaration format. The preserved workspace scripts `analysis/extract_graph.py` and `analysis/score_graph.py` rebuild the graph projection and SQLite from the publisher's input. The receipts contain the graph and source checksums and the frozen cardinalities. The verifier in the download also works without the full workspace. It checks every archive member, reconstructs declaration paths to the exports within the tables, and verifies the counts and register keys. [Original source checksums](https://github.com/tamnd/riemann-lean/blob/af705e0d9a5904326eb0693310e36d9484df7f8f/manifests/parts.sha256) · [Publisher's compiled input](https://photos.proofsandreasons.io/alp-graph/alp-declaration-graph.json.gz)

The mathematical pilot has its own sources and argument. A separately assigned model reader received the pinned declarations and source inspector without the earlier audit findings. It reproduced the same-host quantifier order and the separation of the height and degree inputs, with counterexamples on the scalar interfaces. The reader knew the target and node IDs. The other assessments were source-first where indicated. No external specialist review or fresh kernel certificate is part of this release. [Source-only second reading](blinded-source-reading.md)
