# What does a first meeting leave out?

**N2 · Review 42 · 1 January 2027** · [Previous review](guide41.md) · [Reproduction](replay42.md) · [New comparisons](receipts/changes42.csv) · [All 330 readings](receipts/all-pairs42.csv)

**All 64 additional proof bodies now have a comparison with earlier work.** The 28 bodies first compared here yielded only constituent matches. **No whole-method gap closed in this review.** We also finished the 330 selected input pairs and found a way to check exactly which combinations this selection omits. **The universal thesis remains conjectural.** A historical application shows that a method was available. Establishing how a proof author or system found the method requires separate evidence.

## Progress toward zero

A first gap means no whole application at the indicated scope. A second gap means fewer than two distinct applications at that scope. An independently derived second use is a stronger requirement.

| Population | Need a first | Exactly one | At least two | Need a second |
|---|---:|---:|---:|---:|
| [65 operations](receipts/status38.csv) | **31** | 19 | 15 | **50** |
| 34 compatibility checks | **32** | 1 | 1 | **33** |
| 197 wider methods, provisional | **84** | 99 | 14 | **183** |
| [35 local candidates](receipts/local38.csv), method | **20** | 3 | 12 | **23** |
| Same 35, narrower test | **33** | 1 | 1 | **34** |
| [64 additional bodies](receipts/extra42.csv), withholding mixed evidence | **59** | 1 | 4 | **60** |
| Same 64, including provisional method | **58** | 2 | 4 | **60** |
| Same 64, entire statement | **64** | 0 | 0 | **64** |
| [12 selected meetings](receipts/meetings40.csv) | **12** | 0 | 0 | **12** |

These populations overlap. [The earlier 46 pairs](receipts/pairs38.csv) and [four additional pairs](receipts/extra-pairs41.csv) establish **zero independently verified pairs**. The independent second-use gaps remain the full denominators. J24 has one use and J26 has two at check scope. All 34 enclosing compositions still need a whole precedent.

Edition 16 gave 30 whole, 33 constituent and two trade-off comparisons through 2019, or 32/31/2 over all dates. The reconciled operation split remains **34 whole, 30 constituent, one trade-off**. G31 is the trade-off. The first gaps are A01 A03 A06 A07 A08 A12 A14 A19 A20 A21, G01 G02 G03 G04 G06 G08 G09 G13 G14 G15 G25 G31 G35 G49 G50 G51, R02 R04 R06 R07 R08.

Withholding the disputed A04/A11 source changes the operation gaps to 32/51. Also withholding the second G17 application gives 32/52. [The 208-use crosswalk](receipts/whole38.csv) still has 69 missing consumer entries. The 127 wider uses include 34 recorded dates, 82 leads, two conflicts and nine without either. [Requiring recorded dates](receipts/holds38.csv) gives wider gaps of 173/187. Admitting leads gives 93/185. The ten additional whole-method applications, including one provisional use, are separate from those 208. [The gap table](receipts/gaps42.csv) gives the withholding tests.

## What the historical comparisons establish

Of [51 comparisons](receipts/changes42.csv), 49 concern the last 28 bodies and two concern the new G31 test. We recorded the inference, its actual use, date and revision, passage, target, caller and missing conditions. The entries are model readings. Source credits, dates and proof dependencies require independent review. In particular, the date of a formal library snapshot attests availability by that date. A file credit does not establish authorship of each proof. The archived TeX rows distinguish retrieval dates from paper versions.

- [The 64-body crosswalk](receipts/crosswalk42.csv) has 105 comparisons, 95 constituent and ten whole at method scope. Five bodies retain a whole application after withholding the mixed-provenance comparison at 1271979. The comparison at 1270752 with the same paper is constituent only. Twenty-nine bodies have just one comparison of any grade, 30 have two, four have three and one has four.
- [Source reuse](receipts/reuse42.csv) reduces the 105 entries to **100 different application spans in 85 files**. Five pairs repeat a span and one other pair shares part of a span. Even disjoint spans can invoke the same argument. The two tensor lifts at 1199762 are one example. [The repeated digit-sum calculation](link42.md) in Reviews 38 and 41 is also one deduction for counting purposes.
- [Polynomial filtering at 1275416](late42.md) illustrates the difference between a nearby theorem and a comparable application. Bentkamp derives a root from annihilation. Wolosz prescribes values at eigenvalue differences and applies the polynomial to matrix units. The latter has the desired direction. Neither supplies arithmetic stabilization or separation of periods. [The theta comparisons](middle42.md) likewise preserve particular zero, derivative and norm arguments while leaving the joint construction open.

## Checking the selection against the whole reduced graph

[Review 38](meeting38.md) retained routes from the five exports to 81 suppliers. It found 120 nested and 3,174 non-nested first meetings. [The last 105 readings](receipts/roles42.csv) complete the 330 immediate input pairs for the non-nested meetings. They add 60,350 route pairs to the previous 1,258,502. [The 235 caller-input records](receipts/edges42.csv) span 58 callers and 175 inputs. Ten inputs change roles between callers. Both sides are applied in 71 pairs. At least one side is unused in the relevant branch in 23 pairs. The number of paths to a call says little about the number of operations it contributes.

An independent calculation from the graph, without the first-meeting table, tested every pair of immediate inputs. For each node let its supplier set consist of the selected suppliers it reaches. Two inputs can witness a first meeting if each has an exclusive supplier and **some** pair of exclusive suppliers has no common input at the caller. Here a common input means one reaching both suppliers. This follows directly from minimality. The test recovers the same 330 pairs and their supplier-pair counts.

