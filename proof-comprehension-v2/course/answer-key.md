# Day 10 · Answer key and scoring guide

Open this page once all ten responses have been locked. Each numbered paragraph contains five independently scorable elements worth 2 points apiece. Award 1 point for a correct but materially incomplete element and 0 for an absent or incorrect element. An equivalent derivation earns full credit. A named theorem with no account of what it does earns no credit for a derivation. For the two source-audit problems, a claimed source step needs a correct declaration or a line that contains the step for full credit. Preserve the score on the first attempt even if the repair is successful.

## 1. Conductor descent, reflection and the boundary

1. The only new prime in 45 relative to conductor 5 is 3. Its factor is $1-\xi(3)3^{-s}$.
2. Its second term has modulus $3^{-3/10}<1$. Thus the factor is nonzero, and the zero descends to the primitive $\xi$ at modulus 5.
3. Completing the L-function and using the primitive functional equation transfers the zero to $\xi^{-1}$, still of conductor 5, at $1-s=7/10-2i$. The gamma factors used here are regular and nonzero.
4. The reflected real part exceeds $1/2$ and the point differs from 1. Right-half-plane nonvanishing contradicts this zero.
5. For $s=-8$, the reflected point is $9$ and the cosine multiplier is $\cos(9\pi/2)=0$. This is an excluded trivial zero of ζ. [Nonvanishing of the local factors](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean#L7) · [Primitive-character proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/CritLine.lean#L11) · [Functional equation and the cosine test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5)

## 2. Residue of a changed family

1. Integrating the two powers over $[n,\infty)$ gives $n^{-s}[(s-1)^{-1}-s^{-1}]=n^{-s}/[s(s-1)]$ for $\Re s>1$.
2. The logarithmic derivative contributes residue $-m$ via $-L'/L$. Thus the common geometric factor is $-1/[\rho(\rho-1)]$.
3. Taking the real part in the original family produces half the character-plus-inverse combination. Here the weighted multiplicity is $4(0+3)/2+(1/2)(2+2)/2=7$.
4. With second weight $-3$ it is $6-6=0$; cancellation becomes possible.
5. For nonreal $\rho$, the weighted scalar 7 is positive and the resulting complex residue is nonzero. Strict positivity of the residue itself is available for a *real* zero inside the strip. [Mellin transform of a nonprincipal character](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/mellinGchiOfNeOne.lean#L116) · [Actual positive-weight family construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean#L248)

## 3. Recovery of a contradiction at the same orders

1. With positive weight $w_k$, the triangle inequality gives $|A_k(\sigma+it)|+\Re A_k(\sigma)\le\int (|g|+g) w_k$.
2. On the good window the integrand uses $2\max(g,0)$, hence the negative dip costs zero there. A coarse growth bound and a separately estimated tail control the complement.
3. Even and odd subsequences can be disjoint. Such bounds by themselves do not yield incompatible estimates at a common order.
4. The window chooses $k$ near $(1+\delta/2)\sigma\log Y$. The expansion about a center with a unique nearest pole supplies its leading term and a smaller Cauchy error for *every* sufficiently large order, including those selected by the windows.
5. With an off-axis pole the real-axis disk is pole-free and its signed moment is too small to cancel the leading pole. For a real nearest pole the real residue has the favorable positive sign, giving a lower bound on-axis. [One-sided derivative inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindowIneq.lean#L27) · [Choice of the window orders](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauTails.lean#L80) · [The two lower-bound arguments](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/landauWindow.lean#L86)

## 4. A subgroup with four surviving characters

1. The subgroup consists of $0,4,8$; its average is $(1+\exp(2\pi ij/3)+\exp(4\pi ij/3))/3$.
2. It equals one precisely for $j=0,3,6,9$, and otherwise equals zero. Thus the two requested averages are respectively zero and one.
3. Removing the retained labels leaves $3,9$.
4. The triangle inequality bounds the sum of their norms by $2M(x)$ given the individual hypotheses.
5. Orthogonality identifies the survivors but yields no pointwise estimate for their prime sums. In the release the host's bounded-character condition supplies it; the full annihilator cardinality $4o$ gives a convenient upper bound. [Individual estimate and cardinality bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/SigALe.lean#L42)

## 5. Integral and metric information

1. Entrywise $M^3=(1,8)\equiv (1,11)\pmod3$. The cross difference is $11-8=3$.
2. Since $w^2=3$, $w$ divides that difference. In the quotient by $(w)$ one has $3=0$, so the surviving zeroth-row products agree. No inverse of a coefficient is required.
3. The image of the integer lattice has rank 2 and covolume 8 in its Euclidean span.
4. Its slope is $-\log(8)/2$ and the operator norm is 8. These describe two distinct metric quantities.
5. To conclude a geometric excess bound one must realize the divisor and metric estimates for the same transported data or family, control their sizes along the chain and match the geometric count and its main term to the finite arithmetic sum. No cross-identification came with the two examples. [Divisibility in the quotient](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132) · [Image-lattice comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/SlopeInequality.lean#L111) · [Geometric excess](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37)

## 6. Three compatibility choices

1. On the grid with parameter $\max(C_0,C_1)$, evaluations and row functionals both hold. Their suppliers can start at different thresholds.
2. The volume statement and the row functionals are transported to the same strengthened extension. The linked-bundle assertion `ExBL` is supplied separately from the assertion that all relevant rows satisfy the estimates; both enter the nonempty definite-side package.
3. The allowable ceiling is the smaller of the positive ceilings for existence and closure. After fixing an admissible $\varepsilon$, obtain $K$ first.
4. Then select one family $F$ and choice data $CH$ at that $K$. The closure bounds are specialized to that very pair.
5. At each sufficiently large $x$ in the window, geometric data give index $i$; the arithmetic hypothesis for all indices applies at the same $i$, for its host and finite set. The witness may vary with $x$. [Two thresholds and compatible covolume data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L55) · [The existence input](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/HypothesesNonemptyOfUnramifiedExponents.lean#L43) · [One family and its data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L23) · [One host index](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L21)

## 7. One scalar before every vector

1. For fixed representation, measures and square data the comparison scalar is $cs=-2i\ne0$ before either vector is supplied. At the specified $h$ the left value is $(-2i)(1-i)=-2-2i$.
2. For every admissible B-side $\Phi'$ there is a B-side $\Phi_0$. Their difference belongs to the finite relations, so the two give the same class in the coinvariants.
3. The moderate-integral condition is supplied for that $\Phi_0$, furnishing control of its absolute integral as a function of $h$.
4. For every admissible A-side $\Phi$ with $p\Phi=p'\Phi_0$, the two period functions agree up to $cs$; linearity pulls the kernel scalar out of the model integral.
5. Scalars varying with the vector do not necessarily respect vector addition. A uniform scalar on the common quotient allows the model comparison to apply to a finite sum as a whole. An explicit counterexample with distinct diagonal entries is sufficient. [Type and quantifiers](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/ThetaIntegralsAgree.lean#L36) · [Choice of scalars and transport](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedSquareThetaIntegralsEq.lean#L24)

## 8. Bound every finite set on one interval

1. $\lfloor\log_3(31)\rfloor=3$. The strict condition means $81\mid h-2$, so the only twist is $h=2$.
2. The weak condition means $27\mid h-2$, allowing $2$ and $29$. For the strict test two distinct solutions in range differ by a nonzero multiple of 81, which is too large.
3. A bounded number of exceptional twists yields finitely many forbidden multiplicative ranges for the scale. On a logarithmic axis the interval-selection recursion avoids their union, spending a bounded depth at each removal and leaving one shared interval.
4. Natural-number conversion can send an infinite length to zero, so finiteness must be asserted separately. A bound $B(S)$ can grow arbitrarily with $S$; the quantified bound needs one $B$ for *all* finite sets.
5. At the same field, scale and cutoff the total is bounded by $B_2\log2+B_-+B_+$. For odd primes the two eigenspace lengths recombine, and the singleton coefficient prime 2 carries its logarithmic weight. [Strict balls and their union](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Exc.lean#L14) · [Induction and endpoint choices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LayeredIsomorphisms/Window1.lean#L20) · [Both conditions in VVle](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean#L12) · [Finite lengths and the exact sum of the three budgets](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L127)

## 9. Rescale a changed exercise

1. The largest $x$ occurs at the right endpoint. $(kW)^{5/4}\le W^2$ gives $W\ge k^{5/3}$.
2. Since $x=kz$, the cutoff inequality becomes $k^{75}\le z^2$. The smallest $z$ occurs at $x=kW$, giving $W\ge k^{75/2}$.
3. Both endpoint conditions are necessary for their respective assertions. Their joint threshold is $\max(k^{5/3},k^{75/2})=k^{75/2}$ for $k>1$. Under this larger cutoff bound the separate size condition follows automatically.
4. Multiplying the dyadic inequalities by $c=k^p$ gives $x^p\le c2^{e(z)}\le2x^p$. The integers and changed exponents here model the transfer step.
5. The field for the chosen host must actually be one covered by the arithmetic window for the fixed character and chosen auxiliary primes. The character-kernel identity establishes its eligibility; character estimates and the cohomological budget must both hold for it. [Order, cutoff and budget inequalities](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L58) · [Applying the budget to this field](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ShortNorms/supplyOfAdmOf.lean#L129)

## 10. A complete defense

1. Fix the primitive target and its cyclic level before any family choices. An admissible numerical pair is $\varepsilon=0.0005$, $\theta=0.51$, since $0<\varepsilon<0.001$ and $0.5+9\varepsilon=0.5045\le0.51<0.517$. In the covered specialization $e_D=2,\ e_L=0$.
2. The constructed local–global row supplies representation/compatibility data used by the literature package, and also enters the separate arithmetic window proof. The argument obtains a family for the selected $\varepsilon$ and cohomology plus character bounds for the same eligible field, with host index allowed to vary with $x$.
3. Give one well-typed joint implication. For example, local theta matching and global integral comparison on compatible test data, rationality/evaluation and covolume control on the same grid, together with a linked-bundle existence assertion, feed the definite-side construction. Or explain how geometric excess, finite Fourier projection and host control of the discarded characters combine for a fixed host. A triangle in a graph is insufficient justification on its own.
4. On arbitrarily late *whole* windows the fixed level's real weighted prime sum satisfies $G_\Lambda(y)\le y^{0.5045}\le y^\theta$ for $y\ge1$. The positive-weight analytic family represents that same level. The window criterion thus rules out the given zero to the right of $\theta$.
5. Identify a substantial invoked result, its actual output and where the route consumes it. For example, an independent reconstruction of the local–global row needs its seed, congruences and the descent and local-compatibility construction. A recorded proof-body edge establishes a formal dependency; it cannot supply a reader's mathematical reconstruction of those inputs. [Closed row used by the endpoint](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean#L6) · [Row to window](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean#L4) · [Definite-side assembly](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L44) · [Cyclic target at the window](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean#L26) · [Level theorem, choices and invocation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L68)

## Record and repair

Total the ten scores. The course target is **80/100 and at least 6/10 on each of 3, 6, 7 and 10**. Record predicted and actual scores, absolute prediction error, actual minutes, which source references you used, and which result remained a quoted input. Keep these fields alongside your first answers.

If the analytic comparison failed, redraw the same-order estimates with the real-axis term still present. If choices drifted, put the grid, family and host on separate lines and identify each bound's argument. If the theta comparison failed, write its quantifiers in order and identify the side of each vector. If the whole chain failed, start with the target character, redraw the point where it is retained and reconstruct a path forward. A delayed, changed retest can distinguish a scored repair from retained understanding. This edition has no learner trials, timed completion data, score calibration or delayed-transfer observations.

Return to the examination to compare your first response with the question. [Day 10 examination](defense.md)
