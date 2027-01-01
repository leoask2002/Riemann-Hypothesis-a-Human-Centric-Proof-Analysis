# Reproduce Review 44

Use Bash and Python 3.12 from manuscript/whole-proof with assertions enabled. Follow [the Review 38 setup](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, SymPy, the [Shore v0.2.1 exports](scope-replay.md) and the original Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Keep all earlier registers in place. [Review 43](replay43.md) explains how to rebuild the preceding registers.

| Variable | Contents |
|---|---|
| lean | Root of the pinned Lean checkout |
| work | Shore directory with constants.parquet, edges.parquet and decls.csv.gz. Keep historical source bytes in its applied subdirectory. |
| graph | Directory containing dag38.csv, either the extracted review archive root or the Review 38 output directory |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B compare44.py "$out" "$work" "$lean"
python -B cover44.py "$out" "$graph" "$lean"
python -B pins44.py "$lean" "$work/applied"
for calc in blocks44 bodies44 spare44 examples44
do
    python -B "$calc.py"
done
python -B status44.py "$out"
for f in anchors44 binding44 blind-gaps44 blind-paths44 blind-spans44 changes44 \
         covered44 crosswalk44 extra44 gaps44 pilot44 register44 screen44 whole44 wider44
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 44 registers reproduced"
```

## Expected results

- [compare44.py](compare44.py) pins the predeclared protocol, untouched target-only reading and report. It checks the three Shore hashes and all 249 spans. Of the 163 observations, 103 have single owners linked directly by value, 21 are internal, 21 have several candidate owners with a direct link, 16 touch declarations outside the exported paths and two lack the naive owner-to-owner reference. The test checks the [six actual edges](receipts/binding44.csv) of their common consumer. The prior comparison searches local Markdown and target columns of files ending in -uses.csv before Review 44. Reproduce at this revision to preserve that exact search universe. The resulting 31 rows track missing source intervals by that rule.
- [cover44.py](cover44.py) verifies the Review 38 graph digest, 168 source spans and the new edge readings. The 425 new readings at 54 sites include 49 additional covering inputs. All 449 incomparable pairs have two endpoint roles and a covering role. The 8,094 remaining incomplete pairs involve 2,118 distinct unassigned edges.
- [pins44.py](pins44.py) verifies [123 note and range pairs](receipts/pins44.csv), 98 distinct ranges and 51 complete file hashes. [Four revisions](receipts/dates44.csv) and [four paper records](receipts/provenance44.csv) identify the historical snapshots and dates. The reader in [second-pins.py](second-pins.py) caches source files by SHA-256 of their raw GitHub URLs. Supply the exact bytes offline. For archived papers, dates refer to retrieval of the indicated version. The tests check bibliographic metadata and bytes, leaving independent human authorship review open. The eight comparisons use five distinct on-path value edges, with G28 checked separately against the teaching definitions.
- [blocks44.py](blocks44.py) enumerates 24,624 binary patterns with splits, compares augmentation with exhaustive row assignments and checks 43,514 exact costs. It samples 300 complex unitary changes of basis and verifies the Gaussian examples and three-block obstruction. [bodies44.py](bodies44.py) runs 455 coefficient, 6,561 sign and 1,000 level checks. [spare44.py](spare44.py) tests 1,540 coefficient extractions, 1,000 level bounds and 40 Pell solutions. [examples44.py](examples44.py) checks 496 rational conjugations, 2,916 polynomial specializations, compact weights, failed shortcuts and the eight double applications. These finite tests supplement the written proofs.
- [status44.py](status44.py) retains 210 previous whole uses and adds two at wider scope. It consolidates 106 applications at additional-body scope. The 21 target ranges flagged within the five paths have their own pilot table. The loop reproduces **15** registers byte for byte. The other three CSV receipts contain external revision metadata, archived version metadata and the source hashes independently checked by pins44.py.

The pinned proof source, export data, historical files and software environment are external inputs. Repository regression tests run separately. This package does not rebuild Lean, certify the outside literature or establish independence of derivation.
