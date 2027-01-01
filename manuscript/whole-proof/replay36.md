# Reproduce Review 36

From `manuscript/whole-proof` use Python 3.12 with assertions enabled, DuckDB 1.4.4, NumPy, pandas, SciPy, SymPy and Poppler's pdftotext. Allow several GB of RAM and temporary disk. Follow [the previous setup](replay35.md) and [Shore export instructions](scope-replay.md). The same historical URL cache works across reviews. Use three separate input directories.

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
python -B pins36.py "$lean" "$work/applied"
python -B cluster36.py
python -B lift36.py --cache "$work/applied"
python -B mesh36.py
python -B g36.py
python -B j36.py
python -B after36.py "$lean" "$work" "$out"
python -B later36.py "$dec" "$out"
python -B anchors36.py "$out"
python -B uses36.py "$lean" "$work" "$out"
python -B date36.py "$out"
python -B status36.py "$out"
python -B allocation36.py "$out"
python -B sources36.py "$out"
for f in after36 later36 laterdiff36 anchors36 uses36 dating36 status36 local36 optima36 whole36 pairs36 sensitivity36 holds36
do
    cmp "$out/$f.csv" "receipts/$f.csv"
done
echo "Review 36 registers reproduced"
```

## What gets checked

- [Historical verification](pins36.py) checks [100 distinct ranges](receipts/pins36.csv), target and consumer kernel edges for the 12 new comparisons and the [arXiv records](receipts/provenance36.csv). [Commit times](receipts/dates36.csv) were collected separately. The script checks agreement with the supplied records. It does not independently date a discovery. The scan test checks the pinned PDF digest and printed markers. It does not read the German argument automatically.
- For missing sources the checkers use raw GitHub URLs. The local filename in `work/applied` is the lowercase SHA-256 of the exact raw URL, with URL-encoded paths and literal slashes. Save original bytes without line-ending conversion. [The November commentary](after36.py) uses [its own pins](receipts/afterpins36.csv). [The December check](later36.py) combines hashes over ordered input paths and files, with a NUL before each raw digest.
- [Structural uses](uses36.py) and [project addresses](anchors36.py) distinguish direct calls, type mentions, forwarding, examples and missing placements. [Date recovery](date36.py) first operates on the previous 94 blanks. [The combined register](sources36.py) then adds the seven new whole uses and substitutes the dated C04 passage. A source field beginning with history-passages refers to the output of [history.py](history.py).
- [Status](status36.py) reruns the earlier local status calculation and preserves the older columns. [Allocation](allocation36.py) rechecks its two objectives by assignment. The [pair assessments](relations36.csv) supplement [the previous ones](relations35.csv). Only the numerical and bibliographic joins are automated. Read the judgments and the limits of each mathematical test in [the guide](guide36.md).

The replay checks calculations and recorded data. It does not rebuild the Lean project, authenticate every primary source, or establish independent discovery.
