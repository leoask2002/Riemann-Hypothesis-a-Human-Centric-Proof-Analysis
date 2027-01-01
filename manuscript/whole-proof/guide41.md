# How much of a shared input does the proof use?

**N2 · Review 41 · 1 January 2027** · [Previous review](guide40.md) · [Reproduction](replay41.md) · [Historical comparisons](receipts/changes41.csv) · [Remaining input pairs](receipts/pending41.csv)

**One more of the 64 additional proof bodies has an earlier method witness.** Two applications lift a tensor through a surjection. Both use the same proof. The 19 other comparisons cover parts of arguments. No main register gap closed. **The universal historical thesis remains conjectural.** We can document earlier availability of a method without knowing who introduced it into this proof.

## Progress toward zero

A first gap means no whole application at the indicated scope. A second gap means fewer than two distinct applications at that scope. An independently derived second use is a stronger requirement.

| Population | Need a first | Exactly one | At least two | Need a second |
|---|---:|---:|---:|---:|
| [65 operations](receipts/status38.csv) | **31** | 19 | 15 | **50** |
| 34 compatibility checks | **32** | 1 | 1 | **33** |
| 197 wider methods, provisional | **84** | 99 | 14 | **183** |
| [35 local candidates](receipts/local38.csv), method | **20** | 3 | 12 | **23** |
| Same 35, narrower test | **33** | 1 | 1 | **34** |
| [64 additional bodies](receipts/extra41.csv), withholding mixed evidence | **59** | 1 | 4 | **60** |
| Same 64, including provisional method | **58** | 2 | 4 | **60** |
| Same 64, entire statement | **64** | 0 | 0 | **64** |
| [12 selected meetings](receipts/meetings40.csv) | **12** | 0 | 0 | **12** |

These populations overlap. [The earlier 46 pairs](receipts/pairs38.csv) and [four additional pairs](receipts/extra-pairs41.csv) establish **zero independently verified pairs**. The independent second-use gaps remain the full denominators. J24 has one use and J26 has two at check scope. All 34 enclosing compositions still need a whole precedent.

Edition 16 gave 30 whole, 33 constituent and two trade-off comparisons through 2019, or 32/31/2 over all dates. The reconciled operation split remains **34 whole, 30 constituent, one trade-off**. G31 is the trade-off. The first gaps are A01 A03 A06 A07 A08 A12 A14 A19 A20 A21, G01 G02 G03 G04 G06 G08 G09 G13 G14 G15 G25 G31 G35 G49 G50 G51, R02 R04 R06 R07 R08.

Withholding the disputed A04/A11 source changes the operation gaps to 32/51. Also withholding the second G17 application gives 32/52. [The 208-use crosswalk](receipts/whole38.csv) still has 69 missing consumer entries. The 127 wider uses include 34 recorded dates, 82 leads, two conflicts and nine without either. [Requiring recorded dates](receipts/holds38.csv) gives wider gaps of 173/187. Admitting leads gives 93/185. The ten additional applications, including one provisional use, are separate from those 208.

## What changed in the source audit

Of the 64 additional bodies, **36 now have source comparisons, up from 24**. Twenty-three assemblies and five other arguments await a first reading. The latter are 980827, 1001990, 1145677, 1270752 and 1357864. A comparison may still fall short of a whole use.

- [The tensor preimage](powers41.md) at 1199762 starts from the scaled logarithm preimage. It lifts pure tensors along the Tate bidual map and extends by addition. Earlier proofs for polynomial laws and the module Chinese remainder map lift the same way. They share a Mathlib lemma. Neither supplies the arithmetic preimage. [The sensitivity table](receipts/gaps41.csv) withholds the mixed-provenance orbit argument from [Review 40](orbit40.md). With the two tensor applications retained, first and second gaps fall from 60 and 61 to **59 and 60**. With just one they are 59 and 61. With neither they revert to 60 and 61.
- [Eleven source comparisons](methods41-uses.csv) cover that lift, root characters, dominant products, lattice recovery, a recurrence and two uses of transversality. The last two concern the complex G31 model alone. They leave the trade-off classification in place.
- [Two applications of cycle symmetry](chain41-uses.csv) and [two arithmetic inequalities](volume41-uses.csv) cover steps in the intersection and slope arguments. [Six further comparisons](arithmetic41-uses.csv) concern the corrected cup, a common witness, scalar endomorphisms and normalized traces. Angdinata and Zerman each occur more than once. Keep their dependent applications together when assessing provenance.

Each entry identifies the original target and consumer, a dated version, the step and its actual application, the preserved inference and the missing conditions. An archived retrieval or repository date establishes a bound on availability. File credits and names in author metadata still require independent attribution checks.

