# Edition 3.3 · evidence and replay

The archive includes the versioned mathematical notes, the complete 100-row ledger, pinned dependency routes, code, computational data and both immutable edition 3.2 archives. The SHA-256 in the delivery receipt identifies the archive supplied. From an extracted copy, use Python 3.10 or later:

```text
python reconstruction-v3-3/bundle33.py --verify /path/to/rh-historical-reconstruction-v3-3.zip
```

The verifier extracts into a new temporary directory, checks the manifest and both predecessor archives, rebuilds all dispositions and runs the finite calculations. The retained routes record every type/body edge from each checked declaration to each of the five exports and the deliberate absent-route controls. Rebuild those from the project’s original compiled SQLite dependency database and pinned source index by running:

```text
python reconstruction-v3-3/replay33.py --graph --ledger
```

With the original project, run the ledger generator after any intentional scope change. The archive verifier regenerates it automatically. For fresh modular and class-group computations use PARI/GP 2.19.1:

```text
python reconstruction-v3-3/replay_gp.py --gp /path/to/gp
```

The verifier also reruns the split-prime unit reductions for the degree-57 class-number bound. They yield 55 unit pivots and one pivot of valuation one. A second implementation evaluates the exact integer minor in that review and reduces it to 152 modulo 361. The PARI runner rebuilds both cubic class-group certificates, the trace matrices, the three prime-level exclusions at 103 and the composite-level witness. Its stored receipt fingerprints the output from each script. The notes specify the hypotheses used to translate those computations into trace inequalities. The independent trace note includes a second implementation of the restricted Hecke calculation. The standard-library Python verifier recomputes the marked determinant valuation and ordinary kernel rank from the saved exact residue matrices. It also tests the ordered split cocycle in residue characteristic two, the inert sign for prime-power cyclic modules, and the finite-window inequalities. These numerical checks cover the named controls. The mathematical conclusions use the full derivations, primary sources, and hypotheses on the accompanying pages.
