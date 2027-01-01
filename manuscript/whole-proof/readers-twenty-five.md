# Four fresh readings of local arguments

These are source observations by model readers before reconciliation. The first three notes partition the additional readings of the original selection. The last treats a case selected by distance. For decisions see [the guide](nesting-guide.md) and [the disagreements](receipts/nesting-disputes.csv). Node numbers refer to the release export. Each line number is local to the named proof.

## Reading the supplier roles

Each row records the first mathematical use in the consumer. A single application can share a role when a lemma supplies the immediate premise of another. Independent fields, case branches and transformations keep separate roles even on the same source line. All line numbers below are in the named consumer.

### Compositions

- **139745 `degree_le_rank_mul_maxSlope_of_injective`, lines 93–94.** The inner application of 139692 `slopesBdd_of` to 139740 `gram_det_le` gives boundedness. Then 139686 `slopeLeMuMax_of` supplies comparison with the supremum, and 139744 `slopeInequality_of` applies the contraction estimate. The zero lattice uses 139683 `covol_basic_properties` at 90.
- **143669 `ch_balance`, lines 214–215.** 143564 `partner_inPhi` first gives weight positivity and then licenses the cutoff. 143653 `sum_cut` truncates the sum and 143659 `inner_eq` evaluates it. At 252–253, 143626 `card_notPhi` counts constant terms while 143625 `sum_partner` reindexes logarithms.
- **145330 `lemmaL`, line 17** applies 145326 `landau_window` directly to the logarithmic window supplied by 145329 `windowHypU_of_windowHyp`. **145333 `zeroFree_of_rpow_window`, line 14** likewise feeds 145332 `windowHyp_of_rpow` directly to 145330 `lemmaL`.
- **237846 `shape_closed_link_n_of_green`.** At 38–39, 145388 `d3_a` and 172052 `Closed.of_class` establish the single-map condition. Both recur at 44, where 223835 `cut_of_stable` supplies a cut, 171681 `Closed.and` collects conditions and 145462 `Closed.imp` passes to the kernel bound. At 46, 224625 `wire_sel_alt` and 224647 `complement_two_of_items` discharge distinct arguments of 223881 `toRows_alt`. At 54, 232868 `closed_linkIRR_of_join_count`, 232883 `link_alt_alt_alt` and 232885 `closed_linkG_of_duty` separately supply LinkIRR, small-level rank equality and LinkG to 227154 `topDesWin` (52–55).

### Reuse and implicit evidence

- **129336 `mem_localization_standardLattice`.** 129335 `mem_locP` extracts a denominator at 562 and constructs membership in the reverse direction at 570.
- **145251 `mellin_Gchi_modOne`.** 145222 `mellin_Gchi_modOne_term` first controls norm integrals at 173, then evaluates the original complex terms at 188. In **145265 `poleData_char`**, 145190 `poleData_abstract` and 145192 `poleData_change` occur in both branches (204, 217 and 230, 239). The branch-specific evaluations are 145251 `mellin_Gchi_modOne` at 217 and 145264 `mellin_Gchi_of_ne_one` at 239.
- **145266 `poleData`.** 145265 `poleData_char` treats the character and its inverse at 251–252. 144752 `poleData_integrable` permits splitting an integral at 301 and summing integrable terms at 304. 145148 `charFamily_LFunction_ne_zero_of_one_le_re` excludes the point one at 342–343 and later establishes the strict real-part bound at 375–376.
- **145326 `landau_window`.** 145311 `landau_window_re_pos` occurs at 108, 112 and 151. The shifted pole estimate from 145323 `landau_pole_asym` at 113 combines with a separate 145312 `landau_cauchy` estimate at 114. The real-pole branch uses 145323 again at 153. Both use 145325 `landau_window_contra` at 115–116 and 154–155.
- **217728 `fInert_sub_eatI_le_orbit_average_sub_errors`, lines 7–71.** The instance 111145 `nP_neZero` is implicit. Line 50 invokes `NeZero.ne (nP D p)` without naming the instance. The row uses the full context span.
- **238732 `fieldChi`.** 238215 `AnyGrp.o_eq` first supports the power bound at 47 and then supplies a field at 55. The supplier 238681 `AnyGrp.exact` is the qualified call at 57. The tactic `exact` at 37 and 59 is unrelated.
- **240280 `pairEx`.** 240275 `pairEx_box` uses the change-of-level identity 240276 `pairEx_lift` at 153–155 for the original character and again at 166–168 for the second family.

