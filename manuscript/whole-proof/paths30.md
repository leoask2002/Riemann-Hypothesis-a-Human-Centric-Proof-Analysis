# How the five open operations and six connections use their suppliers

[Record mapping](receipts/paths30-links.csv) · [Consumers](receipts/paths30-consumers.csv) · [Application readings](receipts/paths30-readings.csv) · [Locations and span digests](receipts/paths30-sites.csv)

The largest contribution here comes from following G31 **into the theorem that constructs the required data**. [SizeData₂](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) and [ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L114) are both definitions. At this pair alone the direct theorem inventory is empty. Yet [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L36-L296) uses 45 named project theorems to prove a family of instances. Its caller [linkGLOBAL7_items](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L693-L721) supplies the count, slopes, lattice, frame and loss estimates, among other inputs. Below we isolate a scalar condition sufficient for one of these arguments.

## Selection and reconciliation

Start with each [value route](receipts/connections.csv) and take its two endpoints and meeting. Include every directly referenced named project theorem in these bodies. For G31 also take every named project theorem with a direct value edge to either definition in the export. This gives 22 distinct initial sites, 147 supplier sites and eight G31 users, with **171 distinct sites** after overlap. Each site contributes every unordered pair of its direct named project theorem inputs, identified by consumer and both supplier IDs.

| Record | Sites | Through Review 28 | Review 29 | Newly read | Nested among new |
|---|---:|---:|---:|---:|---:|
| G31 | 10 | 45 | 0 | 1,246 | 68 |
| G08 | 6 | 4 | 0 | 550 | 128 |
| G13 | 32 | 546 | 0 | 1,477 | 197 |
| G14 | 21 | 305 | 0 | 375 | 31 |
| G17 | 12 | 136 | 0 | 1 | 0 |
| J09 | 12 | 363 | 0 | 5 | 0 |
| J12 | 11 | 132 | 0 | 1 | 0 |
| J14 | 33 | 171 | 0 | 117 | 20 |
| J16 | 35 | 373 | 0 | 70 | 3 |
| J18 | 27 | 286 | 793 | 0 | 0 |
| J20 | 12 | 257 | 1 | 2 | 2 |
| **Union** | **171** | **2,235** | **794** | **3,732** | **429** |

