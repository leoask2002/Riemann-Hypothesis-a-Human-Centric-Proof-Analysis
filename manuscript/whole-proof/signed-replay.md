# Replaying Review 23

Use Python 3.11 or newer with assertions enabled in this directory. Follow [the Review 22 setup](address-replay.md) for the release checkout, package versions and SHA-256-verified Shore v0.2.1 exports. Set `lean` to the root of the release at revision `40e56bab026552e089d7afcfeff08d2defb9c005` and `work` to the directory containing constants.parquet and edges.parquet. Keep the applied subdirectory under that same directory. Historical files will be read from that cache or fetched from the pinned public revisions.

```sh
set -eu
out=$(mktemp -d)
python -B signed-stages.py "$lean" "$out"
python -B signed-status.py "$out"
for name in cross pairs roles status
do
    cmp "$out/signed-$name.csv" "receipts/signed-$name.csv"
done
python -B arithmetic-twenty-three.py
python -B field-twenty-three.py
python -B checks-twenty-three.py
python -B signed-source-pins.py "$lean" "$work/applied"
```

For a raw replay, first run [the address index](address-pairs.py) following its instructions and compare all address tables. The structural stage check starts from these recorded input addresses. The large pairs.csv in the local review package is the unfiltered Review 22 output. Its [SHA-256](receipts/address-digest.csv) and ordinals have not changed.

## Structural and historical checks

* [signed-stages.py](signed-stages.py) subtracts the two previous selections by exact consumer and supplier IDs. It requires every remaining pair to appear once. Letters A through Z and then lower-case letters in each line of ANNOTATIONS denote suppliers in ascending numeric ID order, local to that consumer. The assignments encode a reading of the proof. They are not deduced by the search for text.
* The [roles](receipts/signed-roles.csv) include a SHA-256 digest of each consumer span, with LF separators and no terminal newline. A name search on the final component gives possible lines. The manual limits exclude an occurrence of the tactic exact, distinguish the two projections named eq, and separate parabolic multiplication from analytic regularity. A generated or implicit use may be invisible. Thirteen inputs at nine sites have no visible occurrence and remain contextual. Repeated uses are retained as possible lines even across stages.
* [signed-status.py](signed-status.py) appends judgments to all earlier status columns and checks scope totals. [signed-source-pins.py](signed-source-pins.py) checks the [file and range digests](receipts/signed-source-pins.csv), metadata of each source TeX file, the released declaration boundaries for the [application records](applications-twenty-three-uses.csv), membership on all five root masks and seven distinct direct value references. It also compares the public problem and solution definitions and theorem statement for the attribution control. The metadata and original documents require interpretation. Hashes alone cannot establish authorship or mathematical adequacy.

## Mathematical checks

| Script | Checks |
|---|---|
| [arithmetic-twenty-three.py](arithmetic-twenty-three.py) | 1,764 kernel and image models with free and torsion parts, 240,900 local cyclotomic and dyadic tests |
| [field-twenty-three.py](field-twenty-three.py) | 178,200 numerical rank-four comparisons, 1,300 enlarged odd sums, 324 budget absorptions and 4,599 trial orders |
| [checks-twenty-three.py](checks-twenty-three.py) | 3,315 determinant exponent tests, 27,972 rounded composition tests, 4,000 signed frame identities including 500 breakpoint checks, six changes of trace basis |

The frame comparison gives 2,422 strict decreases in the budget parameter and 1,578 equalities in the seeded rational controls. The script preserves the failed height test outside the hypotheses. It checks the affine intervals of the cutoff function at sample points. Monotonicity and concavity of the logarithmic penalty follow analytically. For positive $v$ and $H$ the log term $v\log(1+H/v)$ has derivative $\log(1+H/v)-H/(v+H)>0$ and second derivative $-H^2/(v(v+H)^2)$. It extends continuously at zero. At $H=0$ it vanishes. None of these controls establishes an arithmetic realization, validates a proof by finite sampling, or runs the Lean kernel.

The standard project verification is run separately with `python -B scripts/verify.py` at the repository root. The supplementary scripts above require the external data and are separate from that standard check.
