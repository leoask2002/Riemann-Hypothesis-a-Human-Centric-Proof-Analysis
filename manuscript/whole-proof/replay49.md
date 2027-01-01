# Reproduce Review 49

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay48.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |

Run these commands at the Review 49 revision. The original Lean checkout and the Shore export remain external inputs. On cache misses the verifier retrieves source bytes by pinned raw GitHub URL. For an offline replay use the same cache, with each filename the SHA-256 of its raw URL.

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins49.py "$lean" "$work/applied" "$out"
for calc in frob contraction tie frames
do
    python -B "${calc}49.py"
done
python -B status49.py "$out"
for f in routes changes crosswalk focus pairs gaps
do
    cmp "$out/${f}49.csv" "receipts/${f}49.csv"
done
echo "Review 49 tables reproduced"
```

[The source verifier](pins49.py) compares 226 note and range pairs, 200 distinct URLs and 92 file hashes with [the digest register](receipts/pins49.csv). It verifies [four archived TeX documents](receipts/provenance49.csv) including author strings, exact arXiv versions, dates and source hashes. [Commit dates](receipts/dates49.csv) are recorded inputs. The 25 November 2026 rewrite is a comparison only. Its files are pinned separately within the digest register. The 20 November historical cutoff applies to all 52 application decisions.

The verifier repeats [the eleven priority route tests](priority26.md) on the uncollapsed graph. It assigns each of the [25 spans](receipts/routes49.csv) to its prior owner, checks that the pinned consumer has a direct reference and tests membership in all five path masks. Multiple generated declarations can occupy one span. The chosen constant must actually refer to the owner. S22 has a type edge. The check does not infer logical necessity.

[Reconciliation](status49.py) joins the three new application tables to the five earlier rows in [characters48-uses.csv](characters48-uses.csv). It verifies the prior counts, generates all unordered pairs of comparable uses within each label, and applies the stated withholding rules. Proof grouping and assessment grades are judgments. Six tables are regenerated and compared byte for byte.

[Trace and character checks](frob49.py), [contraction and power checks](contraction49.py), [sign and projection checks](tie49.py) and [frame cost checks](frames49.py) use exact arithmetic. Their finite ranges and hypotheses are specified in the four articles. The mathematical deductions are paper arguments. These checks do not build Lean, certify individual authorship or establish completeness of the inventory.
