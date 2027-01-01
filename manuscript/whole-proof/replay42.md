# Reproduce Review 42

Use Bash and Python 3.12 from `manuscript/whole-proof` with assertions enabled. Install DuckDB 1.4.4, NumPy, SciPy and SymPy as in the [earlier setup](replay38.md). Keep the preceding reviews in their repository locations. [Review 38](replay38.md) reconstructs the graph and main historical registers. [Review 39](replay39.md) reconstructs the 64-body register and the 30 direct meetings before [Review 40](replay40.md) builds the last-input inventory. [Review 41](replay41.md) reproduces the prior 225 readings and 105 remaining pairs.

| Variable | Contents |
|---|---|
| lean | Original leanprover-community/riemann-hypothesis checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | [Shore v0.2.1 exports](scope-replay.md) and the applied subdirectory containing historical source files |
| w | Archive root or directory containing [dag38.csv and joins38.csv](receipts/index38.csv) from Review 38 |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins42.py "$lean" "$work/applied"
for calc in margins42 early42 middle42 late42
do
    python -B "$calc.py"
done
python -B status42.py "$out"
python -B roles42.py "$out" --graph "$w"
for f in changes42 extra42 crosswalk42 reuse42 gaps42 roles42 all-pairs42 edges42 screen42 outside42 revisited42
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 42 registers reproduced"
```

## Expected results

- [Source checks](pins42.py) compare [452 note and range pairs](receipts/pins42.csv), **382 distinct ranges and 251 file hashes**. The inputs cover [five dated revisions](receipts/dates42.csv) and [ten archived TeX papers with version records](receipts/provenance42.csv). The date of a row from the TeX archive with metadata is the source retrieval date. The separate Arxivs comparison uses a dated revision. [The reader](second-pins.py) hashes the raw GitHub URL to locate a cached source. Supply those bytes if offline. Original proof ranges use the checkout directly.
- [All 51 entries](receipts/changes42.csv) have source and application passages plus a target and consumer. A Shore query checks **29 distinct direct value references** and path mask 31 at both ends. Masks record reachability. They cannot establish authorship or independent derivation. This test reuses the pinned graph and source locations, without building Lean.
- [The frame calculation](margins42.py) compares 9,075 weighted minima with exhaustive cut choices, 576 two-bin tests and both Gaussian constructions. At the smaller errors the minima of the joint and separate tests are four and three in units of log 4 before division by four.
- [Power differences](early42.py) check 65,520 cases and 520 minima. There are 8,320 precision tests and 3,417 failures one level lower. [Taylor ranks](middle42.py) check 15 full ranks and 30 rank losses. The numerical diagnostics compare the two line bounds at 144 choices and the explicit tower bounds at 64 choices.
- [Hecke calculations](late42.py) check 1,620 periods, 1,080 two-coset cases, 288 changes off cycles and 992 conjugations. The finite models test parts of the arguments. The general deductions are in the accompanying notes.
- [Source accounting](status42.py) adds 49 comparisons at 28 previously untreated bodies and two for the G31 model. It resolves all 105 source references for the 64 bodies to their rows, verifies IDs, consumers and grades, and checks [overlap of application ranges](receipts/reuse42.csv) at identical file revisions. A changed version or shifted path can escape that test. The program also checks [the gap table](receipts/gaps42.csv) and that none of the 46 earlier and four additional candidate pairs is credited as independently verified.
- [The pair check](roles42.py) hashes the supplied graph and reconstructs each edge. The 235 roles are 104 applications, 58 relays, 20 locally unused inputs, 19 type occurrences, 18 projections, nine definitions and seven bundles. Each manual role is checked for consistency and against the earlier reading where available. The pair test uses only the graph to select the 330 triples, then checks each triple and its supplier count against Review 40. The 11,425 excluded triples record one covering input each. The program also checks a counterexample to the single-input characterization outside this graph. Join kernel IDs in the output to dag38.csv by its node column for exact locations.
- The loop compares eleven registers byte for byte. The repository workflow is a separate regression check. The original checkout, Shore data, historical source bytes and software environment remain external to the review archive. This replay does not supply an independent human inventory.
