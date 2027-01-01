# G31 and J20 · The signed scalar rows before the frame estimate

**Result.** At a chosen point, one upper bound on a sum of signed scalar rows suffices for the pointwise frame estimate. With this bound at every sufficiently late point we obtain `FrameF`, with room for a positive excess of order $x^{-CH}$. At the source this is equivalent to a common bound on finite prefixes of the actual row energies. The released individual estimates imply a converse constraint on the normalized archimedean integrals. They also force the matrix of shortfalls in those same scalar rows to have small operator norm, even after testing on two independently chosen sets of words. There is a joint bound for these shortfalls and the wordwise rank costs of [Review 25](flags-twenty-five.md). The distinction matters because the one-sum theorem alone allows large individual errors.

These are deductions conditional on the indicated suppliers. The weakened theorem replaces one estimate on the way to the scalar conclusion. It does not produce the stronger intermediate record, reprove the local arithmetic or give a Lean build.

## 1. Which rows

Fix the family and $\varepsilon,CH>0$, then $x$ sufficiently large and **any** point of its fibre. Keep the [order of choices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CountsIrreducibilityConstants.lean#L95-L101), including [the spectral witness at the chosen point](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/AtChoice.lean#L16-L23). The [off-diagonal construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/FlagMeasures/OffK0Closed.lean#L673-L683) goes through [the selected conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/TheoremSConclusion.lean#L68-L82) and [the closed packet witnesses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/TheoremSClosedP.lean#L274-L318). Keep their [ties](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/SpectralTiesReal.lean#L202-L239) to the *same* $T$. Each ordered pair $i\ne j$ has its own terms $X=T.Y.tO\,i\,j$ and its own mass witness $B$. There is no identification of the two carriers on reversing a pair.

The [projection of the closed result](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/LinkSFinalP.lean#L46-L54) takes its first component, the $K0$ norm bound. It [combines cutoffs and applies the estimate to the selected terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/LinkSFinalP.lean#L85-L114) for [`TheoremSSelected`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/ThmSOwn.lean#L669-L674). The [family specialization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkAltAltBis.lean#L34-L48) passes this field to [the off-diagonal branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/LinkSPos.lean#L145-L161). Thus recovering the Hilbert–Schmidt identity at those terms matters even though the closed result displays a second bound in its conclusion.

Write $D_*>0$ for `Dstar`, $P$ for `Dall`, $Q$ for `Drows`, $d_i$ for the positive full `duS`, $n_i$ for the retained rank of `Nu`, and
$$
 R=\sum_i d_i,\quad p_i=d_i/R,\quad s_0=D_*/R,\quad
 d_{ij}=d_i d_j/D_*,\quad \pi=P/D_* .
$$
Use $s=x^{-CH}$, $E=\exp(-x^{\varepsilon/8})$, $b=\exp(x^\varepsilon)$, $h=b^{-14}$, $\theta=b^{-6}$, $g=\exp(6b^{-7})$, $A=(1+b^{-7})e^h$. Here $s$ is the scale from the [word count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L538-L562), independent of any similarly named packet field. In particular $s_0\le s$. At the [design](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesignS.lean#L40-L65) of [Review 24](design-twenty-four.md), the number of words is $\lceil 3\Gamma^2/s\rceil$. The [rank identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L95-L103) and [level interval](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RhoDetPrimeEqMuTildeMulChiPow.lean#L153-L160) give $d_i\Gamma^2/D_*\ge 1-f2^{-k}=1-o(1)$ uniformly. Hence $s_0\le s/[3(1-f2^{-k})]$. All eventual bounds below have a common cutoff over the fibre.

For $i\ne j$ use the real number
$$
 m_{ij}=\frac{X.\mathrm{pairSum}(X.\mathrm{sc}(X.\mathrm{genSet}))}{d_{ij}}
       =\frac{B.\mathrm{Gam1}\,B.\mathrm{Sig}}{d_{ij}}.
$$
It sums the **real parts** of inner products over ordered equal-row, generic, scalar pairs of corank one with the stated multiplier. Compare the [two sums](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L49-L81), [row conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L101-L109), [link](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L422-L433), [size conversion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/TheoremSClosedP.lean#L100-L123) and [substitution](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L1236-L1267). The [main-row estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L381-L398) after the [numerical bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L525-L550) gives $m_{ij}\le A$.

Keep the split, convergence, orthogonality, positivity, all other loop and nongeneric estimates and the numerical hypotheses. In particular the large-corank and generic nonscalar absolute sums are each at most $hd_{ij}$, the corank-one nongeneric signed sum is at most $hd_{ij}$ and the Gram price is at most $g$. The [two separate norm bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L464-L517) apply with the generic scalar coefficient set equal to $m_{ij}$ itself. Before replacing the Gram price by $g$, the nonnegative generic squared norm is bounded by a positive price times the generic quadratic term. This term is therefore nonnegative. It is at most $(m_{ij}+2h)d_{ij}$, so replacing the price preserves the inequality. We obtain
$$
 \|X.\mathrm{part}(\mathrm{genSet})\|^2/d_{ij}\le g(m_{ij}+2h),\qquad
 \|X.\mathrm{part}(\mathrm{ngSet})\|^2/d_{ij}\le 2gh.
$$
In particular $m_{ij}\ge-2h$, even without the main-row upper bound. The identity part vanishes. The [zero degenerate contribution](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/ThmSOwn.lean#L335-L341), [selected off-diagonal use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/ThmSOwn.lean#L894-L921) and [matrix identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1097-L1110) allow us to write, for the full matrices $F_i=\sqrt{\gamma_i}B_i^{\rm full}$ in the common ambient coordinates,
$$
 k_{ij}=\|F_i^\dagger F_j\|_{\rm HS}^2/d_{ij}
       =\|X.K0\|^2/d_{ij}
       \le \phi(m_{ij}),\qquad
 \phi(t)=g\big(\sqrt{t+2h}+\sqrt{2h}\big)^2 .
 \tag{1}
$$
Here $k$ is symmetric even if $m$ is directed. By the [numerical closing inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L206-L209), $\phi(A)\le 1+\theta$ for $b\ge16$. Its proof is also [local](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L232-L240).

### Exact energy before the scalar estimate

The selected [`RowFormC`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/MassDataForm.lean#L24-L35) is stronger than the [implication inside `RowsInput`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean#L314-L335) which reaches the estimate. It is supplied by the [row construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/TheoremSClosedP.lean#L238-L252), [instantiated with the mass and link at this very pair](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/TheoremSClosedP.lean#L74-L86), and [passed through `KVIdentity`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/SpectralTiesReal.lean#L219-L235). In its own coordinates put
$$
 L_{ij}(\rho)=\left\|\sum_p c_{ij}(\rho,p)V_{ij}(p)\right\|^2,\qquad
 \alpha_{ij}=\frac{B.\mathrm{deg}\,B.\mathrm{Coo}\,B.\mathrm{unitLevelVolume}}{B.\mathrm{volZZ}}>0 .
$$
Here $c$ is precisely `rowVec` with label $\kappa$ and scale $nc\prod'_p\mathrm{alpD}$, and $V$ is `VtPt` at the scale $1$. The sums have the supplied convergence. Then
$$
 \boxed{\quad m_{ij}=\alpha_{ij}\sum_{\rho\ge0}L_{ij}(\rho)\ge0.\quad}
 \tag{1a}
$$
Thus the signed sum is nonnegative **after** regrouping. This gives no absolute estimate on its summands.

To verify (1a), suppress the pair and the prefix $B$ in the [mass definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/MemParahoricTimesPrincipalCongruenceIff.lean#L556-L604) and write $U=\mathrm{unitLevelVolume}$, $\gamma=\mathrm{Gam1}$, $d=d_i,d'=d_j$. By the [ordinary, typed and index equations](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/MemParahoricTimesPrincipalCongruenceIff.lean#L637-L645), at each finite factor $\mu K^\mathrm{nat}_p=\mathrm{ga}_p\,\mu K''_p$. Multiply the factors, using $\mu S_p=\mathrm{ga}_p\,\mu S''_p$ and its primed counterpart, to get
$$
 \frac{\mathrm{MM}}{U\mu K}=\frac{\mu K''}{\gamma\mu S''\mu S''{}'} .
$$
Here double primes denote the `pp` level. The [volume, level and column equations](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/MemParahoricTimesPrincipalCongruenceIff.lean#L624-L635) yield $d\mu S''=\mathrm{volHa}/c_0$ since $\mathrm{volN}\,\mu N=1$, and similarly for $d'$. Use $\mathrm{volB}\,\mathrm{volG}=\mathrm{volHa}\,\mathrm{volHa}'$. By [`InForm` and `InMass`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/MemParahoricTimesPrincipalCongruenceIff.lean#L608-L612),
$$
 m_{ij}=\frac{\gamma D_*}{dd'}\,
  \frac{\mathrm{volB}\,\mathrm{Coo}\,\mathrm{MM}}{\mathrm{volZZ}\,\mu K}\,
  \frac{\mathrm{KV}}{\mathrm{n0c}}
  =\alpha_{ij}\frac{c_0 c'_0\,\mathrm{KV}}{\mathrm{n0c}} .
$$
The second equality substitutes $D_*=\mathrm{deg}\,\mathrm{volG}/\mu K''$. Now [the exact row identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/RowFrameCoherence.lean#L147-L164) gives (1a). No division by the integral or by a row norm occurs.

The [Jacobian, normalization and infinity conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/MemParahoricTimesPrincipalCongruenceIff.lean#L618-L622) give
$$
 \omega_{ij}=\alpha_{ij}\,\mathrm{IntN}=\mathrm{deg}\,\mathrm{IntOO}\le1 .
$$
The latter concerns the [actual archimedean integral](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/ClosedLocalOrbits/RealObj.lean#L149-L176) with the [conversion of scales](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/CanonicalAnalyticData.lean#L82-L92). In particular one must retain the factor `kapN` in `Coo` against its reciprocal in `IntC`. Keep the [choices of constants](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L1080-L1090) and [the bound before projection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L1136-L1159) at the same witnesses used by [the pair argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/TheoremS.lean#L45-L48). The existential conclusion of `MainRow` alone does not supply these intermediate estimates for arbitrary witnesses. The upstream quantitative step in [the main-row proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/HermitianCurvatureProofs/GrowthOfBasic.lean#L1135-L1159) bounds **every finite row sum** by $A_{ij}\,\mathrm{IntN}$ with $A_{ij}=(1+B.\delta)B.e1\in[1,A]$. Taking the limit gives
$$
 0\le m_{ij}\le A_{ij}\omega_{ij}\le A\omega_{ij}\le A .
 \tag{1b}
$$
In particular $0\le\omega_{ij}$ follows even when the integral is zero. This identifies a quantitative input before the passage through `MainRow`.

## 2. A sufficient signed total

For the off-diagonal main-row upper estimate alone, assume at every such point
$$
 \sum_{i\ne j}p_i p_j(m_{ij}-A)\le c s .
 \tag{2}
$$
Equivalently the sum of $B.\mathrm{Gam1}\,B.\mathrm{Sig}$ over the ordered distinct pairs is at most $(R^2/D_*)[A(1-\sum_i p_i^2)+cs]$. Choose a fixed $0\le c<6-a$ where $s_0\le (a+o(1))s$. This allows **$c<5$** under the word count alone and **$c<17/3$** at the above design. These are sufficient allowances. No optimality for $c$ is asserted.

By (1a), the following condition on the original rows is equivalent to (2). For **every integer $N\ge1$**, require
$$
 \sum_{i\ne j}p_i p_j\alpha_{ij}\sum_{\rho=0}^{N-1}L_{ij}(\rho)
   \le A(1-\sum_i p_i^2)+cs .
 \tag{2a}
$$
The single prefix length $N$ works simultaneously on all pairs, even with different label maps. Each prefix is bounded by the total, and taking $N\to\infty$ in the finite sum proves the converse. In this formulation the estimate on every finite subset for every pair and the upper bound on each individual archimedean integral in (1b) need not be used to bound the total. The row identity, mass equalities, signs and all independent uses of the original hypotheses remain in place. This reduces the quantitative task to a weighted sum of squared norms of the actual row vectors. It does not establish (2a) from the structural identities alone.

Indeed $\phi$ is concave on $[-2h,\infty)$. Its tangent at $A$ has slope $\lambda=g(1+\sqrt{2h/(A+2h)})=1+o(1)$. Multiply the supporting-line inequality in (1) by $p_i p_j$ and sum to obtain
$$
 \sum_{i\ne j}p_i p_j k_{ij}
 \le (1+\theta)(1-\sum_i p_i^2)+\lambda cs .
 \tag{3}
$$
This step works even with very large terms on a few pairs. There is no passage to absolute values in (2).

Retain the [diagonal estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L142-L156), [Bessel identification and positivity argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1348-L1381), [rank identifications](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L821-L852), [share bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L858-L884) and dimension estimates, so
$$
 \|F_i^\dagger F_i-I\|_{\rm HS}\le E\sqrt{d_i},\quad
 \Delta_i=1-n_i/d_i\in[0,E^2],\quad \pi\le 1+E,\quad 0<Q\le P.
$$
Write $A_i=F_iF_i^\dagger$, $H=\sum_i A_i$ and $H_r=\sum_i F_i V_i V_i^\dagger F_i^\dagger$ with $V_i^\dagger V_i=I_{n_i}$. Then $\operatorname{tr} A_i\ge(1-E)d_i$, $\operatorname{tr} A_i^2\le(1+E)^2d_i$. The trace of $H_r$ is at least $\sum_i(n_i-E\sqrt{n_i d_i})\ge(1-E-E^2)R$ by Cauchy–Schwarz against $V_i V_i^\dagger$. Also $0\le H_r\le H$ gives $\operatorname{tr} H_r^2\le\operatorname{tr}H^2$ by nonnegativity of the trace of $(H-H_r)(H+H_r)$. Expanding the latter square of $H$ as in the [trace identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/TraceConjTransposeMulSelf.lean#L66-L83), and using (3) in place of [termwise estimation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/TraceConjTransposeMulSelf.lean#L222-L281), gives
$$
 \frac{P\operatorname{tr} H_r^2}{(\operatorname{tr}H_r)^2}
 \le \frac{1+E}{(1-E-E^2)^2}
 \left[(1+\theta)(1-\sum_i p_i^2)+\lambda cs+(1+E)^2s_0\right]
 \le 1+(a+c+o(1))s .
$$
The [sum of the compressed diagonal deviations squared](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L46-L57) is at most $E^2 R\le 2E^2\sum_i n_i$ by contraction. Since $E,\theta=o(s)$, take $\xi>0$ with $a+c+\xi<6$, $\eta_B=(a+c+\xi)s$, $e_B=2E^2$. Then eventually $0\le e_B\le1/4$ and $(\eta_B+4\sqrt{e_B})x^{CH}\le6$ simultaneously on the fibre.

Apply [the sharp flat lattice theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L194-L213) with the original [geometric](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L679-L689) and [numerical](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L563-L600) inputs, for every admissible positive $HH$ at the actual `sFrame` and `uFrame`. Subtracting the nonnegative log cardinality on the left gives [`Frame_at`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L188-L193), with $\eta=\eta_B,e=e_B$. The cutoff and these witnesses satisfy exactly [`FrameF`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L258-L260). At the [global use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L702-L721) the separate [rank argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1424-L1462) only needs the diagonal. Thus this replacement preserves the subsequent inference with all remaining inputs fixed. One must bypass the proof through individual `LinkS` off-diagonal inequalities. Threshold choices and the other outputs of the original suppliers are retained.

The distinction is strict for the abstract scalar and matrix estimates. Repeat an orthonormal basis of $\mathbb C^d$ exactly $n$ times, each vector a singleton word, $P=D_*=d$, and put $m=k$. Then $k=d$ for distinct copies of the same vector and zero for orthogonal pairs. The left side of (3) is $(n-1)/n$, and (2) holds with $c=0$. The individual estimate fails on duplicates for $d>A$. This example makes no claim to realize the packet arithmetic.

## 3. What the released pair estimates force

Restore every individual main-row estimate $m_{ij}\le A$. Off the diagonal let $Z_{ij}=1+\theta-k_{ij}$ and $M_{ij}=A-m_{ij}$. Give both matrices zero diagonal. Subtract the two values of $\phi$ in (1) to obtain
$$
 0\le gM_{ij}\le\phi(A)-\phi(m_{ij})\le Z_{ij}.
$$
Use the operators $(Za)_i=\sum_jp_j Z_{ij}a_j$ and similarly for $M$, with $\|a\|_p^2=\sum_i p_i|a_i|^2$. Put
$$
 \Lambda=(1+E)^2s_0+1+\theta-(1-E)^2/(1+E).
$$
**For the actual ordered scalar rows, $g\|M\|_{2\to2}\le\|Z\|_{2\to2}\le\Lambda\le(a+o(1))s$.** In particular for any two sets $S,T$, including overlapping ones,
$$
 \sum_{\substack{i\in S,j\in T\\i\ne j}}p_i p_j (A-m_{ij})
 \le \frac{\Lambda}{g}\sqrt{p(S)p(T)} .
 \tag{4}
$$

For a real nonnegative vector $v$ form $H_v=\sum_i v_i A_i$, $H_v^0=H_v-(\operatorname{tr}H_v/P)I$. A direct trace expansion gives
$$
\begin{aligned}
 &\langle v,Zv\rangle_p+(1+\theta)\sum_i p_i^2 v_i^2
       +\frac{D_*}{R^2}\|H_v^0\|_{\rm HS}^2\\
 &=(1+\theta)\Big(\sum_i p_i v_i\Big)^2
   -\frac{D_*}{P}\Big(\frac{\operatorname{tr}H_v}{R}\Big)^2
   +\frac{D_*}{R^2}\sum_i v_i^2\operatorname{tr} A_i^2
 \le\Lambda\|v\|_p^2 .
\end{aligned}
\tag{5}
$$
The last step uses the diagonal bounds, $\pi\le1+E$ and Jensen's inequality. Since $Z$ is symmetric with nonnegative entries, the absolute value of its quadratic form on any complex vector is bounded by the form on its coordinatewise modulus. This proves the norm estimate for $Z$. Entrywise domination gives $g|Mv|\le Z|v|$, including for directed $M$. Test on the two indicators for (4).

There is also a consequence **before** evaluating those rows. Under the original hypotheses the entrywise decomposition
$$
 M_{ij}= A(1-\omega_{ij})+(A-A_{ij})\omega_{ij}
          +(A_{ij}\omega_{ij}-\alpha_{ij}\sum_\rho L_{ij}(\rho))
 \tag{4a}
$$
has three nonnegative terms. Each of the three zero-diagonal matrices therefore has norm at most $\Lambda/g$, and (4) holds for each or any sum of them. For example, if $\mathrm{deg}\,\mathrm{IntOO}\le 1-t$ on all distinct pairs in $S\times T$ with $S,T$ disjoint and $t>0$, then $\sqrt{p(S)p(T)}\le\Lambda/(gAt)$ provided both sets are nonempty. This is a necessary lower bound on the archimedean energies in aggregate, derived from the release's upper comparisons and simultaneous realizability in $P$ dimensions. Arbitrary admissible mass data without that common realization need not obey it.

### Simultaneous control of rank costs

For a dual subspace $U$ in [Review 25](flags-twenty-five.md), let $\Pi$ project orthogonally onto its Riesz representatives in the first $Q$ rows, $q=\dim U/P$ and $r_i=\operatorname{rank}(\Pi F_i V_i)$. These are exactly the wordwise costs there. In particular $q$ uses $P$ even though $U$ lies in the dual of a $Q$-dimensional space. Define
$$
 T_v=\Lambda\|v\|_p^2-\langle v,Zv\rangle_p-(1+\theta)\sum_i p_i^2v_i^2 .
$$
Uniformly for every $U$ and $v\ge0$,
$$
 \sum_i p_i v_i(q-r_i/d_i-\Delta_i-2E)
 \le \sqrt{\pi q(1-q)T_v}.
 \tag{6}
$$
Indeed $\operatorname{rank}(\Pi F_i)\le r_i+d_i-n_i$. In the input restrict to the orthogonal complement of its kernel, of dimension $t_i$ at most this number. The trace of $\Pi A_i$ is bounded by the trace of $F_i^\dagger F_i$ there, at most $t_i+E\sqrt{t_i d_i}$. Thus the left side is at most $\operatorname{tr}((qI-\Pi)H_v)/R$. This last expression is unchanged on centering $H_v$. Apply Cauchy–Schwarz with $\|qI-\Pi\|_{\rm HS}^2=Pq(1-q)$ and (5). The term $\langle v,Zv\rangle_p$ can be replaced by $g\langle v,Mv\rangle_p$ to use scalar data alone. Dropping both deductions in $T_v$ and testing on the positive parts yields
$$
 \sum_i p_i(q-r_i/d_i-\Delta_i-2E)_+^2\le\pi\Lambda q(1-q).
 \tag{7}
$$
Thus (5) charges large scalar shortfalls and simultaneous rank losses against one bound. Applying a global centered rank estimate to the union of the words would lose this dependence.

### Integration on the selected slopes

Use the [normalized labels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L216-L275) $x_{ik}=2\,\mathrm{slopeList}+c_K-h_i$ and $y_k=2\,\mathrm{slopeList}+c_K$, with multiplicities divided by $[K:\mathbb Q]$. Write $m=\min y_k$, $\mu_C=Q^{-1}\sum_k y_k$. Fix $z>m$ and let
$$
 \beta_i=\frac{\sum_k\min(z-m,(z-x_{ik})_+)}{d_i(z-m)},\qquad
 \bar q=\frac{\sum_k(z-y_k)_+}{P(z-m)} .
$$
At $m<u\le z$ take the annihilator of the retained target step. Then $q$ is its discarded count divided by $P$, and $r_i$ is at most the discarded count of word $i$ by [step inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) and [the auxiliary coordinates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L68-L112). Replace $r_i$ in (6) by these upper bounds and integrate with fixed $v$. Concavity of $\sqrt{q(1-q)}$ gives (6) again with $q=\bar q$ and $r_i/d_i=\beta_i$. In particular let $q_*$ be the largest $q$ in $[0,Q/P]$ satisfying
$$
 \sum_i p_i(q-\beta_i-\Delta_i-2E)_+^2\le\pi\Lambda q(1-q).
$$
The admissible set is a closed interval containing zero by convexity after moving the right side to the left. Its endpoint follows by solving quadratics between the finitely many breakpoints. Then
$$
 \mu_C\ge z-\frac{P}{Q}(z-m)q_* .
$$
This is a wordwise numerical test with no optimization over subspaces. It can be intersected with the earlier tests. It does not assert strict improvement at every arithmetic point.

### An extremal check

Take $n$ mutually unbiased bases of $\mathbb C^d$, as singleton words with $D_*=P=d$, $R=nd$. Such bases exist for $1\le n\le d+1$ at odd primes $d$. Use the coordinate basis and vectors $d^{-1/2}\exp(2\pi\mathrm i(at^2+bt)/d)$ indexed by $t\in\mathbb F_d$, one basis per fixed $a$ with $b$ varying. Orthogonality is a geometric sum. For distinct $a$, square the modulus of the unnormalized sum and put $r=t-t'$. The sum over $t'$ vanishes unless $2(a-a')r=0$, so the squared modulus is $d$.

In the zero-error limit $E=\theta=h=0$, $g=A=1$ and $m_{ij}=k_{ij}$, the matrix $Z$ consists of $n$ disjoint complete graphs without loops. Its weighted norm is $(d-1)/(nd)$ against $\Lambda=1/n$. The diagonal term in (5) supplies precisely the missing $1/(nd)$ on a basis indicator. Taking $U$ on $qd$ coordinate axes gives left side $q^2(1-q)/n$ in (7), against $q(1-q)/n$ on the right. With $q=1-1/d$ both ratios tend to one. This verifies sharp leading constants in the abstract matrix comparison only.

## 4. Scope and prior evidence

The [J20 distinction](j20-review.md) persists. The fifth `LinkG` field is not a new source of the signed sum. The step above is on the [parallel frame route](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L701-L737), upstream of the [scalar specialization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean#L68-L93). No implication from minor divisibility to the scalar row estimate has been used.

Two additional passages in previously inventoried articles document the earlier trace argument. K. Mahesh Krishna, [arXiv 2201.00980v1](https://arxiv.org/abs/2201.00980v1), [trace comparison](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/120446/source0.tex#L353-L361), [separation of the diagonal](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/120446/source0.tex#L362-L374) and [unit-diagonal specialization](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/120446/source0.tex#L391-L398), bounds the sum of ordered products by separating the diagonal and using a maximum. Use only the finite Hilbert specialization with $n>1$ and $n\ge d>0$. Dongwei Chen, Emily J. King and Clayton Shonkwiler, [arXiv 2601.08028v1](https://arxiv.org/abs/2601.08028v1), [mixed coherence](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/192568/source0.tex#L641-L656), control the paired diagonal by trace and subtract its contribution from a potential bound before passing to a maximum. Compare [the actual release calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/TraceConjTransposeMulSelf.lean#L222-L281) and [its use](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/TraceConjTransposeMulSelf.lean#L570-L605). This is evidence for the trace and diagonal calculation. Neither passage supplies the signed packet estimate, the selected arithmetic, or evidence of influence on the authors.

[Exact finite tests](g31scope26.py) check the supporting line, the normalization of the row mass, Gauss sums by counting phases, repeated bases, weighted trace and rank inequalities, directed subset bounds, and sample coefficient budgets. The checks concern finite instances of the deductions.
