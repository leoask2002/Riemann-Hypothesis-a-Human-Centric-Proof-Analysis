# Replaying Review 25

Use Python 3.11 or newer with assertions enabled and a C++17 compiler. Start in manuscript/whole-proof. Follow [Review 22](address-replay.md) for the pinned release, Shore v0.2.1 and dependencies including DuckDB 1.4.4. Set lean to the checkout at 40e56bab026552e089d7afcfeff08d2defb9c005, work to the directory with the two Parquet files and index to the directory containing pairs.csv from address-pairs.py. In the review ZIP the index is at its root. For a source-only checkout generate it using the earlier instructions. Use a 64-bit machine with several GB free. The [source cache](grid-replay.md) under work/applied holds unmodified historical TeX and provenance files by SHA-256 of the raw URL. The script downloads missing files by immutable revision. If raw access is unavailable the GitHub file API at the same revision supplies the same bytes. The ZIP omits the external sources, export, cache and dependencies.

```sh
set -eu
out=$(mktemp -d)
python -B nesting-arcs.py "$work" "$out"
g++ -std=c++17 -O3 -Wall -Wextra nesting-distances.cpp -o "$out/distances"
g++ -std=c++17 -O3 -Wall -Wextra nesting-verify.cpp -o "$out/verify"
"$out/distances" "$out/arcs.csv" "$out/distances.csv"
"$out/verify" "$out/arcs.csv" "$index/pairs.csv" "$out/distances.csv"
python -B nesting-readings.py "$lean" "$out"
python -B nesting-index.py "$work" "$index" "$out"
python -B nesting-extra.py "$work" "$index" "$out" "$lean"
python -B nesting-register.py "$work" "$index" "$out"
for f in "$out"/nesting-*.csv
do
    cmp "$f" "receipts/$(basename "$f")"
done
python -B flags-twenty-five.py
python -B depth-twenty-five.py
python -B nesting-pins.py "$lean" "$work/applied"
```

To check the ZIP tables against the regenerated graph also compare arcs.csv and distances.csv under out with those in the ZIP root. The [two digests](receipts/nesting-digest.csv) are part of the loop. All checks use provided tables and source text. No Lean compilation or mechanical certification of mathematical judgment is implied.

## Reading the evidence

1. [Graph construction](nesting-arcs.py) contracts paths only through project theorem helpers. [Breadth-first search](nesting-distances.cpp) regenerates the original lexicographic consumer and supplier order and queries both directions. Zero means unreachable for distinct nodes. [The verifier](nesting-verify.cpp) reads the original pair addresses and computes shortest distances by induction on the strictly decreasing IDs. Its 170,853,554 strict reachable pairs count all reachable ordered vertices once, without a consumer. The 4,880,686 queries use suppliers with a common consumer. Both computations share the contracted graph.
2. [The comparison](nesting-readings.py) uses the first two ledgers from [Reviews 22 and 23](signed-guide.md), the second [role descriptions](receipts/nesting-roles.csv) and [judgments](nesting-decisions.tsv). It checks 597 [span hashes](receipts/nesting-spans.csv) across 92 [sites](receipts/nesting-sites.csv), transitivity and exact agreement of the keys with the frozen selection. A label refers to the ordinal of a supplier in ascending ID order at one site. A dash means no disputed pairs were kept together. Context spans identify a scope, without locating an explicit token.
3. [The index](nesting-index.py) verifies every pair against two edges out of its consumer and checks adjacency independently. The [summary](receipts/nesting-summary.csv), [distribution](receipts/nesting-distribution.csv) and [overlap](receipts/nesting-overlap.csv) freeze the original selection. Earlier means 1,680, new means 3,300, outside includes the additional 36. In [the root table](receipts/nesting-roots.csv) full and body masks count paths allowing type references and value-only paths respectively. The [paths](receipts/nesting-paths.csv) include the extra consumer, retaining its original outside flag. Each row gives one edge on a shortest route. Depth is the length of that edge before contraction.
4. [Additional review](nesting-extra.py) verifies the unique maximum case, both input readings and their source spans. The two TSVs have no header and contain consumer, letter, role, first line, last line and reason. [The combined register](nesting-register.py) uses the expanded selection. Its [rows](receipts/nesting-register.csv) join by ordinal to pairs.csv and by consumer and supplier IDs to the readings. For priority rows use [the original definitions](priority-decisions.md) and [support sets](receipts/reading-pairs.csv). A disagreement includes a changed support with unchanged relation. For other rows use agreement on grouping after treating “separate” as “different”. No semantic recoding connects the two schemes. The [per-root table](receipts/nesting-coverage.csv) gives the union separately.
5. [Source pins](nesting-pins.py) check [article and range hashes](receipts/nesting-pins.csv), historical metadata and the five distinct theorem-body edges used by the eight [applications](applications-twenty-five-uses.csv). [Flag checks](flags-twenty-five.py) test finite rank and ordering statements. [Depth checks](depth-twenty-five.py) test synthetic congruence data including half-integer valuations, ties and finite residual separation. The calculations require no historical credit for the new arguments.
