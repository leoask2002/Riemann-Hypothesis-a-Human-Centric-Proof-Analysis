# How much of the G31 and J20 route did a fresh reading recover?

I gave another model instance only the proof checkout and five seed intervals. They were SizeData₂, ChainTied, key_minor_dvd, proposition_size_bound and zero_free_all_of_green_v_win at the [pinned locations](priority26.md). It wrote the [scope rule](protocol44.md) before examining the release. Its [163 observations](blind44.csv) and [source report](blind44.md) are frozen as submitted, including the mistakes below. The comparison program pins their bytes. This is a check against anchoring on the existing list. The seed choice was informed by that list. The exercise is neither a human review nor a complete independent inventory.

## Results with the exported dependencies

The [comparison](compare44.py) checks all 249 distinct ranges in the release. Of these, 202 lie inside one declaration with a direct source attribution in Shore, giving 110 different declarations. A further 21 ranges overlap several such declarations. All these owners carry mask 31. The other 26 ranges have declarations in the larger release index outside the five export paths. The [span register](receipts/blind-spans44.csv) lists them. Even the final two rows of the independent reading, 162 and 163, belong to this last group. The application at [MainConclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean#L7-L14) and the exported roots must be distinguished. The independent reader followed the theorem for every character into a further RH implication. The fact that it appears at the end of the file does not put that implication on the pinned paths.

The following categories partition the **163 readings**. They are observations of varying sizes. Some repeat a target with a different consumer. The [row comparison](receipts/blind-paths44.csv) records the exact identifiers in the direction caller to prerequisite. Bit 1 is type and bit 2 is value. An edge in an enclosing declaration does not locate an invocation within one particular line of that declaration.

| Relation | Rows | Meaning |
|---|---:|---|
| Direct value | 103 | Both ranges have single owners. In 11 the reference occurs in the type too. |
| Same declaration | 21 | Within a single proof or statement. Separate local steps require reading the text. |
| Several owners with an edge | 21 | The candidate column lists caller, target and flags for each direct edge. At least one per row is a value edge. |
| Outside export paths | 16 | At least one interval is outside. Keep as controls or alternate uses. |
| No forward dependency between owners | 2 | A later application brings separate ingredients together. |

The broader intervals matter. For example, in row 126 [three definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L41-L49) share the quoted span. The [caller](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/SupplyChi.lean#L8-L16) accepts VWinAt ψ 401. VWin quantifies that condition over ψ. The kernel edge is to 88183, the individual condition. It does not spend all characters at that point.

## Correcting rows 085 and 122

1. **085.** The [record](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Hyps.lean#L22-L27) stores hEx. The [design call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean#L32-L52) accepts an argument with that role. The latter theorem is proved for any such argument. It does not read the field out of the record. [goal_of_shape_of_hyps](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ShapeOf.lean#L24-L32) applies a variable theorem to the field h.hEx. The [plug](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopPlug.lean#L12-L15) supplies the design theorem to the quantified implication. Thus the first use of the field and the construction it eventually feeds occur on different arms of this application.
2. **122.** The [rRows field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Hyps.lean#L62-L65) refers to [SelectionDefiniteRows DR](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CountsIrreducibilityConstants.lean#L90-L93), with DR a parameter. The [specific definite-side condition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/DefiniteSideCondition.lean#L25-L35) first enters this application in the type of the supplied record at ShapeOf line 24. Lines 27–29 unpack rRows and retain the definite conjunct while projecting the realization bounds. A dependency from the generic field to this particular argument would reverse the specialization.

[Six checked edges](receipts/binding44.csv) give the missing applications at field granularity. Both explicit projections occur as value dependencies of 145496. The later caller 245508 cites both the quantified implication and the design theorem. The raw two failing comparisons remain in the register. The same logic explains why a minor estimate upstream of **one** record construction cannot alone be the source of the whole period estimate.

## Newly visible passages

Compare the 159 distinct target ranges with release links in earlier Markdown in this directory, using literal line intersection in the same pinned file. There are 128 overlaps. Separately 21 target ranges intersect an earlier target in a local application CSV, and six intersect a target in the Review 43 whole-use register. These three counts overlap. They measure addresses, without certifying that the previous reading captured the operation. In the opposite direction a missing intersection can reflect another citation format, an earlier use under another name or material outside this directory.

[The remaining 31 ranges](receipts/blind-gaps44.csv) include 10 off the exported paths and **21 on them**, 16 with one owner and five with several. None of the 31 has a prior target hit in either of those two CSV tests. The on-path review queue is as follows.

| Rows | Question for historical comparison |
|---|---|
| 035–037 | Where are uniform thin bounds and the three character values used with the same phase weights and node sizes? |
| 063–064, 143 | How is the leading term retained under Frobenius and segment reindexing, with the same minor? |
| 078, 081, 085 | How are thresholds and weights specialized to one selected family before the existence call? |
| 119–121, 123 | Which conjunctions survive the family quantifiers and which are projected out? |
| 102, 144–147, 150–152 | How do exceptional primes, the selected characters, signed gap and omitted norms survive a single cutoff? |

These are review questions. They do not add 21 distinct methods to 65. Decompose the shared spans first, identify the local uses, compare them against the recorded methods and only then decide whether the denominator should change.