## Reading the 26 consumer proofs

Each row records a supplier’s first mathematical task in the consumer. A shared role marks a joint step. Several distinct steps can occur on one line. The 217 rows include three context entries.

## Grid hypotheses used under local names

* **395952 `seesaw_first_reduction`**. At line 42, 395285 `gbig_three_is` puts three results on one grid. Line 43 names them in argument order. The proof uses 395374 `quadratic_tower_step_stage_induction` as `hy` at 44, 394350 `exists_factor_of_isStageC` as `hf` at 45, and 395912 `tower_stage_successor_coefficients_alt` as `hd` at 48–49. The table follows those applications.
* **396315 `theta_tower_step_norm_identity`**. Lines 89–91 use 395375 `gbig_of_three` and twice use 396078 `gbig_both`. The first pair gives 395409 `exists_realEmbeddings_sharedBase_towerStage` as `qb` at 93–94 and 395776 `tower_stage_fit_factor_alt` as `qd` at 95, again at 120–121. The second gives 396097 `quadratic_tower_exists` as `qs` at 112–113 and 396117 `squareNu_ratio_values_roots_of_unity` as `qx` at 149–150. The remaining 394350 `exists_factor_of_isStageC` supplies `qf` at 114. These applications account for the other five local names.

### Compositions and repeated uses

* **329968 `theta_kernels_agree_up_to_scalar`**. The first kernel argument uses 329555 `theta_kernel_match_on_opposite_parabolic` at 138, subtracts matches via 324570 `polMatch_linear` at 139–140, then uses 329938 `theta_kernel_match_on_parabolic` at 141. Lines 146–149 reverse the two directions. The opposite parabolic recurs at 170–171. At 158, 329965 `rank_polarization_pi_le_aleph0` supplies the dimension hypothesis and 329945 `eq_smul_of_stable_graph` extracts the scalar.
* **330040 `twisted_theta_integrals_agree`**. The two uses of 330035 `thetaInt_eq_modelI` have different kernel identities, 330038 `IsOver.theta_eq_A` at 38 and 330024 `IsOver.theta_eq_B` at 40. The first use determines its row.
* **1043712 `toricDenominator`**. The same 1043710 `powerValuationLowerBound_sum_pow_twelve` handles a singleton at 80 and the full class group at 89.
* **1067368 `eisBL`**. The first use of 365487 `secLaw` builds the wall law at 102. At 105, 366065 `epConv` enters 365939 `mirGen_of` directly and via 366590 `epMain_of`. Line 110 builds 367595 `cross_of` inside 367471 `gallery_of`, then uses the gallery and 367718 `transfer_of` in 367326 `sgStep_of`. The two Levi results at 111 and the two convergence results at 112 prove distinct inputs.
* **1075224 `siegelWeilStd`**. Line 8 explicitly passes 1068001 `kfour.auxEx` and 1071163 `kfour.coefEx` to 1075223 `Act.ctSplit_of` before applying 1074351 `siegelWeilStd_of_ct`. The supplied definition of `ctSplit_of` binds both arguments anonymously and ignores them. The rows record the application, without claiming the arguments are indispensable.
* **1119511 `lbIso_detOm_Llam`**. In 138–140, 1112532 `EigFrame.vec_eq` and 1115966 `Frames.vecAt_eq_sum` give two expansions. Then 1112916 `EigFrame.linearIndependent_vec` identifies their coefficients. At 141–142 the two determinant equalities are explicitly composed.
* **1138392 `small_sections_injective_of_self_intersection_bound`**. Both occurrences of 1078727 `Cartier.gen_mem` with 1078775 `CxPts.mem_ptsIn` are explicit in the type of `hK` at 20. In 58–59, 1138390 `regulator_lower_bound` gives regularity on the generic fiber and 1138375 `height_lower_bound_of_regulator` extends it to all points. Only 113962 `Pj.instCMHost` is implicit here (19–74).
* **1268819 `recTExists`**. At 25–26, 612624 `Pr.exh` and 612896 `Pr.multi` jointly supply 1268542 `exists_isLExt`. The proof uses 612222 `IrrGL.isCusp_ofChar` for dimension one at 34 and again for twists at 56. Neither 82851 `LocalData.isLocalField` nor 87104 `IsLocalArtin.smooth` has an explicit call in 20–66.

