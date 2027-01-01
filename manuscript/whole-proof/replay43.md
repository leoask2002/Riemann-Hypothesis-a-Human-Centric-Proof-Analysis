# Reproduce Review 43

Use Bash and Python 3.12 from `manuscript/whole-proof` with assertions enabled. Install DuckDB 1.4.4, NumPy, SciPy and SymPy as in the [earlier setup](replay38.md). Keep the preceding reviews in their repository locations. [Review 38](replay38.md) reconstructs the graph and main historical registers. [Review 39](replay39.md) reconstructs the 64-body register and the 30 direct meetings before [Review 40](replay40.md) builds the last-input inventory. [Review 41](replay41.md) reproduces the prior 225 readings and 105 remaining pairs. [Review 42](replay42.md) reproduces the input readings and comparison counts used here.

| Variable | Contents |
|---|---|
| lean | Original leanprover-community/riemann-hypothesis checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | [Shore v0.2.1 exports](scope-replay.md) and the applied subdirectory containing historical source files |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins43.py "$lean" "$work/applied"
for calc in capacity43 dual43 host43 stationary43 prime43 units43
do
    python -B "$calc.py"
done
python -B uses43.py "$out" "$lean"
python -B status43.py "$out"
for f in changes43 consumers43 consumer-pins43 gaps43 pairs43 whole43 wider43
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 43 registers reproduced"
```

## Expected results

- [Source verification](pins43.py) checks [178 reference and range pairs](receipts/pins43.csv), 137 distinct ranges and 72 file hashes. [Two dated revisions](receipts/dates43.csv) and [eleven version records](receipts/provenance43.csv) identify the source snapshot and archived papers. The [reader](second-pins.py) caches historical sources by SHA-256 of the raw GitHub URL. Supply the exact bytes if offline. For archived TeX the date column gives the retrieval date. For Mathlib it gives the checked revision date. Neither date identifies the earliest discovery.
- Thirteen comparison rows have application and source spans. The Shore data identify seven distinct value edges with mask 31 at both ends. The two C02 uses instead refer to release source outside these paths. The program checks these as text only. [The G17 note](host43.md) retains one inherited PDF comparison that could not be retrieved again. Replay does not certify that PDF.
- [The frame test](capacity43.py) independently computes maximum allowed matching sizes, compares 9,075 weighted trials with exhaustive cut minimization, and checks 8,550 nonzero constructions. It tests 496 frame sizes. The partial-sum construction uses rational coefficients before taking square roots, then numerical orthogonalization. The printed norm failure, repaired spectra and error thresholds use exact arithmetic.
- [Strict cohomology](dual43.py) gives 56 small finite models with marked subgroups. [The tower](host43.py) gives 1,248 stabilizer tests, 240 exceptional cases, 256 block checks, 210 matrix tests and twelve length gaps. [Kernel comparison](stationary43.py) enumerates 1,600 patterns, including 1,393 equal sizes and six examples with no embedding from a cyclic group of order four into a group of exponent two.
- [Weight screening](prime43.py) checks 576 windows and 13,122 matrix-unit identities. [S-units](units43.py) enumerate 4,224 characters in the example. The 4,240-dimensional quotient has 24 retained dimensions. The ordinary-unit bound of 4,204 and the S-unit bound of 4,216 refer to the same example.
- [Downstream readings](uses43.py) checks 59 distinct spans at the proof checkout or in proof-comprehension-v3. Its book paths are relative to the repository root, at the same contents as revision b06ff6a84ac0d7c5124739227238281e86ac42fe. The script distinguishes the 32 scoped uses from the 37 unresolved entries. [Accounting](status43.py) preserves the 208 prior rows, adds two comparable C02 applications at the stated method scope and recomputes the narrower alternative. The pair count is 53 with zero independently verified.
- The loop verifies seven registers byte for byte. Repository verification is a separate regression suite. The pinned Lean sources, Shore exports, historical source bytes and Python environment are external inputs. No new Lean build, human authorship verification or independent inventory is included.
