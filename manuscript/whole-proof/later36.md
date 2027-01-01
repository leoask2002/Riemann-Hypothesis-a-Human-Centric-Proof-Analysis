# Where the December community edition places its citations

The [21 December 2026 tree](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/README.md#L19-L22) descends from the readable edition. Its annotations can direct a reader to earlier literature. They postdate the original proof cutoff and supply no independent historical credit. Neither the grades nor the five original paths change.

## How much does the table capture?

[REFERENCES.md](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/REFERENCES.md#L3-L10) gives a selected check. The 223 rows name 121 distinct files. The maintainers report 88 places compared, 31 places confirmed at second hand, 97 works located without a place and 7 entries without a place or comparison. A disjoint list names 118 files outside their comparison, 66 marked with a place. Every listed path resolves under `src`. Of 818 Lean files, 579 occur in neither list.

[The line comparison](receipts/laterdiff36.csv) pairs equal triples of citation string, state and ordered files first, then residual equal citation strings in table order. For the unsampled list it uses path and star. Each earlier edition is compared separately against December. Renaming a title can create a pair of unmatched rows. A path absent by its former name can survive elsewhere.

| Earlier list | Equal | Same citation, changed files | Earlier only | December only |
|---|---:|---:|---:|---:|
| Readable table | 195 | 4 | 29 | 24 |
| Compact table | 4 | 161 | 31 | 58 |
| Readable unsampled | 118 | 0 | 4 | 0 |
| Compact unsampled | 5 | 0 | 71 | 113 |

Three earlier table paths and one unsampled path in the readable edition no longer exist at those names. For compact the counts are 95 and 71. No state changed within these literal pairings.

## Check the markers independently

[The place index](receipts/later36.csv) joins [94 bibliography keys](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/docs/references.bib) to 177 recorded places. It finds 202 markers in 113 files, using 173 places from 92 keys. The two citation syntaxes account for 195 bracket and seven brace markers. Each marker matches one parenthesized place title under that key after collapsing label whitespace. The line records the key marker, which can end a multiline citation. Unregistered bracket pairs involving G, X or T are excluded. Plain prose and untagged references remain outside this count.

| December file location | Files with a marker | Markers |
|---|---:|---:|
| Comparison table | 38 | 66 |
| Unsampled list | 36 | 75 |
| Neither | 39 | 61 |

A table line in the index means the **file** occurs there. It does not certify the same passage or work. Four further rows have no tagged use under this search, one each under `heath-brown1995`, `krasula2024`, `schur1911` and `strombergsson2023`. The location page, URI and hash come from the edition's metadata including subject overrides. Printed pages appear in the place title where available. This check did not retrieve or authenticate the underlying scans.

## Two tests against the open operations

**G08 and G14.** [Table line 57](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/REFERENCES.md#L57) mentions two results. The [actual marker](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds.lean#L872-L904) selects [Coates and Sinnott (1974), Theorem 2.1, p. 157](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/docs/literature-links/places/coates-sinnott1974/places.jsonl#L1). Their recorded result annihilates twisted invariants for totally real abelian fields and odd positive twists. The later `nsmul_component_eq_zero` uses a Stickelberger bound, odd character condition and nonzero exponent to annihilate a finite cocycle component by $4X^2$. [The odd-part consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Lib/Cyclotomic/OddSha.lean#L571-L584) pays a further $4φ(N)$ to combine components. An annihilator alone leaves length uncontrolled. For any prime dividing it, arbitrarily many copies of the corresponding prime field are still killed. This tests the inference alone. [The additional detecting points](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds.lean#L1242-L1254) matter. The [odd comparison](odd-transfer.md) still leaves uniform depth and the joint plus, minus and dyadic budget to check.

**G31.** [Table line 126](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/REFERENCES.md#L126) says the work was found without a place. [The local note](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/New/Determinant/Norms/AdjointThetaLift.lean#L808-L854) now selects [Jian-Shu Li (1992), §2, Theorem 2.1, p. 184](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/docs/literature-links/places/li1992/places.jsonl#L1). The recorded inner-product integral assumes $n>2n'+4ε-2$. For fixed lift index, `exists_hasSum_rallisTerm_inner_singleLift` gives a coset sum with one nonzero constant across tame characters. [The next theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/cd181234705059a5719c24808d66945e79a23cab/src/New/Determinant/Norms/AdjointThetaLift.lean#L856-L875) turns this pairing into the adjoint composition by testing against arbitrary vectors. The marker alone leaves the dimension translation, measures and uniform normalization to verify. A single-lift identity supplies no joint choice of changing spaces, multiplicity, divisibility and signed height costs for [G31](joint-chain.md).

## Replay

Run `python -B later36.py "$dec" "$out"` on a clean archive of commit `cd181234705059a5719c24808d66945e79a23cab` from leanprover-community/riemann-hypothesis. [The script](later36.py) checks a combined SHA-256 over 1,008 inputs, including the 818 Lean files, table, bibliography and both metadata files for each key. It reads the earlier [tables](receipts/variant-references.csv) and [unsampled lists](receipts/variant-unsampled.csv) beside the script. Compare the two generated CSVs to the receipts. No compilation is claimed.