## Reading the first uses

A shared role marks a single proof step within its consumer. A direct application can combine many supplied facts. I separated distinct intermediate conclusions, including ones built on the same line. The ten implicit inputs have the full consumer span and the role `context`.

- **1288099 `ferreroWashington`**. The embedding data (1287576 `embed`, 107) determine the conductor for 1288096 `cyc` (108). Their witnesses are specialized on 111–112. Then 1288098 `desc` (113) permits the index comparison on 118.
- **1344449 `desc`**. Line 29 supplies the premises directly to 1344260 `desc_of` in one application. In **1344448 `weakAll`**, line 26 separately builds the norm premise of 1344262 `weakAll_of` from 1325070 `partNorm` and 1325071 `absInf`.
- **1347445 `countII_and_countIII_of_printsH_of_sp4In`**. The first use of 1336977 `adjoint_lift_of_prints` is its cohomology projection on 36. Line 37 reuses it for 1347068 `rigSp4_alt` and separately builds 1347174 `corX`. The first use of 1272148 `pt_s` is with 1347444 `soBar` on 38, followed by 1347438 `soFin` on 39.
- **1359839 `sumIn`**. The first use of 1334678 `Host.mem_X` on 163 extracts a character condition. The first use of 1359671 `xCard` on 176 bounds the odd subset, with conductor divisibility from 1334904 `hostOdd` on 180. Lines 240 and 242 use the other cardinality bound.
- **1361397 `numberU3U_of_adm2A_imp_adm2B`**. Line 45 sums trace data. Line 50 invokes 1361386 `TrData.card_sum`. The first use of 1361389 `TrData.Classifies.sum` is on 77, combining two classification proofs. Line 78 uses 1276249 `csdN'_alt` and 1361395 `odd3'` for different fields of the same witness.
- **1484106 `eisContinues_of_k`**. The product on 30 is 1059892 `IsPar.mul`. On 52, 1060069 `reg_of_weak` provides regularity for 1060054 `An.Reg.mul`. The latter needs a height lower bound from 1060056 `one_le_height_GL2` on 52 and a translation estimate from 264092 `heightGL_mul_le` on 53.

## Unitary approximation at a trait

Fix the CM field, host, datum with `1 ≤ Dw.p + Dw.q`, level, moduli, coefficient, compactification and setup of `exists_uApproxAt`. For a fan satisfying `IsPolFan H.bar (min Dw.p Dw.q) φ`, E gives a uniform positive support multiplier d₀. The weight [1] leaves this multiplier unchanged. The setup gives the required level bound rN ≥ 3.

For a prime p, centre z₁, chosen trait t₀ and exponent e, A proves z₁ closed using t₀. F supplies a theta system Φ on the stalk. Matching sends each trait to a system index, while realization in the reverse direction supplies G with the hypothesis for the Fourier terms. The stalk is Noetherian by local finite type over the Dedekind base. In a single application, C uses the CM action bound D, weight positivity H and the preceding data to give approximation on Φ.

Take the index matching t₀ and apply that approximation at e. The evaluation maps agree, and I transports the scaled fan values across the module equivalence. B supplies implicit module finiteness for the trait evaluation. This yields the required equality at t₀. At every trait over the same p and z₁, the conclusion allows either the exponential bound or a bound by ‖t.val h‖^e for some h in the stalk's maximal ideal. The second branch uses only agreement of evaluations. The multiplier is uniform, but the stalk element f may depend on p, z₁, t₀ and e. The argument gives no unconditional exponential bound at every trait.