| Among 11,755 pairs at 667 callers | Pairs |
|---|---:|
| Equal supplier sets | 9,147 |
| One set properly contains the other | 1,829 |
| Neither contains the other, but every exclusive pair already meets lower down | 449 |
| Can witness a first meeting here | 330 |

**A stronger observation specific to this graph.** For [each of the 11,425 other pairs](receipts/outside42.csv) a single immediate input covers the union of their supplier sets. The recorded witness is the least such input by kernel ID. In the first two cases one of the original inputs suffices. In the third case the witness is a different input. This need not hold for another proof. With input sets {a,b}, {c}, {a,c}, {b,c}, the first two fail the first-meeting test but no input contains all three suppliers. [The caller totals](receipts/screen42.csv) include 3,081 other pairs at HSChain alone. These are screening candidates. Their count does not increase the method denominator.

### Does coverage by another input make a pair redundant?

Of the 449 cases in the third group, [27 have both roles already recorded](receipts/revisited42.csv). The following grouped reading tests what the covering input tells us.

- **One at 1045955.** [The eigen record](early42.md) relays the definite base change and Weber results into separate positions. The earlier nonexistence package reaches both suppliers. Its presence does not remove those two positions.
- **Twenty-two covered by Given.** At 1173719, 1190561, 1191292 and 1197055 both sides of 13 pairs are locally unused. At 1177760 the [five comparisons](middle42.md) instead involve a relayed slope estimate. The split criterion uses it for I5, together with the underlying intersection data. The other three fields in these pairs occur in the type. At 1182353 the remaining four compare that relay with PB, two type occurrences and the Hermitian degree application. PB is actually used after core. A relay to the norms argument does not itself establish a numerical slope estimate there.
- **Two covered by VolumeTheoremX.** At 1190302 both ThmB and MeanSlope are returned. At [1195404](link42.md) only the mean survives of those two, though its proof used ThmB. Downstream projection cannot decide what the upstream proof required.
- **Two at 1268099.** [The arithmetic record](link42.md) reaches the relevant suppliers. The covolume argument also takes the arithmetic degree input together with Siegel and fan data. The chart, nonvanishing and degree obligations remain distinct.

The 27 cases illustrate why first meetings alone cannot delimit a proof inventory. The other 422 incomparable cases lack one or both role labels in the 330-pair table. In the full group of 11,425, 347 have both labels, 772 have one and 10,306 have neither. The [21,918 pairs inside 62 earlier bodies](meeting38.md) come from another projection. Do not add these populations together.

## Mathematical results to check

These are deductions on the indicated hypotheses with finite checks. There is no new Lean verification or historical credit for them.

- [The G31 frame test](margins42.md) requires **one common pair of mass distributions at every slope cut**. Pooling the cumulative counts and minimizing every weighted sum of the two quadratic errors gives an exact test for these distributions. It is necessary for matrices. For eight Gaussian source lines and four target axes the separate tests permit a lower bound of three quarters of log 4. The simultaneous bound is log 4 and is attained. At larger errors the lower value is attainable too. Sadhukhan and coauthors and Sinaga and Nair supply [earlier applications of pooling](methods42-uses.csv) solely for this new calculation.
- [The theta argument](middle42.md) supplies full complex Taylor rank. Keeping the actual integral norm in the proof replaces the key constant 1 by log(2π)/4. Tracing the supplied height constant back through the cusp estimate shows that it depends on the slope bound. With the other constants fixed, the improvement strictly decreases the explicit common bound for T2 and MeanSlope.
- [The Deligne–Ribet comparison](early42.md) lowers the sufficient auxiliary precision using the valuation of the exponent and a first-squaring correction at two. [The Hecke calculation](late42.md) shows that after the full surjectivity result, normalized averages preserve cycle evaluations at every stable rank. It cannot supply its own surjectivity premise.

## Five operations and six overlapping checks

Mathematical reconstruction remains **60/65 operations and 28/34 checks**. The historical and reconstruction tests differ. G17 has earlier method applications but its joint choices remain open. Keep [the target passages](priority26.md) and [previous tests](guide41.md).

- **G31 and J20.** The simultaneous mass test discards off-diagonal matrix information. The [common flag obstruction](ranks41.md) still applies. Construct the repeated lifts with the required multiplicities and carry both costs through the eleven arithmetic height conditions.
- **G08 and J09.** [Local primitives and descent](descent40.md) leave normalized duality and uniform identification at the shared representation open.
- **G13, J09 and J18.** [Two runs](link42.md) patch eligible places for a fixed coefficient prime. The common comparison witness depends on the attached representation. This leaves [nonvanishing at the same specialization and a single bounded integer chosen before all eligible coefficient primes](g13-a.md) open.
- **G14 and J14.** [Parity and outside multiplicities](twist40.md) leave the common inside, outside and dyadic estimates open.
- **G17, J12 and J16.** [Recovery at lower levels](descent40.md) needs one admissible host with the same pair, progression, twists, design and all-prime bound at every required scale.

## Conditions for extending the paper's claim

A second reader should inventory each pinned path independently, including the nine definitions, later interactions and computations with few project theorem inputs. For each actual inference, record which choices must agree, try a replacement that breaks it, then find an earlier application with comparable hypotheses. Trace derivations before crediting independence. Reconcile additions and disagreements against the old inventory, retaining failures and rerunning the counts without disputed evidence. This sequence can be reused for another proof after redefining its exports and validating the graph tests there.

Keep [later simplifications](../assessment/variants.md), [documented discovery](../assessment/discovery.md) and [study prompts](chronology28.md) separate. Only 44 of 82 distinct study texts have selected excerpt alignments. The complete original proof conversations remain unavailable. A full historical crosswalk alone would still leave the causal account of human and AI contributions to be established.