The row totals overlap. For instance, [pairHyp](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/PairHyp.lean#L24-L35) contributes the same pair to G17, J12 and J16. Of 6,761 pairs across 845 input incidences, only three new ones were at an initial site, [vwin_of_counts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L30-L33). A further 1,246 were at G31 users and 2,483 at other suppliers. The counts exhaust this selection rule. A single theorem application or a chain of local steps can still escape the pair inventory.

## What the calls do

- **G31.** At lines 86–101 of [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L36-L296), the loss witness supplies a base record and common arrays. The cover provides record choices with those arrays. A frame is then selected at each such record. The result ties the points, global and local data and arithmetic at lines 290–296. The inner tuple has eleven fields. It is separate from the error and budget estimates. At [ch_top](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37-L72) lines 45–72, an identity, a bound on each unit and a comparison of error expressions meet through rewriting and arithmetic. The three pairs lack a direct application between their named inputs.
- **G08.** [foundData_nonempty](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/FinalPtfsDataEx.lean#L15-L31) lines 27–31 use a common equivalence in the local and representation comparisons, then the equivalence and representation in the dual comparison. [nineAdd_core](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNineTerm/NineAddCore.lean#L26-L88) lines 61–88 bring the nine-term theorem together with three middle and three left comparisons, transgression identities and local comparisons. The dual continuity result goes to all three left comparisons. [Normalisation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/WeilBound/CoreStatements/PublishedTheorems/PoitouTateDuality/PoitouTateNormalisedOfNine.lean#L21-L22) also takes the Sha comparison. An abstract exact sequence alone leaves those identifications open.
- **G13.** [linkedUnlE_alt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L43-L48) lines 46–48 reuse local class field theory both directly and through the lambda existence result. The cohomology result branches to the initial data via phi and to the core result. [countI](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/CountI.lean#L22-L136) lines 61–113 group by kernels, extend the sum using nonnegativity and use the orbit bound. [gdFacts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/GdFacts.lean#L22-L101) uses the same coprimality witness in three powers. A theorem on an orbit alone would leave the transported parity and kernel conditions unverified.
- **G14 and J14.** [countVs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CountVs.lean#L86-L171) lines 112–136 choose a single field and local data for the Sha, length and upper estimates before normalizing. [countIV](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CountIV.lean#L39-L89) lines 58–89 use a layer over the chosen field and sum the losses. At [jointWin_of_counts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L25-L28) the height result goes to the joint estimate. The joint estimate and the converted free bound then go to [vwin_of_counts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L30-L33) at 401. The latter pair is a joint use.
- **G17, J12 and J16.** [pairHyp](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/PairHyp.lean#L24-L35) lines 31–35 use divisibility for the host and small primes and supply reciprocity in a separate conjunct. In [hof_box](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L135-L157) lines 137–144 the oddness result feeds the real box and the character equivalence specializes its first output. [hof_thick](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean#L71-L95) lines 83–94 instead rewrite parameters and prove the two rank inequalities before specialization.
- **J09, J18 and J20.** [congPhi_holds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ClosedPhiFunctoriality/ClosedPhiHolds.lean#L44-L44) supplies two trace results together, [toCoreK](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CrystallineDescent/ToCoreK.lean#L7-L9) applies a lifting conversion, and [coreAll_of_core](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/CrystallineInputs/CoreAllOfRowStarCore.lean#L4-L5) supplies a further premise. The J18 selection adds no new direct pair to [earlier coverage](paths29.md). [T3](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L53-L75) and [T4](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L77-L113) use the same two inputs for exponent rewriting and the lower cardinality bound. Each pair is graph-nested and locally separate. Neither comparison derives a size estimate from a minor order.

## Exactly what the frame input buys

**Conditional deduction.** Keep the hypotheses of [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L36-L296), including [LatF](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L255-L255). Work past its threshold. Write $S$ and $u$ for [sFrame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L131-L132) and [uFrame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L134-L135) at one record. By [Lat_at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L185-L186) all ranks are positive and each mean slope is bounded by its maximum. Since the words form a finite nonempty set, $S$ is a rank-weighted mean of the shifted slopes bounded by the maximum of the shifted maximal slopes. Thus $u\ge0$. Put

$$
 D=(1-\mathrm{delp})^{-1},\quad C=S-\log |W|-\mu_{\rm dual},
 \quad H=\max(0,S-\mu_{\rm minDual}),\quad
 T(t)=4u\log(1+t/u).
$$

Here $W$ is the word type. The [row data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataRows.lean#L36-L168) at line 70 give $\mathrm{delp}\le1$. Use Lean's total real division, so $D=0$ at equality and $T=0$ identically when $u=0$. In all cases $D\ge0$.

For fixed nonnegative upper parameters $\bar\eta,\bar e$, set $B=\bar\eta+4\sqrt{\bar e}$. Then [Frame_at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193) is **equivalent** to

$$
 C\le D\bigl(T(H)+BH\bigr). \tag{1}
$$

The original witnesses have coefficient at most $B$. Replacing them by their upper bounds preserves every inequality because the tested height is positive. For those upper bounds the right side is continuous and nondecreasing on the nonnegative half-line. When $H>0$ the original test includes $H$. When $H=0$ take the limit from positive heights. Conversely (1) implies the test for all eligible heights, with the upper bounds themselves as witnesses.

The least allowed coefficient is $\max(0,(C/D-T(H))/H)$ if $DH>0$. At $DH=0$ the right side of (1) vanishes. The required coefficient is then zero for $C\le0$ and no finite coefficient suffices for $C>0$. This convention prevents losing the zero-height obstruction by division.

At all sufficiently large $x$, [FrameF](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L258-L260) therefore amounts to (1) **for every record** with $B=6/x^{CH}$. Necessity follows from its bound. For sufficiency take the same $\bar\eta=B$, $\bar e=0$ everywhere and use these parameters locally too. The restriction $\bar e\le1/4$ survives. This removes no other arithmetic or lattice hypothesis.

### What a single downstream construction needs

In [linkCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean#L36-L296) lines 112–125, 141–150 and 219–248 we have $a=xb$, $b>0$, $x\ge1$, $\varepsilon>0$ and $n_T\ge1$. With these same data the extra inequality in [ErrWindows](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L43-L45) reduces by cancellation of $b$ to

$$
 B x^{CH}\le K n_T x^{1+\varepsilon}. \tag{2}
$$

Consequently, fixing the witnesses for the other inputs, **any positive** $K\ge\max(0,C_d,C_c,C_s,C_1,C_l)$ works for this construction under the original hypotheses. Keep the clipped $C_d$ in [mkC](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L839-L839). The [constant bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L23-L26) in [ErrWindows0](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L28-L41) follow directly from this maximum and the original signs. Replace the threshold by its maximum with $6/K$. Then $K n_T x^{1+\varepsilon}\ge Kx\ge6$, which proves (2). Every other field of [ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L114) stays unchanged. In particular the exponent $C.eDiv+C.eLoss+3$ is unchanged. The subsequent [LargeX](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L52-L52) test still needs its logarithmic and [KBig](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L21-L21) bounds.

More generally, under the other linkCore hypotheses, a fixed positive $K$ satisfying the same lower bounds suffices if eventually on the window (1) holds on all records with $B=K n_T x^{1+\varepsilon}/x^{CH}$, where $n_T$ is the cardinality of the family's common top set at $x$. Take $\bar\eta=B$, $\bar e=0$ after choosing $x$. Lines 96–99 use the record bounds, lines 158–168 and 207–211 use their signs and comparisons, and (2) replaces the sole use of the constant 6 from the frame assumption. This is a sufficient replacement at this consumer. The displayed scalar conditions alone need not imply FrameF's bound of 6.

**Negative controls.** At $x=8$, $\varepsilon=1/3$, $CH=2$, $K=1$, $n_T=2$, the coefficient $1/2$ saturates (2) at 32 and exceeds the old allowance of 6 after scaling. With $u=0,D=H=1,C=1/2$ the smaller coefficient fails (1). With $D=0$ and $C>0$ no coefficient works. With $H=0,D=1,u=0,C=1$ a test only at height one accepts $B=1$, while smaller positive heights fail. These scalar examples test implications among the displayed inequalities. No realization by an arithmetic family is asserted.

## Reading conventions and disagreements

At countIV (1359889, lines 54–59), the application to the conductor at line 59 depends on a rewrite at line 56. The initial provisional pass treated the change of level as a direct transport. Applying the rewrite exclusion consistently moves the pair 1334904 and 1359876 from feeds to separate. Allowing that transport alone would give 181 feeds and 2,225 separate. The 36 disputes below concern a different set with two readings.

The [calls](receipts/paths30-calls.csv) are source judgments about the displayed application. The [token index](receipts/paths30-tokens.csv) maps direct theorem IDs to possible last-name occurrences. Repeated names and overloads require the surrounding expressions. A token alone cannot establish attribution. For instance two distinct isomorphism transports in [unlEnd3E](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/LinkedUnramifiedChains/LogarithmicNormBounds/BlockValuationRep.lean#L232-L346) share the short name at line 304. The 57 implicit inputs lack an explicit matching token in their span.

| First applicable label | Rule | Pairs | Of which nested |
|---|---|---:|---:|
| context | At least one implicit input | 979 | 227 |
| feeds | One result supplies an argument to the other | 180 | 6 |
| joint | Both supply arguments in one displayed application | 347 | 25 |
| separate | No immediate application above was identified | 2,226 | 171 |

We follow local names, direct specialization, projections, extracted witnesses and lambda bodies. A function built with a definition may still carry an explicit proof argument. We stop at a further theorem, arithmetic derivation, tactic rewrite or separate constructor. Zero as a recipient denotes a local hypothesis or a displayed tuple at that level. Distinct zero-recipient rows are separate applications. We retain both relations for 33 pairs, counting them under feeds. A pair can be essential to a longer argument while classified separate.

Two readings covered 1,838 pairs in 12 bodies. The other 1,894 in 32 bodies are provisional single readings. [All 36 differences](receipts/disputes30.csv) are retained, including one affecting only the common recipient.

- **29 at 1038943.** Lines 71–77 supply restriction and cup functions built using definitions. The continuity theorem and its composition count as arguments carried into the comparison at line 69. This adds two feeds and 26 joint labels. The pair of the two continuity inputs already had a feed and acquires the common recipient.
- **Three at 173836.** At line 90 the order comparison needs a rewrite. At line 159 the positivity result enters the tuple via a further multiplication theorem. These three pairs stay separate.
- **One at 1361228.** Lines 50–51 of [frob_val](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L34-L53) directly apply the coprimality component of the place facts in a lambda supplying the cyclotomic result. Count a feed.
- **Three at 1361230.** The coprimality proof from line 66 goes straight into the power result at 69, 79 and 93. The order comparison at 76 instead uses the power, a derived order identity and transport. The comparison at 62 rewrites with idempotence. Count one feed and two separate pairs.

## Replay and remaining work

From the review directory run [paths30.py](paths30.py) against the [original inputs](address-replay.md), Review 27 outputs and pinned source.

~~~sh
python -B paths30.py "$work" "$index" "$w" "$lean" "$out"
~~~

The script checks 748 declaration locations across 444 files at the pinned Git revision, verifies the index and distance digests, validates 111 application groups against the direct input sets, and reconstructs the count tables. It checks the coefficient test on 11,340 rational choices with a fixed abstract logarithmic term, then 16,000 exact scale comparisons with $x=r^3$, $\varepsilon=1/3$, $CH=2$, yielding 11,796 fits and 4,204 misses. The continuity argument above covers arbitrary real parameters. These checks do not rebuild Lean.

Among earlier pairs in this selection, [29 distances](receipts/paths30-distances.csv) change on expanding through intervening constants, including two formerly non-nested pairs. Over all 6,600 prior readings, the earlier recorded distances give 472 nested cases and the expanded projection gives 493. The new rows have distinct original ordinals and expanded offsets and overlap none of those prior readings. This reaches **10,332 locally read addresses**, of which **922** are nested on the expanded projection.

| Overlapping structural population | Total | Outside recorded local readings |
|---|---:|---:|
| Theorem helpers | 4,880,686 | 4,870,354 |
| Including prefix definitions | 4,887,207 | 4,876,875 |
| Expanded union for the five roots | 58,028,979 | 58,018,647 |
| Nested within that union | 7,384,307 | 7,383,385 |

The archived inventory uses different exclusions and stays separate. The readings carry no new historical witness credit. The independent full-path inventory, within-declaration compositions, second readings, and source-by-source historical comparisons remain open. The universal reconstruction claim remains conjectural.
