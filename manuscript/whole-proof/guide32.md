# What falls outside a search for pairs of theorems?

**N2 · Review 32 · 1 January 2027** · [Previous review](guide31.md) · [Register](receipts/status32.csv) · [Local register](receipts/local32.csv) · [Reproduction](replay32.md)

**The historical claim for the entire proof remains conjectural.** An inventory built from pairs of project theorems will miss a proof body that relies entirely on earlier library results. The J20 minor illustrates the problem. Its body has no projected project-theorem input and 70 direct imported theorem references. Under its actual local hypotheses one can determine exactly how much divisibility the family of minors supplies.

We read all 61 such priority bodies with zero or one projected input. We also found two earlier uses of the common threshold in the V03 teaching example. That closes one first-use gap and one second-use gap in the wider register. The priority reconstructions remain open.

## Progress toward zero

| Population | No whole application | Exactly one | Two recorded | Still need a second |
|---|---:|---:|---:|---:|
| 65 proof operations | **31** | 20 | 14 | **51** |
| 34 compatibility checks | **32** | 1 | 1 | **33** |
| 197 wider methods, provisional | **86** | 101 | 10 | **187** |
| 35 local candidates, new pass | **34** | 0 | 1 | **34** |

The [297 identifiers](receipts/status32.csv) include withdrawn G07 separately. Use the columns ending in _32. The local pass has its own [35 entries](receipts/local32.csv). Populations overlap. Two uses are the recording cap. Independent derivation remains unverified. At check scope J24 has one and J26 has two. **All 34 enclosing compositions** still need a whole application. A gap records the state of this search and makes no claim about absence from the literature.

Edition 16 gave 30 whole matches, 33 constituents and two trade-offs through 2019, or 32/31/2 over all dates. Subsequent corrections and additions give **34/30/1**, with G31 the sole trade-off. Suspending the [disputed source](analytic-checks.md) yields 32 first and 52 second gaps. The first gaps are A01 A03 A06 A07 A08 A12 A14 A19 A20 A21, G01 G02 G03 G04 G06 G08 G09 G13 G14 G15 G25 G31 G35 G49 G50 G51, and R02 R04 R06 R07 R08.

**Sensitivity.** [Exo7 and the Cambridge notes](threshold32.md) each use two full tails and take the larger cutoff. Requiring the diagram or arithmetic host would return the wider gaps to 87 and 188. Of 426 current wider choices, selecting one passage for each row gives [two optimal compromises](receipts/optima32.csv) between distinct graded and distinct whole passages. The counts are 180 and 102, or 179 and 103, with 8,192 assignments each. Allowing the A24 lead lets both maxima coexist. This allocation exercise leaves the row counts above unchanged.

## What did the wider inventory miss?

The [five-root census](receipts/census32.csv) finds 349,840 bodies with zero or one projected project-theorem input. Of these, 282,327 have at least two inputs when immediate library theorems are included. The [index digest](receipts/index32.csv) and code allow the list to be regenerated. Candidate counts are sensitive to this choice. Including those imports throughout would produce 611,826,997 pairs. See [the calculation and exclusions](bodies32.md).

Of the 171 priority sites from Review 30, three are definitions and 107 have two or more projected inputs. On the remaining 61 we recorded [62 direct links](receipts/body32.csv) to consumers and [2,436 imported theorem references](receipts/imports32.csv). The [readings](receipts/targets32.csv) identify 26 relays, 16 local operations and 19 compositions. These are provisional classifications by a model. The 35 substantive candidates include two with constituent support, one with two comparable uses and 32 still awaiting a local comparison in this pass.

[The local comparisons](body32-uses.csv) include Sage's quadratic-field tests and Mathlib's fixed-field proof, both recognizing a CM field by the same criterion. Requiring the base field to be literally the rationals leaves **34 first and 35 second gaps**. Mathlib supplies the criterion to the release as well. Its Mellin argument also absorbs a logarithm, with a weaker constant than required at the selected use. These findings do not close G13 or its host requirements.

