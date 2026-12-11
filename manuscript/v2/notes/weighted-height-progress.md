# Weighted Hodge heights and sparse tests for the prime window

## What changed

The preceding chapter determined an exact scalar height, leaving arbitrary weighted heights undetermined. This chapter derives an inequality for the actual weighted discriminant using two different methods. Arithmetic slope and projective quotient calculations apply on a given regular compact surface with the specified polarized family, lattice comparisons and generating twists. Explicit small cuts, curvature bounds and a comparison of logarithmically singular heights transport the inequality to a weighted root term. Formula (F2) bounds it by the ordinary height and degree of the same test cycle on a fixed model. Variation of the constants and heights across models is the remaining quantitative problem.

For each fixed primitive character, its cyclic family satisfies the analytic zero exclusion if the verified upper bound for its centered prime sum is available near every argument in cofinal power windows, with a fixed positive power saving in the distance. Any fixed kth-power grid, or kth powers of primes in a fixed Frobenius class, suffices. A more sparse logarithmic grid detects any attained rightmost zero. The printed result makes no attainment assumption for the first criterion.

## Which attempts worked

| Attempt | Outcome and remaining qualification |
| --- | --- |
| Infer equality of individual Hodge degrees by permuting the component index | Earlier counterexample still applies. The new inequality on individual test cycles avoids this inference. |
| Compute every coefficient as an independent unknown | Exact division of the source weight produces a common integer gap sequence on the host. On the explicitly parameterized family four coefficient vectors suffice; removing the whole scalar leaves three moment directions. |
| Apply arithmetic Bogomolov directly to each original eigenblock | Its sign gives a lower bound on the discriminant, and generic semistability is unavailable in general. Instead filter by generic slopes, bound each upper second character on the semistable factors, and apply the result to complementary weights after using the whole scalar. |
| Bound every discriminant by a projective height | Cotangent Hodge semipositivity and global generation make the twisted tautological quotient and determinant lines nef. The two finite lattice changes can be paid separately by the generating twists, root discriminant and the Hodge–Tate correction. Formula (1) retains just a single total determinant height. |
| Assume an ordinary cut can be chosen small at all places | The explicit inclusion–exclusion polynomial avoids finitely many point specializations including vertical ones. Its exact unit Fubini–Study norm makes the aggregate terminal height estimate uniform across the chosen tree on a fixed root. |
| Treat a signed Hodge curvature as if it vanished | Projective Segre and Chern positivity give a two-sided bound by total Hodge curvature squared. At the last rank-one tail the degree-two character cancels in pairs. At other stages the metric-restoration error is charged against its negative curvature bound. |
| Apply the pre-log-log height theorem directly to the source cutting line | The determinant can contract flag directions. Adding the same ample line to the singular and smooth metrics gives an ample generic line, preserves their metric ratio, and dominates the residual integration measure. The ordinary projective height and degree in (F2) suffice on that model. |
| Import a global unitary Hodge-volume formula into every flag stage | On the matching imaginary-quadratic self-dual model the formula evaluates a pure determinant term. The exceptional logarithmic derivative has coefficient (n−2)². Levels, metrics, signatures, mixed terms and multiple embeddings still matter on the moving hosts. |
| Sample only some points or primes with positive density | Density alone does not bound the gaps in the real argument of the prime sum. A power-saving gap is sufficient by the centered derivative bound and oscillation. A fixed-field short-interval theorem produces such a grid, still requiring the height ceiling on that grid. |
| Replace each power-saving mesh by a logarithmic grid without extra hypotheses | Absolute convergence and recurrence give a detection theorem when the rightmost zero line is attained. The nonattained supremum case retains the power-saving criterion. |
| Estimate the prime mass in each sample gap separately | The exact signed moving-average formula allows positive and negative gap errors to compensate. It leaves a quantitative arithmetic condition that is not yet proved on cofinal windows. |

## Verification

The paper contains 20 pages, a native vector figure, and references to the original proof commit 40e56bab026552e089d7afcfeff08d2defb9c005. Read the ZIP's README and manifest to replay the arithmetic checks and identify the original source line ranges. The checks compare the Green formula to a separate ramp antiderivative on 24 windows with maximum discrepancy 1.06 × 10⁻⁷¹. They also check 560 exponent examples, 4,033 finite split-prime sampling intervals, 120 five-place coefficient comparisons, 360 signed slope examples, and 275 finite projective points for the avoidance polynomial. These are checks of the formulas and illustrations. They do not establish a moving-family bound.

The original idea and method coverage remains 255/255 and 58/58. G07 is the scope correction. G08, G13, G14, G17 and G31 remain open. Six connections remain open among 34. Five of five endpoints follow from a shared analytic input, with zero unconditional end-to-end historical reconstructions verified. Further independent review of the new human derivations is outstanding.
