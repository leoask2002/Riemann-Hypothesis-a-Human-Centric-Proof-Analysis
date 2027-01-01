# Second reading of the remaining 32 proof bodies

The second reading used the numbered source spans and supplier legends. The call groups and pair table were frozen before opening the first table. All 1,894 keys matched. The relation and both recipient fields agreed on **1,877 pairs**. The 17 differences occur in five bodies. Only one difference concerns a graph-nested pair, 1275794 and 1276227 at 1361170, one hop apart.

| Reading | Context | Feeds | Joint | Separate | Both feeds and joint |
|---|---:|---:|---:|---:|---:|
| First | 571 | 115 | 140 | 1,068 | 22 |
| Independent second | 571 | 127 | 144 | 1,052 | 23 |
| After adjudication | 571 | 125 | 143 | 1,055 | 23 |

The final column is included under feeds. The second reading records 83 calls and 38 implicit supplier occurrences. The final decisions retain three first readings and adopt 14 second readings. These are judgments about the displayed applications. No Lean rebuild or new historical attribution follows from them.

## Decisions and source checks

1. **[bchiFacts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/BchiFacts.lean#L13-L14).** Destructuring `hostIndex` gives `hNp`, whose second argument is a primality proof. Destructuring `pK_pOne_prime_conditions` gives `hKp` and `hOp`. The expressions `hNp _ hKp` and `hNp _ hOp` occur at [lines 63 and 70](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/BchiFacts.lean#L63-L70) before either equivalence is applied. Count one feed into 1334705.
2. **[hostLevel](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/HostLevel.lean#L64-L66).** Each call to `pm_iff` or `jac_iff` displays a function constructed with an explicit divisibility proof, applied as `ZMod.unitsMap proof u`, alongside a separate `coe_unitsMap _ u`. Count three feeds and three joint uses under the same convention as the [restriction functions at lines 69–77 of nineAdd_core](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNineTerm/NineAddCore.lean#L69-L77). The enclosing rewrite consumes the completed equivalences. It does not intervene between their inputs. The underscore in `coe_unitsMap _ u` supplies no further explicit edge. The two calls to `jac_iff` stay distinct. A convention requiring the receiving theorem to take the function itself would leave all six separate.
3. **[cases](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Cases.lean#L14-L32).** `hCl` specializes `hostComp`. Both `hE` and `hlq` come from `bchiFacts`. At line 29, `hCl.2.2.2` takes `(hE e he het hdiv).2.2`. At line 32, `hCl.2.2.1` takes `hlq`. Count one feed into 1334709. The rewrite at line 31 is a later use of the line 29 result.
4. **[countIV](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CountIV.lean#L50-L59).** Keep the first reading for both pairs involving `bchiFacts` at line 55. The two occurrences of `.ne` at lines 52–53 use a separate theorem to derive `a ≠ b` from `a < b`. This additional theorem changes the proposition before `hostOdd` takes it. The prime proofs from line 42 still reach `hostOdd` directly. Separately, at [lines 60 and 77](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CountIV.lean#L60-L78) the witness `D` of `ldata_nonempty` enters the explicit function `fun e => shaLen D (e : ℤ)` passed to [nuSum.2](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/FactLeLog.lean#L53-L55). Count one feed. The unrelated conductor rewrite at line 56 continues to block a feed to `ivField`.
5. **[unlEnd3E](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/LinkedUnramifiedChains/LogarithmicNormBounds/BlockValuationRep.lean#L248-L282).** At line 248, `lc_of_ker` takes the projection `(galEmbTop ℚ K Ω).2.1` under the direct type transport `hker ▸`. At line 282, `hLη` from `galL_le` takes `galEmb_mem ℚ L Ω s` explicitly. Count both feeds. Keep the first reading for `ordPt_renorm` and `matIrr_conj`. Line 249 maps the extracted matrix `h` into a new matrix `h'` over a different coefficient ring. At line 261 the argument is that new matrix. Line 250 independently passes `h` itself to `map_conjBy`.
6. **[unlEnd3E, flag comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/LinkedUnramifiedChains/LogarithmicNormBounds/BlockValuationRep.lean#L326-L338).** Line 327 passes functions with the extracted fields `ν.r` and `ν.ψ` of the line 266 witness to `flag_match`. The same call takes `Q` from `move_all`. Count a feed into 1361169 and a joint use there. Keep common recipient 0 for the later application of `key` at line 338. Lines 336–337 specialize the same function with indices from `move_all`, repeating an existing edge. At line 335, [ordProd_map](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/FrobeniusSmoothVectors/LeAdicClosure.lean#L16-L19) directly takes the two functions built from `ν.r` and `ν.ψ`. Count the feed into 1275794. Its result is then used as a rewrite, which stops propagation to `flag_match`.

## All differences

The two recipient columns show the frozen second reading. For the first reading both fields are empty except for the joint pair at 1361170, whose common recipient is also 0.

| Consumer | Left | Right | First | Second | Recipient | Common | Chosen |
|---:|---:|---:|---|---|---:|---:|---|
| 1334900 | 1334705 | 1334872 | separate | feeds | 1334705 | – | Second |
| 1359615 | 1334145 | 1359612 | separate | feeds | 1359612 | – | Second |
| 1359615 | 1334145 | 1359613 | separate | joint | – | 1359612 | Second |
| 1359615 | 1334147 | 1359613 | separate | joint | – | 1359614 | Second |
| 1359615 | 1334147 | 1359614 | separate | feeds | 1359614 | – | Second |
| 1359615 | 1334148 | 1359613 | separate | joint | – | 1359614 | Second |
| 1359615 | 1334148 | 1359614 | separate | feeds | 1359614 | – | Second |
| 1359669 | 1334709 | 1334900 | separate | feeds | 1334709 | – | Second |
| 1359889 | 583859 | 1359888 | separate | feeds | 1359888 | – | Second |
| 1359889 | 1334900 | 1334904 | separate | feeds | 1334904 | – | First |
| 1359889 | 1334900 | 1359584 | separate | joint | – | 1334904 | First |
| 1361170 | 1271606 | 1361144 | separate | feeds | 1361144 | – | Second |
| 1361170 | 1271609 | 1286733 | separate | feeds | 1286733 | – | Second |
| 1361170 | 1275794 | 1276227 | separate | feeds | 1275794 | – | Second |
| 1361170 | 1276227 | 1361167 | separate | joint | – | 1361169 | Second |
| 1361170 | 1276227 | 1361169 | joint | feeds | 1361169 | 0 | Second |
| 1361170 | 1361143 | 1361148 | separate | feeds | 1361148 | – | First |

The final choices give 115 context, 7 feeds, 13 joint and 98 separate among the 233 nested pairs in this subset. Relative to the first reading, the net changes are ten more feeds, three more joint and thirteen fewer separate. There is no change to pair coverage.

The second reading was made by another model session from source spans and legends, without the first classifications. It is a second interpretive pass. It does not establish independence of the proof-path inventory or of the historical applications. [Replay the frozen second reading](second31.py) and [compare the decisions](adjudicate31.py). The [first table](receipts/paths30-readings.csv), [second table](receipts/second31.csv), [disputed keys](receipts/disputes31.csv) and [combined table](receipts/decisions31.csv) preserve all stages. The other 1,838 pairs retain [Review 30’s dispositions](receipts/disputes30.csv).
