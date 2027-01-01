# Reproduce Review 45

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay44.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins45.py "$lean" "$work/applied"
python -B routes45.py "$work" "$out"
for f in routes45 cuts45
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
python -B fan45.py "$work" "$lean" "$out"
python -B packets45.py "$lean"
for calc in thin45 balance45 frob45 loc45
do
    python -B "$calc.py"
done
python -B status45.py "$out"
for f in fan45 changes45 crosswalk45 gaps45 pairs45 pilot45
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 45 tables reproduced"
```

## Verification boundaries

- [The pin checker](pins45.py) rechecks [306 citations](receipts/pins45.csv) covering 225 distinct URLs with line ranges and 109 complete file hashes. It checks 34 new applications and failed comparisons, [five snapshot dates](receipts/dates45.csv), [seven author-source records](receipts/provenance45.csv), and 26 possible owner links with the 085 projection checked separately. The [source reader](second-pins.py) keys cached historical bytes by SHA-256 of the corresponding raw GitHub URL. Supply these bytes in advance for offline use. Dates for TeX identify retrieval of the specified arXiv version. Dates for library uses identify pinned snapshots. The file and bibliographic checks do not establish independent authorship.
- [The path test](routes45.py) checks both parquet hashes, builds the sparse reference graph, restricts a second traversal to value references, and compares routes from all five exports. Each record ends with the indicated caller edge. Flag bits 1, 2, 4, 8 and 16 denote type, value, literal, quotient and block. For [the cut tests](receipts/cuts45.csv), an empty alternate path denotes failure to reach the same constant with the indicated prohibition. Every retained path is checked edge by edge. The 130 rows have 105 edge-avoiding and 100 caller-avoiding routes.
- [The caller check](fan45.py) reopens all 127 on-path direct references, checks the [40 readings](calls45.txt) against owner spans and reproduces [the caller table](receipts/fan45.csv) with source digests. [The field check](packets45.py) reads files at the exact Git commit. It checks 46 record fields, six selection projections, 20 column fields, nine bounds and the definite conjunct.
- [The character check](thin45.py) compares 2,638 direct sums with the coset formula in 73 cases. It found 73 interior minima at knots and 498 slots where sharing a weight costs strictly more than independently minimizing for every top. It checks 1,135 offset changes and 720 prime support cases. The threshold equality is proved symbolically in [the note](thin45.md). Floating point values in the script are regression checks.
- [Balance](balance45.py) checks 35,328 displacements and 3,888 frequency scores including 2,780 strict improvements. It tests the principal discrepancy exactly. [Frobenius](frob45.py) checks 9,750 truncated Witt calculations and 3,057 segment calculations. [The polynomial test](loc45.py) checks 132 orders by exact coefficient arithmetic and counts projective line classes across four sets of parameters.
- [Status](status45.py) checks [the 36 comparisons](receipts/crosswalk45.csv) including two from Review 44, reconciles the earlier register and reproduces first, second and alternative counts. Eight tables are compared byte for byte. The three other Review 45 tables are citation, date and provenance inputs checked by the pin script.

This replay does not build Lean, certify all mathematical arguments, identify the original discovery prompts or establish completeness.
