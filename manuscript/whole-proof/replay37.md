# Reproduce Review 37

From `manuscript/whole-proof` use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy, SymPy and Poppler's pdftotext. Allow several GB of RAM and temporary disk. Follow [the previous setup](replay36.md) and [Shore export instructions](scope-replay.md). The same historical URL cache works across reviews. Use three separate input directories.

| Variable | Contents |
|---|---|
| lean | Original leanprover-community/riemann-hypothesis checkout at 40e56bab026552e089d7afcfeff08d2defb9c005 |
| work | Two original Shore v0.2.1 exports and the applied historical cache in its applied subdirectory |
| dec | Clean tree of the same public proof repository at cd181234705059a5719c24808d66945e79a23cab, for retrospective citations only |

The December tree may be obtained with the following commands in a clone that has this revision. Set `proof` to that clone.

```sh
dec=$(mktemp -d)
git -C "$proof" archive cd181234705059a5719c24808d66945e79a23cab | tar -x -C "$dec"
```

Return to the whole-proof directory for the replay.

```sh
set -eu
out=$(mktemp -d)
python -B pins37.py "$lean" "$work/applied"
python -B frame37.py
python -B g37.py
python -B orbits37.py
python -B lift37.py
python -B v37.py
python -B citations37.py "$lean" "$work" "$dec" "$out"
python -B owners37.py "$work" "$lean" "$out"
python -B status37.py "$out"
python -B allocation37.py "$out"
python -B sources37.py "$out"
for f in citations37 citlinks37 cittails37 owners37 reach37 index37 focus37 projection37 partition37 bypass37 status37 local37 optima37 whole37 pairs37 sensitivity37 holds37
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 37 registers reproduced"
```

## What the checks cover

- [Source ranges](pins37.py) check 103 pairs of a record and a range, 83 distinct addresses in 37 files. [Repository dates](receipts/dates37.csv) are commit metadata. [Article versions](receipts/provenance37.csv) come with retrieval dates for the TeX copies. The original submission dates require separate verification. The source cache uses SHA-256 of each exact raw URL as described in [the earlier replay](replay36.md). The two project files for V20 are read from the repository. Exact byte and line hashes are in [the range table](receipts/pins37.csv).
- [The frame calculation](frame37.py) checks ranks, padding and small flags. [The prime and kernel calculation](g37.py), [local coefficient action](orbits37.py) and [conductor calculation](lift37.py) test finite arithmetic independently of the cohomological argument. [The displays](v37.py) check the denominators and arithmetic of the examples.
- [The December comparison](citations37.py) reads the later tree and checks original reference pairs. Use [the preceding replay](replay36.md) to regenerate the November and December indices from scratch. [The five paths](owners37.py) use the original graph, including definition blocks. Allow several GB of free memory. The three large outputs direct37.csv, paths37.csv and sites37.csv are compared by row count and digest through [the index](receipts/index37.csv). They are also supplied in the review archive.
- [Status](status37.py), [distinct-address allocation](allocation37.py) and [source sensitivity](sources37.py) carry forward earlier decisions, add the nine comparisons and use [the new pair assessments](relations37.csv). The 17 regenerated registers are compared byte for byte. Keep earlier registries, code and project files in their original relative positions.

Reproducing counts leaves the mathematical proofs, authorship, historical context and independence judgments for review. No new Lean build or proof of the cohomological size bound is part of this replay.
