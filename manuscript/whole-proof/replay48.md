# Reproduce Review 48

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay47.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |
| graph | Directory containing dag38.csv from the Review 38 replay, or the root of the extracted Review 48 archive. |

Run the commands at the Review 48 revision. The earlier comparison tables and registers are inputs. The original Shore graph and the external primary-source cache use the same paths as before.

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins48.py "$lean" "$work/applied"
python -B roles48.py "$out" "$graph" "$work" "$lean"
python -B compare48.py "$out" "$work" "$lean"
for calc in blind split dual chain
do
    python -B "${calc}48.py"
done
python -B status48.py "$out"
for f in anchors selector paired pending alignment declarations changes crosswalk pairs gaps local focus
do
    cmp "$out/${f}48.csv" "receipts/${f}48.csv"
done
echo "Review 48 tables reproduced"
```

[The source verifier](pins48.py) checks 112 note and range pairs, 76 distinct URLs and 33 distinct file hashes against [the digest register](receipts/pins48.csv). It checks all eleven priority routes and the target and consumer addresses of [eleven comparisons](receipts/crosswalk48.csv). J20 has a downstream consumer. The three [archived TeX records](receipts/provenance48.csv) supply author strings, exact versions, dates and hashes. We normalize the duplicated comma after Pandey and TeX accents. [Commit dates](receipts/dates48.csv) are recorded inputs. Cache misses use pinned GitHub raw URLs. Mathlib attribution relies on source file headers.

[The fresh comparison](compare48.py) hashes the frozen CSV, checks ranges and uses direct owners only. [The PB.Inputs replay](roles48.py) checks original caller and target hashes and value edges, decodes the five conjunction groups, and rebuilds 67 sites from the reading table. The selected roles are interpretations. The script cannot certify that an argument is logically necessary. [The reconciliation](status48.py) checks previous counts and the two changes to the local register. Run the comparisons against this revision because later evidence can expand the application files.

[Character and contraction checks](blind48.py), [the good-prime calculation](split48.py), [the inertia calculation](dual48.py) and [the shifted and twisted minors](chain48.py) use exact arithmetic. The point enumeration uses polynomial bases modulo irreducible quadratics and cubics, independently of the twisted fixed-point counts. These are checks of the supplied proofs. They cannot establish the imported geometric theorems, a complete historical inventory, independent authorship or the correctness of all Lean paths. Twelve generated tables are compared byte for byte. No full Lean build is included.
