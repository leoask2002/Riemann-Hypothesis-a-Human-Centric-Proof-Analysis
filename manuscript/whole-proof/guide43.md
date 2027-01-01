# Where does an earlier use survive the full inference?

**N2 · Review 43 · 1 January 2027** · [Previous review](guide42.md) · [Reproduction](replay43.md) · [New applications and failures](receipts/changes43.csv) · [Whole uses](receipts/whole43.csv)

**One wider method, C02, now has a second comparable application.** The two new uses both call the same lemma about restricting sections. The stricter test requiring an explicit use on units leaves the old totals intact. No first-use gap closed. The five priority operations now have stronger tests on their original inputs. The universal claim about the proof remains **conjectural**.

## Progress toward zero

A first gap means no comparable whole use at the stated scope. A second gap means fewer than two distinct whole uses. Evidence for a second **independent derivation** is a separate test. The populations overlap.

| Population | Need a first | Exactly one | At least two | Need a second |
|---|---:|---:|---:|---:|
| [65 operations](receipts/status38.csv) | **31** | 19 | 15 | **50** |
| 34 compatibility checks | **32** | 1 | 1 | **33** |
| [197 wider methods](receipts/wider43.csv), provisional | **84** | 98 | 15 | **182** |
| Same 197, withholding both new uses | **84** | 99 | 14 | **183** |
| [35 local candidates](receipts/local38.csv), method | **20** | 3 | 12 | **23** |
| Same 35, narrower test | **33** | 1 | 1 | **34** |
| [64 additional bodies](receipts/extra42.csv), withholding mixed evidence | **59** | 1 | 4 | **60** |
| Same 64, including provisional method | **58** | 2 | 4 | **60** |
| Same 64, entire statement | **64** | 0 | 0 | **64** |
| [12 selected meetings](receipts/meetings40.csv) | **12** | 0 | 0 | **12** |

There are **zero independently verified pairs** among [46 earlier pairs](receipts/pairs38.csv), [four additional pairs](receipts/extra-pairs41.csv) and [three C02 pairings](receipts/pairs43.csv). The independent second-use gaps are the full denominators. J24 and J26 account for all whole uses at compatibility-check scope. All 34 enclosing compositions remain open at whole-composition scope.

Edition 16 recorded 30 whole, 33 constituent and two trade-off comparisons through 2019, or 32/31/2 over all dates. The reconciled operation split remains **34 whole, 30 constituent and one trade-off**. G31 is the trade-off. The first gaps are A01 A03 A06 A07 A08 A12 A14 A19 A20 A21, G01 G02 G03 G04 G06 G08 G09 G13 G14 G15 G25 G31 G35 G49 G50 G51, R02 R04 R06 R07 R08. Withholding the disputed A04/A11 evidence gives 32/51. Also withholding the second G17 use gives 32/52. [Earlier withholding tests](receipts/holds38.csv) remain available.

## Historical checks and consumers

The thirteen new comparisons include two comparable uses at wider method scope, nine constituent comparisons and two unsuccessful theta comparisons. Several apply to deductions in this audit. They do not identify a historical source for the released composition. Authorship credits in source headers and archived metadata still need independent confirmation.

- **C02.** [Two dated proofs](cluster43.md) use equality of the direct local pullback with pullback followed by restriction. In the release, equality of the underlying sections proves equality of the units by extensionality. The source applications use the map identity for general sections. They share one Mathlib lemma. [The date test](receipts/wider43.csv) now gives 172/186 wider gaps with 36 recorded dates and 93/184 if leads are admitted. Withholding both uses restores 173/187 and 93/185 respectively. This change does not affect any operation on the five proof paths.
- **Missing consumers.** [The 69 formerly blank records](receipts/consumers43.csv) have 32 newly located uses in their own domains. Three are in release code outside the five paths. Nine are in reconstruction passages, twelve in exposition or exercises and eight in figures or controls. There remain **37 without a downstream reading** at these scopes, comprising 25 study entries, six discovery records and six variants. The historical table retains the original blanks so that a study exercise cannot be mistaken for a proof consumer.
- **G17.** [The two existing uses](host43.md) select an arithmetic object satisfying simultaneous requirements. The multiplication argument uses a family of curves with controlled gaps. Access to the original v2 source again failed with HTTP 403, so this reading retains its earlier evidence status. The rank-extractor proof requires a transpose correction to its greedy step. Contact through the earlier author group is documented. The evidence establishes neither derivational independence nor direct borrowing. A third comparison fails on an infinite set of integer lengths.

## New mathematical tests on the five priority operations

These are conditional mathematical deductions with finite checks. They have not been verified in a new Lean build. The [pinned passages](priority26.md) remain the reference for **60/65 reconstructed operations and 28/34 reconstructed checks**.

1. **G31 and J20.** [Target rank limits the simultaneous error test](capacity43.md). Removing target directions that the columns cannot span gives a necessary bound for general blocks and an exact criterion for complex matrices with one-dimensional source blocks and only the support and norm conditions. In the integral three-line example, the best guaranteed mean rises from one third to two thirds of log 4. The endpoints are attained. Two vectors printed in a frame example have squared norm 61/36. Our correction recovers the ten displayed partial spectra. Two theta applications still miss the iterated weighted transfer. The eleven height conditions and the passage from minor orders to the full period estimate must be established together.
2. **G08 and J09.** [One finite extension at each prime and precision](dual43.md), with marked decomposition subgroups, computes the truncated strict groups at the lower layers. Changing a single local subgroup can change the answer even at a fixed class-group count. This leaves the uniform prime budget, normalized duality and common representation at the row consumer open.
3. **G13, J09 and J18.** [The character calculation](prime43.md) restricts the generator directions needed to detect a leading trace difference. [The S-unit quotient](units43.md) sharpens the ordinary-unit example from 4,204 to **at least 4,216 omitted generator dimensions**. The dimension bound by itself gives no prime count. The argument does not bound the norms of the places or produce nonvanishing at the same specialization with one bounded integer before all coefficient primes.
4. **G14 and J14.** The same calculation works across the eligible exterior weights, retaining the special rule when the coefficient prime divides the level. [The interior, minus and dyadic contributions](twist40.md) must still be controlled on the same interval.
5. **G17, J12 and J16.** [Three successive restrictions](host43.md) show that strict lengths cannot decrease on late host layers, even with an order-two kernel. The next kernel is disjoint from the previous image and compensates exactly for the lost class. [The equality case](stationary43.md) rules out equality for a cyclic upper group of order at least four in the exceptional case. For fixed character factor c the released exponent 401 now permits a single test for up to 1 + floor(log₂ c) consecutive layers. The all-prime estimate, suitable pair, progression, common top set and geometric construction still have to hold on one admissible host at each required scale.

## What remains for a proof-wide claim

[Review 42](guide42.md) completed 330 selected input pairs. Its 11,425 further pairs are structural screening candidates. The 422 incomparable cases still lacking one or both role labels deserve separate review. An independent full-path inventory must also include definitions, computations with few incoming project theorems and the [21,918 pairs in a different projection](meeting38.md). Each inferred operation needs an earlier application with its own hypotheses, a consumer and a check on derivational dependence.

Keep [later simplifications](../assessment/variants.md), [the discovery record](../assessment/discovery.md) and [study prompts](chronology28.md) separate. Only 44 of 82 distinct study texts have selected excerpt alignments. The full original proof conversations remain unavailable. Establishing that an inference was available in the literature would still leave its causal role in discovery unresolved.
