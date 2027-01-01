# Reproduce Review 35

Start in `manuscript/whole-proof`. See [Review 34](replay34.md) for the local inventory and [Review 27](replay27.md) for the traversal. Use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy SymPy and Poppler's pdftotext. Allow several GB of RAM and temporary disk.

| Variable | Required contents |
|---|---|
| lean | Git checkout of leanprover-community/riemann-hypothesis at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | The two [Shore v0.2.1 exports](scope-replay.md) and the applied historical cache |

The [source checker](pins35.py) uses the [same URL cache](second-pins.py) in the applied subdirectory of work. For each missing historical file it requests the pinned raw URL. Alternatively save the exact bytes from the named commit without line-ending conversion, using the SHA-256 of that raw URL as filename. Use URL encoding for the path, with slashes left intact. [Snapshot dates](receipts/dates35.csv) are supplied separately. The script checks agreement with the table, without independently recovering git history.

```sh
set -eu
out=$(mktemp -d)
python -B pins35.py "$lean" "$work/applied"
python -B analytic35.py --cache "$work/applied"
python -B arith35.py
python -B chain35.py
python -B field35.py
python -B status35.py "$out"
python -B sources35.py "$out"
for f in status35 local35 whole35 pairs35 sensitivity35 holds35
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 35 registers reproduced"
```

## Expected results

- [Line hashes](receipts/pins35.csv) cover 137 article and range combinations, 99 distinct ranges and 44 distinct file hashes. The 19 comparisons reach 13 distinct direct value edges at 12 labels. A19 and J25 have root mask 8, A20 has mask 3 and the others have mask 31. See [the root ordering](paths.py). The catalogue and Shore use different declaration numbers. The check resolves each endpoint by pinned file and enclosing line interval.
- The [analytic replay](analytic35.py) checks two [PDF blobs](analytic35-pdfs.csv), 11 page markers, 455 moments, 198 finite transform pairs and 8,192 dilation identities. The [arithmetic replay](arith35.py) includes 3,456 resultant cases, 3,816 valuation checks, 8,100 exclusions and 1,065 large-order tests. The [prime-level replay](chain35.py) tests 101,088 assignments in 270 cases. The [field replay](field35.py) checks 2,079 capacity intervals and 13,777 selector cases. An earlier layer suffices in 3,036 of the latter.
- [Status](status35.py) regenerates the earlier registers before changing the two second-use counts. Review 34's [J20 correction](receipts/reassigned34.csv) applies to earlier comparison pointers. Earlier columns remain archival. The latest main columns end in 35. The junction grade field is empty by design. Count junction applications using the whole-count field. G07 is excluded.
- [Source review](sources35.py) rebuilds the Edition 16 crosswalk using [history.py](history.py), joins each whole application by ID and URL and recomputes the [resource tests](receipts/sensitivity35.csv). An origin beginning with history-passages refers to the generated CSV from that script. The [pair notes](relations35.csv) are judgments supplied to the join. The arXiv month hint uses the ID only. A byte comparison verifies transcription and calculation. A person still needs to check authorship, version, scope and dependence.
- [Four source records](receipts/provenance35.csv) use archived TeX with arXiv revision and retrieval date. The Dang entry strips an extraneous prefix in one metadata author field and checks the author in the actual TeX. The [Calegari–Dimitrov–Tang source](receipts/snapshot35.csv) is the exact flattened TeX snapshot. The arXiv version is unspecified. The older Cascudo–Cramer–Xing assessment remains an inherited reading. Its PDF and the Crossref metadata query for D07 returned HTTP 403.

The main and local counts, narrower tests and pooled access scenarios are different calculations. No script infers historical dependence, verifies the complete mathematics, replays the authors' discovery sessions or recompiles the proof.
