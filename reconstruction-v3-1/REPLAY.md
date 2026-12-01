# Reproducing the historical reconstruction, edition 3.1

The source revision is 40e56bab026552e089d7afcfeff08d2defb9c005. The two main CSVs retain every previous column and append this edition's decisions. The additional-operations CSV retains R06 and adds the mixed-orbit estimate R07 and the relative framed presentation R08. The source archive, typed dependency graph, earlier bibliographies and five original theorem statements are described in the frozen v3 archive. [Original revision](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005)

## Portable checks

Extract the edition 3.1 archive. From its root, run the following with Python 3.10 or later, giving the path to the ZIP you downloaded. The checker first verifies both manifests. In a temporary directory it then regenerates the ledgers, checks that every v3 column and all five endpoint IDs survive, runs the frozen negative controls and recomputes the prime-window certificate. It uses only the Python standard library.

```bash
python reconstruction-v3-1/bundle.py --verify /path/to/rh-historical-reconstruction-v3-1.zip
```

To inspect or rerun an individual check, extract the nested v3 archive in the same working root to make the older scripts and CSVs available. The nested archive contains edition 3 and all earlier frozen reports. To replay only the exact finite computation, run the second command below without extracting the earlier archive.

```bash
python reconstruction-v3-1/replay.py --ledger
python reconstruction-v3-1/sample_window.py
```

The two characters in the finite certificate are the primitive principal character and the primitive real character of conductor four. Integer and rational interval arithmetic bound the original real functions throughout the closed interval from 4096 through 262144. The check is independent of Lean, and its finite range is explicit in the JSON receipt.

## Full source and graph

For the full replay, restore the separately distributed graph and pinned Lean source using the README and FROZEN-README in the nested v3 archive. The graph is read-only. The commands below check the release files and reconstruct the directed prerequisite paths, their type/body flags and the five inclusive dependency cones. Compare the decoded route and cone JSON with this edition's receipts. The route checker requires the extracted source blocks along with the original source ZIP. The cone checker has its own output directory.

```bash
python reconstruction-v3/check_v3.py --database analysis/results/rankings.sqlite --archive proof-comprehension-v5/.build/formal/formal-proof-sources.zip
python reconstruction-v3-1/replay.py --routes --ledger
python proof-comprehension-v3/checks/verify_cones.py analysis/results/rankings.sqlite --out cones-rebuilt
```

The graph confirms where the release uses a declaration. Historical reconstruction additionally requires a mathematical derivation with the hypotheses and normalizations used there. The source and index checks are separate from the judgments in the proofs. The reviewers belonged to the same AI team. This edition did not recompile Lean.
