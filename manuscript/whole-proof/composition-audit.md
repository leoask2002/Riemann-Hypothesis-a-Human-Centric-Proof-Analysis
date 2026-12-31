# Which applications and combinations occur in the five proofs?

**The five-step reading is complete at its defined scope. The independent whole-proof inventory is open.** Of the 761,638 previously queued declarations, 3,659 now have a bounded reading, an application shape or a check of one argument. That leaves 757,979. The [historical comparisons](second.md) use a separate denominator of 65 recorded operations. A declaration can contain several substantive operations or none.

## Start at the five exports

The [reading register](receipts/readings.csv) gives every source span, earlier ID, nearest downstream declaration and local reading at archived distances zero through five from any export. The six layers have 5, 11, 6, 6, 15 and 110 members. Distance uses the original declaration graph. These are not all paths of five raw kernel references.

* Of 153 declarations, 25 have endpoint readings, eight have prior common readings, and 11 were anchors or other previously scoped cases needing further interpretation. Two model readers separately assessed all 109 cases still queued, eight at distance four and 101 at distance five. [A](five-a.md) and [B](five-b.md) agree on 108 role labels. Their [first](five-a.csv) and [second](five-b.csv) descriptions are retained. At 546585 the definition constructs a proposition by specializing Row0b to IsRecT. Both the defined term and its role as a contract matter. Agreement on a coarse label does not verify the full mathematical content.
* The selected 148 successor pairs were all found among 2,146 cross-owner reference records within the radius. There are 141 direct named pairs, three found via generated declarations and four supported only through shared auxiliaries. At 35632 the archived successor is 35653. The supporting reference uses the shared proof of WDRep.sp, raw 67163 to 67173. The named construction instead feeds WD.lpSp at 35680, raw 87495 to 87496, which enters recTExists at 546375. [Source lines 266–283, 376–380 and 497–499](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/MonodromyZeroOfWeilDeligneRepClassIff.lean#L266-L499) and the raw edge table distinguish the uses. A nearest successor alone is unsafe as an attribution rule.
* At 543958, the closest nested candidate, tLift_of_tools_k takes tools_holds_k together with the result of applying hgtEx_of_k to stab2Cpt_k. The next question is which tools and which height estimate have to coexist. This composition crosses the five-step boundary. A local reading can identify that obligation without settling the provenance of its suppliers.

## What the literature package contributes at J09

[MainConclusion lines 7–11](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean#L7-L11) uses the same row proof twice in the three-field literature package and again for the window. Between the two copies comes recTExists. In [the receiving declaration](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L810-L813) two different questions arise. Which hypotheses are passed syntactically, and which can reach a projection in this file?

[All 195 theorem bodies](receipts/literature-inputs.csv) with argument O in that file have four direct field occurrences and [312 named calls](receipts/literature-calls.csv) passing O. For every occurrence of the standalone token O the checker requires a projection or a call to a previously recorded theorem. The retained field sets are **upper bounds**. A call whose result is passed to an ignored parameter can be excluded by inspecting the actual consumer.

| State | Theorems |
|---|---:|
| O absent from body | 152 |
| Argument passed, no path to a field | 30 |
| Apparent field use stopped at an ignored input | 2 |
| A field use remains possible | 11 |

The two stopped cases are 556403 and 556404. The fourth argument in LitCharCrys goes to a proof that uses only three inputs in ModularityOfHyps. Other exclusions are the eleven unused inputs after the first in LlOf, and particular inputs in SOfStar and SPairs. The [reading](five-a.md) records the source locations. Fourteen individual call occurrences were excluded. The 184 cases without a surviving field agree with both Shore removable-binder flags. This agreement does not establish that the eleven remaining uses are logically indispensable.

The three [package constructors](receipts/literature-fields.csv) assign 60, 53 and 28 fields. Pairwise intersections of their written expressions have sizes 20, 2 and 2. One expression occurs in all three. Thus 141 assignments give 118 distinct written expressions. The apparent missing q12 is a theorem ignoring its receiver. Counting field labels as distinct historical premises would overstate the evidence. The open J09 task remains a signed uniform estimate for the moving field, carried to this same endpoint.

## Testing membership in the older pair inventory

[The archived declarations](../../backwards-audit/) contain one selected consumer for every non-root. Their IDs, names, files, lines, masks, distances, successors and status agree on all 807,003 rows with the prior reading. Of 806,998 selected pairs, 776,886 have a direct named reference in the second projection (15,383 type only, 751,349 body only, 10,154 both). Another 7,700 have a generated, unshared reference, 20,592 have only shared references and 1,820 lack corroboration under this test. The complete old edge file was unavailable. We use only the archived successor or an explicit old pair record to establish membership. The second projection supplies the role.

| Role | Already scoped | Added with archived successor and matching direct reference | Membership unconfirmed |
|---|---:|---:|---:|
| Theorem body returns a named proof | 1,117 | 37,784 | 4,196 |
| Statement is a named proposition | 1,124 | 10,123 | 11,588 |
| Outer theorem in an application | 0 | 3,079 | 311 |
| Other theorem supplied in an application | 1 | 5,711 | 3,664 |
| Total | 2,242 | 56,697 | 19,759 |

The 2,242 are a subset of the 2,292 older dispositions. The 56,697 include eight earlier example-only entries. No credit is taken for 19,759 pairs whose old membership remains unknown. A further two named proposition suppliers are imported and one argument is the imported theorem trivial. There is no older project pair for these. **58,989 of 8,197,645 pairs now have a recorded role at these scopes. 8,138,656 remain.** The new labels are structural. They do not claim 56,697 newly understood mathematical inferences.

## Isolating nested applications

The filter takes a theorem with $n\ge2$ distinct value references and a kernel value tree of size $2n-1$. It then requires no sharing, theorem inputs, a single source assignment, and a body built from names and parentheses, optionally prefixed by “by exact”. Each token must match a single raw theorem name or suffix among the references, with no repetition or omission. These checks corroborate a written application tree against its kernel reference set. They do not compare against a separately decoded kernel expression tree.

Of 4,073 screened bodies, 3,390 pass, with 12,767 inputs. There are 3,137 flat and [253 nested applications](receipts/nested.csv). Depth two accounts for 203, depth three for 38, depth four for ten and depth five for two. The [683 rejections](receipts/rejected.csv) include 416 with non-theorem inputs, 243 syntax exclusions, 17 ambiguous command boundaries, five count differences and two unresolved name matches. Other expression forms, implicit compositions in flat applications, repeated inputs and dependencies inside definitions still require review.

* [G08](nine.md) contains a two-level example at 673388. The outer result 673392 takes the comparison constructed by 673426 from 673387. The signs on the six arrows are $+,-,+,+,+,-$. Duality is supplied separately. The earlier Mayer–Vietoris application witnesses signed transport only. Uniform dyadic length and the required pair of arithmetic comparisons remain open.
* G17 at 514617 is flat. Supplying hostOfField to supplyOfAdmOf still imposes the common-host condition. Depth cannot measure mathematical novelty. [The five unresolved reconstructions and six overlapping connections](priority.md) all remain open, including G31's global signed comparison on the moving family.

For the declaration queue, the 109 additional readings take priority. Of 3,390 application bodies, 12 already had earlier coverage and three overlap these readings. This leaves 3,375 additional syntax checks. Another 175 distinct rows receive only the O-argument check. Named statements alone do not dispose of their proofs. The resulting total is $761638-109-3375-175=757979$. Earlier anchor-only entries remain subject to further review.

## Reproduce and falsify

Use [the inventory commands](reproduce.md) through the review step and the pinned Shore checkout in [the priority replay](priority-replay.md). Keep the same shell variables. Enable assertions and use distinct output directories. The generated applications.csv below is a syntax table. The checked-in [applications.csv](applications.csv) is an earlier historical register.

~~~sh
set -eu
new="$work/composition"
mkdir -p "$new"
python -B "$p/successors.py" "$work" "$out" "$new"
python -B "$p/compositions.py" "$work" "$out" "$new" "$work/lean/src"
python -B "$p/radius.py" "$work" "$out" "$new" "$work/lean/src"
python -B "$p/composition-check.py" "$new"
python -B "$p/second.py" "$out"
python -B "$p/reuse.py" "$out" "$new"
python -B "$p/second-pins.py" "$work/lean" "$work/second-sources"
python -m pip install sympy==1.14.0
python -B "$p/secondary-tests.py"
for f in successors.json compositions.json radius.json radius.csv readings.csv nested.csv rejected.csv literature-inputs.csv literature-calls.csv literature-fields.csv reuse.json
do
  cmp "$new/$f" "$p/receipts/$f"
done
~~~

The new runs agreed byte for byte on all CSV and JSON outputs. The five Parquet tables agreed in both directions under EXCEPT ALL. Use updated-queue.parquet for current dispositions, pair-roles.parquet for the old membership test, arguments.csv for call positions, and radius-edges.csv for direct and shared references. The additional historical source test hashes whole files and exact LF-delimited line spans in the nine listed source notes. It does not certify the readings, authorship or independence. The mathematical checks use exact small examples and separate proofs. No complete Lean rebuild or independent human replication is claimed.
