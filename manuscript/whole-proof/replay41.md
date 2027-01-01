# Reproduce Review 41

Use Bash and Python 3.12 from `manuscript/whole-proof` with assertions enabled. Install DuckDB 1.4.4, NumPy, SciPy and SymPy as in the [earlier setup](replay38.md). Keep the preceding reviews in their repository locations. [Review 38](replay38.md) reconstructs the graph and main historical registers. [Review 39](replay39.md) reconstructs the 64-body register and the 30 direct meetings before [Review 40](replay40.md) builds the last-input inventory.

| Variable | Contents |
|---|---|
| lean | Original leanprover-community/riemann-hypothesis checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | [Shore v0.2.1 exports](scope-replay.md) and the applied subdirectory containing historical source files |
| w | Archive root or directory containing [dag38.csv and joins38.csv](receipts/index38.csv) from Review 38 |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins41.py "$lean" "$work/applied"
for calc in ranks41 powers41 chain41 volume41 arithmetic41
do
    python -B "$calc.py"
done
python -B status41.py "$out"
python -B roles41.py "$out" --graph "$w"
for f in changes41 extra41 extra-pairs41 gaps41 roles41 further41 pending41
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 41 registers reproduced"
```

## Expected results

- [Source checks](pins41.py) reproduce [370 note and span pairs](receipts/pins41.csv), **319 unique ranges and 200 file hashes**. [Four revision dates](receipts/dates41.csv) bound the applications. Three archived TeX sources have [version metadata](receipts/provenance41.csv). The date in their application row is the recorded retrieval date. [The reader](second-pins.py) uses the pinned checkout and caches historical files by SHA-256 of the raw GitHub URL. Supply those bytes if offline.
- [All 21 comparisons](receipts/changes41.csv) have both source passages, a target and a consumer. The Shore query checks a value reference and path mask 31 at both ends of each of 13 different edges. The role tables use the smaller pinned graph, in which some references concern types alone. No byte check establishes authorship, priority or independent derivation.
- [Flags](ranks41.py) give 285 passes among 340 pairs through dimension four, 35 partial deficit comparisons, three fixed configurations and two obstruction tests. Exterior products and an independent assignment test use exact arithmetic.
- [Powers](powers41.py) compare 2,054 powers on 31,606 basis elements by the coproduct recurrence and finite differences. They test 260,167 cyclic product defects, 14,192 divisibility cases, four containment failures, 73,392 signed recursion steps and 6,144 doubling-only cases.
- [Cutoffs](chain41.py) check 3,444 weight and cut choices, 103,320 scalar tests and 1,632 host coefficients. [Jets](volume41.py) check 15 examples and 3,600 level choices. Floating-point comparisons are diagnostics. The arguments for all levels are in the notes.
- [Arithmetic](arithmetic41.py) checks 65,536 binary families, 2,487 module-generator pairs, 576 vector pairs over the field of five elements and 28,224 over the field of thirteen. Omitting any one quaternion row misses 32 and 288 pairs respectively.
- [Source accounting](status41.py) adds 12 previously unread bodies and two G31 model comparisons. It checks the pair records and [withholding rules](receipts/gaps41.csv). [Input validation](roles41.py) checks the graph hash, each pair, both edges, roles, names, mask and links. The [172 skipped combinations](receipts/roles41.csv) have 15,981 path pairs. [The further 53](receipts/further41.csv) have 1,242,521. The [remaining 105](receipts/pending41.csv) have 60,350. The 123 distinct edges in the two readings comprise 48 applications, 28 relays, 15 projections, 12 unused in the indicated branch, 11 type occurrences, six definitions and three bundles. These are manual labels checked for consistency at each caller.
- The final loop compares seven generated registers byte for byte. The proof checkout, earlier source bytes, Shore data and Python environment remain external inputs. This replay includes neither a Lean build nor an independent full-path inventory.