## Earlier applications and new deductions

Read the [eleven main comparisons](applications32-uses.csv) and [three local comparisons](body32-uses.csv) with the [source dates](receipts/dates32.csv) and [span hashes](receipts/pins32.csv). W denotes a comparable whole use at the specified scope, C a constituent, T a trade-off and U an excluded comparison. The deductions below are separate from the historical evidence.

- **[G31](lift32.md)**. Dockery gains divisibility at every pair of operators and pays a rising pole order. Our independent calculation repairs two issues in the printed route. The pole cost drops out before the final congruence. Anamby and Das optimize two parameters and Pham and coauthors balance multiplicity against degree. None carries both competing costs through the same family of lifts, lattices and norms to the final comparison. The [earlier frame bound](frame31.md) still requires that linkage.
- **[J20](minor32.md)**. At one odd position, some selected minor always has coefficient order exactly one for a nonempty family. The Smith exponents identify which combinations can do better. Combining positions can destroy the independence used in that calculation. Yap supplies a residue test. The Moore determinant comparison fails. A stronger common factor across the family cannot supply the missing step.
- **[G08, G14 and J14](signed32.md)**. At fixed precision a single ordinary class group with the primes above the chosen prime inverted tests all weights at odd primes. At two the possible loss per weight is bounded by two plus the number of dyadic places. Ray supplies a constituent. Uniform growth, both signs and the full prime tail still have to work together. J09 needs the same row and endpoint, J12 the eventual host.
- **G13, G17 and J16**. The local CM test leaves [the point, rigidity, coefficient and weight controls](probes31.md) to be combined into one integer for all coefficient primes. G17 has a historical use. Its arithmetic, design, progression and twist still have to coexist on the prescribed host.
- **[J18](threshold32.md)**. Lebl takes a common cutoff for three requirements. A tail on one side and arbitrarily late witnesses on the other can suffice when all later choices work at each chosen parameter. Two unbounded supplies alone can be disjoint. The actual field, functional, grid and volume conditions remain.
- **[A07](analysis32.md)**. Ramaré and Rumely and, separately, Denson handle prime-power corrections. For a fixed target family, a dilation cancels the logarithmic derivatives at one. Under the cited analytic inputs, a one-sided deficit on arbitrarily late windows is equivalent to the zero-free assertion for that family. Each integer window uses finitely many prime powers. There is no bound here that gives the required windows.

Reconstruction therefore stays at **60/65 operations and 28/34 checks**. [Five operations and six connections](priority26.md) remain open under the original hypotheses. Historical match counts answer a different question.

## What still needs independent review?

| Structural selection | Candidates | Outside the relevant readings or dispositions |
|---|---:|---:|
| Archived with exclusions | 8,197,645 | 7,389,905 |
| Theorem helpers | 4,880,686 | 4,870,354 |
| With prefix definitions | 4,887,207 | 4,876,875 |
| Five-root union through intervening constants | 58,028,979 | **58,018,647** |
| Nested subset | 7,384,307 | **7,383,385** |

The 61 bodies enter as consumers outside the pair screen. They add zero pair readings. The earlier 10,332 local pair readings include 922 nested pairs. Of these 10,332, [3,732 received two readings](second31.md). Neither these totals nor the number of bodies estimates a percentage of the mathematical ideas.

Begin an independent inventory at each pinned root, record operations within bodies, relays, definitions and shared choices, and reconcile it with these records only after extraction. Seek a dated earlier use with the missing conditions at the actual consumer. Inspect the sources and their dependencies before calling a second use independent. For causal claims also compare [the discovery account](../assessment/discovery.md), [later variants](../assessment/variants.md) and [the study prompts](chronology28.md). The proof team's full prompt history remains missing. This review adds no Lean build and draws no conclusion on the truth of RH.