## Following the inputs

[Review 40](receipts/inputs40.csv) found 330 combinations of a caller with two immediate inputs. The stored shortest routes represented 158 of them. We read **all 172 omitted pairs** at 20 callers, then [53 further pairs](receipts/further41.csv). The result is **225 of 330**, with [105 outstanding](receipts/pending41.csv). This is a reading of what the inputs do. No historical coverage is inferred from the count.

- [The 172 readings](receipts/roles41.csv) comprise [56 in the tower](chain41.md), [55 around the slope and volume estimates](volume41.md), [eight arithmetic pairs](arithmetic41.md) and [53 involving other projections and applications](projection41.md). At four callers only the Hodge–Tate field is extracted from a much larger hypothesis. At a fifth the package travels further and the slope estimate is used. A name written like a record field, q12, is actually a theorem that ignores its record argument.
- [At five of those callers](shared41.csv) both inputs were already identified for another 36 pairs. We traced each interaction. [The next 17](window41.md) include all 15 pairs at 1380729 and the two largest meetings by path count. Count II enters both sides of the window estimate. One row proof fills two fields of the open literature record.
- The 225 readings concern **123 of 235 caller-input edges**. Nine inputs have different roles at different callers. Of the 105 pending pairs, 45 have one role already recorded and 60 have neither. The remaining 112 edges must be checked where used. In all, the 225 pairs account for 1,258,502 of 1,318,852 route pairs, with 936,129 concentrated at just two calls. These multiplicities heavily weight final wrappers. The [120 nested cases and 21,918 pairs within earlier bodies](meeting38.md) remain separate.

## Mathematical tests

The following are deductions for review, with finite checks and no new Lean verification. They carry no additional historical credit.

- [A single minor of the jet matrix](volume41.md) gives a stricter line estimate at each admissible level. The arithmetic norm of that minor and the sum of squares of its Taylor coefficients replace the factor counting all spanning sections. [The tower calculation](chain41.md) keeps the sign in the cutoff test. With the original constants the coefficient 2C + 3C′ + 5 can be replaced by max(2, C + 2C′ + 1/2).
- [The convolution calculation](powers41.md) bounds every power by its base-p digit sum. The original multiplier works at every index $p^h$. A finite free example satisfying the group-like condition forces valuation at least 1/p there. The general argument supplies 1/(p−1). The same note removes the initial global bound in the projective defect recurrence and retains a counterexample to doubling alone.
- [The arithmetic calculation](arithmetic41.md) bounds the number of separating places once global detection is given. It also constructs three fixed commutator tests and retains the loss of two determinant factors at finite precision. These deductions do not prove the required global nonvanishing.

## Five operations and six overlapping checks

Mathematical reconstruction remains **60/65 operations and 28/34 checks**. The [target passages](priority26.md) and previous failed comparisons remain part of the record.

- **G31 and J20.** [A common flag test with arbitrary deficits](ranks41.md) gives the worst minimum over complex images of prescribed ranks. It reduces the search to a simultaneous polynomial rank condition and the earlier duration calculation. A test of every pair can pass while the triple fails. Even with fixed map ranks, three different arrangements give costs 3/2, 5/4 and 3/4. Transferring the result through the eleven arithmetic conditions and proving the combined height estimate remain open.
- **G08 and J09.** [Local primitives and descent](descent40.md) leave the normalized duality and uniform identification at the shared representation open.
- **G13, J09 and J18.** [The ordinary condition](twist40.md) still needs nonvanishing for the same specialization and one integer across eligible primes.
- **G14 and J14.** [Parity and outside multiplicities](twist40.md) leave the common inside, outside and dyadic estimates open.
- **G17, J12 and J16.** [Recovery at lower levels](descent40.md) needs one admissible host with the same pair, progression, twists, design and all-prime bound at each required scale.

## What would support the full claim

For each path an independent reader must still enumerate the operations and compositions, including the nine definitions in the 81-supplier selection. At each use, record the surviving field or inference, the choices shared with other inputs, and a failure test for replacing that inference. Search for the same argument in an earlier application, then trace its own cited sources before counting independent derivations. Preserve disagreements with the register and rerun counts after removing disputed evidence. The reusable part of this protocol is the distinction between a dependency, an actual mathematical use, a historical application and evidence about discovery.

Keep [later simplifications](../assessment/variants.md), [documented discovery](../assessment/discovery.md) and [study prompts](chronology28.md) separate. Only 44 of 82 distinct study texts have selected excerpt alignments. The complete original proof conversations remain unavailable.
