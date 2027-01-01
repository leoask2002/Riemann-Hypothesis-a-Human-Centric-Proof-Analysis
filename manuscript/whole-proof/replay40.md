# Reproduce Review 40

Use Bash and Python 3.12 from `manuscript/whole-proof` with assertions enabled. Install DuckDB 1.4.4, NumPy, SciPy and SymPy as in the [earlier setup](replay38.md). Keep the preceding reviews in their repository locations. [Review 38](replay38.md) reconstructs the graph and main historical registers. [Review 39](replay39.md) reconstructs the 64-body register and the 30 direct meetings used to select this review.

| Variable | Contents |
|---|---|
| lean | Original leanprover-community/riemann-hypothesis checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | [Shore v0.2.1 exports](scope-replay.md) and the applied subdirectory containing historical source files |
| w | Archive root or directory containing [dag38.csv and joins38.csv](receipts/index38.csv) from Review 38 |

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins40.py "$lean" "$work/applied"
python -B geometry40.py "$lean"
for calc in flag40 orbit40 lemma40 global40 twist40 descent40
do
    python -B "$calc.py"
done
python -B status40.py "$out"
python -B inputs40.py "$w" "$out"
for f in changes40 extra40 meetings40 gaps40 inputs40 routes40
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 40 registers reproduced"
```

## Expected results

- [Source checks](pins40.py) compare [277 note and range pairs](receipts/pins40.csv), 230 unique ranges and 140 distinct file hashes. [Four dated commits](receipts/dates40.csv) bound the [historical comparisons](receipts/changes40.csv). Three TeX sources also have [version and retrieval metadata](receipts/provenance40.csv). The 2611.06300 TeX copy uses its own exact Git revision with the commit date in UTC. The [reader](second-pins.py) uses the original checkout for the release and caches earlier files at the SHA-256 of the raw GitHub URL. Supply the pinned bytes in the cache if the network is unavailable. Byte tests do not establish first publication, authorship or independence.
- Each of the 20 historical comparisons has a source step, application, target and selected consumer. The Shore check requires a value reference at all 16 distinct target and consumer pairs and mask 31 at both ends of each. [The 12 joint readings](receipts/meetings40.csv) also use the calls in Review 39. The selected consumer of 1271037 takes finiteness alone. The quantitative use is the other direct call, at 1271985.
- [Geometry](geometry40.py) gives 117 shared bindings, 3,400 test points, 46,800 corners and eight equality cases. [Flags](flag40.py) give 2,843 feasible and 1,073 infeasible instances plus 1,500 larger comparisons. Exact integer matrices at sampled parameters check the constructed differentials. The mathematical proof establishes the general criterion.
- [Orbit bounds](orbit40.py) check the endpoint inequalities with integer powers and 74,088 scalar cases numerically, including 42,336 with the two stronger lower bounds. [Layer arithmetic](lemma40.py) checks 360 elementary divisor and 15,400 local cases. [The final exponent](global40.py) uses exact integer certificates and 8,960 size tests. Numerical diagnostics supplement the proofs.
- [Twists](twist40.py) check 34,986 pairs, 29,186 candidate matrices, 125 group and sign choices, 3,644 prime and window pairs and 165 factorial bounds. [Descent](descent40.py) compares 795 cyclic examples, verifies the character on all 256 units modulo 544 and checks the first nine levels of the example at two.
- [The count](status40.py) verifies the population splits and withholding rules. [The graph replay](inputs40.py) checks both input hashes, generates all last-input alternatives for each non-nested meeting and checks the path counts independently by forward recurrence and explicit backward traversal. The output line numbers refer to the original joins38 table including its header. Each last-input pair is unordered within a specified meeting. The direct and indirect columns count meeting records admitting this choice. The chosen column counts records whose stored paths use it. The short column counts records admitting this choice whose stored paths have length at most two on each side.
- All six generated registers are compared byte for byte. The reading of mathematical dependence, the validity of the new deductions and a full independent inventory remain separate review tasks. No new Lean build is part of this replay.
