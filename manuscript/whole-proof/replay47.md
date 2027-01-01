# Reproduce Review 47

Use Bash and Python 3.12 with assertions enabled in manuscript/whole-proof. Follow [the setup instructions](replay38.md) for DuckDB 1.4.4, NumPy, SciPy, pandas, the [Shore v0.2.1 export](scope-replay.md) and the Lean checkout at 40e56bab026552e089d7afcfeff08d2defb9c005. Use a clean checkout with Git history at that revision. Keep the previous tables in place. [The previous replay](replay46.md) explains how to rebuild them. Allow space for the 160 million references and their sparse transposes.

| Variable | Contents |
|---|---|
| lean | Root of the original Lean repository |
| work | Directory with constants.parquet, edges.parquet and decls.csv.gz. Its applied subdirectory holds historical source bytes. |
| graph | Directory containing dag38.csv from the Review 38 replay, or the root of the extracted Review 47 archive. |

In addition, place the data directory from [Shore’s tooling snapshot](https://github.com/james-shore/rh-proof-dependencies/tree/70fbb2fc21fed8de3c02d9f6df0b6067bf22e879/data) under "$work/shore/data". This is a later diagnostic source. The two removable-hypotheses TSV files must stay compressed and the two relevance-dropped TSV files uncompressed. [relevance47.py](relevance47.py) checks all four digests. The historical date cutoff applies to the source comparisons.

```sh
set -euo pipefail
out=$(mktemp -d)
python -B pins47.py "$lean" "$work/applied"
python -B roles47.py "$out" "$graph" "$work" "$lean"
python -B relevance47.py "$out" "$graph" "$work"
for calc in history product theta
do
    python -B "${calc}47.py"
done
python -B status47.py "$out"
for f in anchors picks paired pending scope flags cohorts changes crosswalk gaps local
do
    cmp "$out/${f}47.csv" "receipts/${f}47.csv"
done
echo "Review 47 tables reproduced"
```

[The source check](pins47.py) compares 323 note and range pairs, 233 distinct pinned URLs and 129 distinct file hashes with [the receipt](receipts/pins47.csv). It checks the [snapshot dates](receipts/dates47.csv) against the cutoff and the [eight arXiv metadata records](receipts/provenance47.csv) against versions, author strings, archival retrieval days and TeX hashes. Snapshot dates are recorded inputs. Missing cache files are fetched by immutable GitHub raw URL. The code also checks all eleven priority paths, plus owners, spans and masks for these twelve comparisons. A06 cites part of each enclosing declaration. A19 and A20 have masks 8 and 3 respectively. J20 meets downstream after 12 and 6 value hops.

[roles47.py](roles47.py) tests the [reading table](reads47.csv) against caller text, line ownership and value edges. [relevance47.py](relevance47.py) joins two diagnostics to the distinct bodies and route registers and checks the manually recorded local classification. The scripts can catch mismatched identifiers and counts. Source interpretation still needs human review.

[Product](product47.py), [character](history47.py) and [theta](theta47.py) tests use exact arithmetic. [The roll-forward](status47.py) carries the prior grades, checks the single local change, preserves the equality sensitivity case and compares the gaps to prior registers. Eleven regenerated tables are compared byte for byte. No Lean recompilation, independence finding or historical completeness claim follows from this replay.
