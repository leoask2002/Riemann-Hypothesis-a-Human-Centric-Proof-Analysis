# Which earlier applications can be tied to a proof step?

**N2 · Review 36 · 1 January 2027** · [Previous review](guide35.md) · [Main register](receipts/status36.csv) · [Local register](receipts/local36.csv) · [Replay](replay36.md)

**Three first-use gaps closed under the current method rule.** The new first applications are C16 on additive Galois cohomology and local steps 242208 and 242301 on logarithmic growth and coprimality. Four second applications were recorded at C04, C06, C16 and 828458. Five further comparisons cover constituents. The historical claim for the entire proof remains conjectural.

## Progress toward zero

| Population | Need a first | Exactly one | At least two | Need a second |
|---|---:|---:|---:|---:|
| 65 operations | **31** | 19 | 15 | **50** |
| 34 compatibility checks | **32** | 1 | 1 | **33** |
| 197 wider methods, provisional | **85** | 99 | 13 | **184** |
| 35 local candidates, method | **22** | 3 | 10 | **25** |
| Same 35, narrower test | **33** | 1 | 1 | **34** |

These populations overlap. Count at most two comparable uses per identifier. J24 has one and J26 has two. All 34 enclosing compositions remain open. No pair has certified independent derivation, so under that requirement all 65, 34, 197 and 35 still lack a certified pair. G07 is a forwarded input retained in the 297-identifier register.

Edition 16 gave 30 whole, 33 constituent and two trade-off matches through 2019, or 32/31/2 over all dates. The reconciled operation split is **34/30/1**. G31 remains the trade-off. The 31 first gaps are A01 A03 A06 A07 A08 A12 A14 A19 A20 A21, G01 G02 G03 G04 G06 G08 G09 G13 G14 G15 G25 G31 G35 G49 G50 G51, and R02 R04 R06 R07 R08. Withholding the disputed [A04 and A11 source](analytic-checks.md) gives 32/51. Withholding the newer G17 use as well gives 32/52.

## What the seven applications establish

- **[C16](cluster36.md).** Holden Lee and the Szamuely lectures recorded by Minnocci use a normal basis and Shapiro on additive residue layers. The November inverse-limit lemma omits surjectivity. The actual unit filtration satisfies it. The note gives a counterexample without it, separates the December correction and proves a compatible trace contraction without division by the degree.
- **[C04 and C06](cluster36-uses.csv).** Pramanik uses a prescribed valuation center on a normalized curve. Mathlib applies the coefficient bound under addition. These are narrower settings than the full targets. The earlier Stacks comparison now has a dated lemma, a separate application and a checked consumer. The other Stacks application stays outside the count.
- **[Three local uses](lift36.md).** Paulson uses a prescribed multiplier with one fixed power. PrimeFan invokes coprimality for whole Sylvester denominators, leaving the intermediate gcd step implicit. Steinitz uses classification by cardinality in 1910, checked against p. 301. Removing the implicit comparison gives local gaps **23/25**. Withholding both local first applications gives **24/25**. The [sensitivity table](receipts/holds36.csv) also tests the wider choices.

[The register](receipts/whole36.csv) contains 201 whole applications before capping. [All 41 pair comparisons](receipts/pairs36.csv) cover 39 identifiers. A second passage can depend on the same method or source. Under a separate test forbidding resource reuse, at most 153 of the 161 covered identifiers could each keep one resource. [The test](receipts/sensitivity36.csv) groups paths across revisions. [Selecting one distinct address per wider row](receipts/optima36.csv) from 430 options yields two compromises, 180 graded with 103 whole or 179 graded with 104 whole. Neither calculation measures independence.

## What the priority tests changed

Reconstruction remains **60/65 operations and 28/34 checks**. [The five operations and six overlapping connections](priority26.md) have different remaining obligations.

- **G31 and J20.** The [exact finite search](lift36.md) now needs at most one scalar trial per word and level. [A new bound](mesh36.md) controls how far a common sample can fall below the continuous maximum. It passed 69,552 exact arithmetic trials. The eleven clauses must still hold for one family of quotient maps, ranks, periods, levels, heights and losses. The later single-lift comparison does not establish this.
- **G08, G14, J09 and J14.** [Counting the two conductor branches](g36.md) shows that, at fixed initial character and interior prime, the small branch at weight one eventually has constant size. Neither the count nor an annihilator controls the required length. Normalized duality, the same row, both signs, the inside and outside windows and the dyadic contribution must work together. The [two historical comparisons](g36-uses.csv) cover constituents. The MIT original was inaccessible, leaving an assistant transcription. A missing indicator in a second source is tested and corrected locally.
- **G13 and J18.** [Full trace products](arith35.md) leave singleton nonvanishing and one integer for the selected orbits at the common grid point unresolved.
- **G17, J12 and J16.** [Two historical field choices](field35.md) still leave admission, progression, twist, estimates and design on the same host unresolved.
- **Analytic control.** [The signed pole test](j36.md) characterizes the allowable Cartesian sampling sets under the original pole assumptions. One center with dense symmetrized heights suffices. With unbounded centers, nonzero heights accumulating at zero suffice. Both terms still need the same order. The [three comparisons](j36-uses.csv) supply constituents. No needed zero-free estimate follows from this equivalence alone.

## Missing information and possible omissions

**Sources and consumers.** Of 125 wider whole applications, 32 have a recorded date, 82 have [leads](date36.md), two disagree on 1992 versus 1993 and nine still lack either. Date-only gaps are 174/188. Admitting the leads gives 94/186. [The previous 98 blank consumer fields](anchors36.md) yielded 20 project pairs and nine Lean placements, leaving 69 blank. [The graph check](receipts/uses36.csv) separates type mentions and forwarding from uses of proofs. A recorded date or address still needs a source audit.

**Later readings.** [The November commentary](after36.md) names 234 distinct declarations on all five paths. Of these, 218 are absent from the selected statement anchors. [The December edition](later36.md) contains 202 tagged citations, including 61 in 39 files outside both of its lists. These are leads for checking inventory completeness. They provide no earlier-use credit or evidence of original prompts. The primary scans behind the December metadata remain to be authenticated.

**How to repeat this audit.** Fix the version, theorem roots and cutoff. Inventory the individual inferences and the points where several outputs must coexist. Follow each to a consumer. Require an earlier author to use the inference in an argument. Preserve the exact source, changed conditions and failed transfers. Test the original hypotheses separately. Withhold disputed records and trace shared sources before certifying a pair. Keep [the discovery record](../assessment/discovery.md), [later simplifications](../assessment/variants.md) and [study prompts](chronology28.md) distinct. The full original prompt sequence remains unavailable.

The [path inventory](relay34.md) still leaves 1,028 direct pairs at structural placement alone and 349,779 low-input bodies outside the local selection. [The larger search](guide31.md) leaves 58,018,647 pairs and 7,383,385 nested candidates unread. These populations are search queues. An independent inventory must decide which are substantive, reconcile omissions and verify the sources. The new deductions are model-generated, with proofs and finite checks. This review neither rebuilds the full Lean project nor establishes RH.
