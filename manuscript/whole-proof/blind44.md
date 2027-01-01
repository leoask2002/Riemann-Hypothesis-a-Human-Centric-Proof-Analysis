# Independent source review

I inspected Lean source in rh-lean at 40e56bab026552e089d7afcfeff08d2defb9c005. The companion CSV gives the source first and the consumer second. A span inside a proof can name a local fact using a dotted label. These labels describe the enclosing proof and local variable. The 163 entries include definitions, calculations, projections and alternative consumers. Their count measures the chosen granularity only.

## Two routes out of ChainTied

Rows 001–057 and 140–142 distinguish the eleven clauses of LChain.SizeData₂ from the size record over D7. The data completion construction assumes an ASK estimate. The eventual model omits analytic hypotheses. Neither observation gives the full eventual ChainCore premise.

ChainTied.core_of discards all four tie proofs and inserts HostFacts supplied separately. TopPlug uses a different projection through zeroFreeAll_of_topG and level_gm_le_on_family_scales. The projection tiedCore_of_chainTied drops the first three ties, keeps the TT and T2 tests and primitive derivative clause of TieArith, and drops ValuesAtX. It obtains subgroup coverage by identity, uses T2 at base zero and needs no CL in the reduced record. The constructor linkCore still proves the full conjunction.

## Where the minor enters

Rows 058–085, 143 and 155–157 trace an upstream source of one witness. The generic minor proof reduces modulo w, keeps row zero and uses the supplied congruence. The prime argument is unused in that proof body. The application derives the congruence by Witt Frobenius. Only the second half of key3Ord comes from the minor. The first half uses a separate inverse-matrix calculation. tensor_closed invokes third_key_of_order key3Ord directly. Its p15 contribution reaches the weight-vector bound and then hostWW, recS, classSel and the hEx field of HypsAlt. This is one observed way to construct the hypotheses in the downstream caller. TopPlug itself accepts any witness.

## Numerical and analytic steps

Rows 086–111 and 144–154 track the four bracket constants 2, 2, 4 and 2. Removing the positive common factor and handling the additive error gives 22. The density floor costs another x^ε. Adding the shifted 4X yields 26, absorbed by x^(3ε/8). The scalar result adds three to C. The Gz branch reaches eD + eL + 6. The primitive route applies the scalar bound to GmA minus SigA. Absorbing SigA costs one further ε and gives eD + eL + 7 on family windows. The concrete design uses eD = 2 and eL = 0, so this coefficient is nine before selecting ε for the target half-plane.

Rows 112–139 and 155–163 show that the two trivial proofs fill True slots. VWin supplies the host at scale 3/2, and the selected record supplies the remaining hypotheses. FormB converts large windows into primitive nonvanishing. The imprimitive extension excludes the trivial character at one. MainConclusion later supplies the row and invokes the separate implication to RiemannHypothesis.

## Limits

I checked that both cited spans in every CSV row lie inside existing source files. This is a text-based reading. I did not run Lean, audit all transitive assumptions or verify the external mathematics. The existence of a source route does not establish its logical necessity or the correctness of the final theorem.
