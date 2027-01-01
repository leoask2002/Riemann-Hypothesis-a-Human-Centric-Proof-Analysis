# G31 and J20 · Paying for a period from the gain it retains

At each sufficiently late point of the **same selected family**, one may discard negative net gains place by place. At the other places the period defect away from the level costs at most the local share times the positive net gain, up to the rank ratio. The resulting signed comparison below retains a fraction tending uniformly to one. It uses the two period tests and the height and frame witnesses **before** projection. This is a deduction from those inputs. The construction of the witnesses and a historical application of this whole comparison remain separate obligations.

## One charge on the actual map

Keep [the inputs and notation of the period calculation](period-input.md), including the [period call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ClosedFamilyAdmissibleTwistLink.lean#L12-L31), the [descent data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GroupLattices/LinkGConcreteNoKer.lean#L20-L56) and the [frame](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L519-L600). With [the source normalizations](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataParams₂.lean#L203-L222) set
$$
 z_w=\sum_j\mathrm{gainD}_{jw}-\tau_w,\quad
 G^+=\sum_{w\in\mathrm{supp}} b_we_w(z_w)_+,\quad
 S^+_u=G^++\mathrm{Fo}-E_u,\quad b_w=2\log N\mathfrak p_w/[K:\mathbb Q].
$$
Thus $G^+-\mathrm{Ga}=\sum_w b_we_w(-z_w)_+$. Keep all dropped gains zero. Define $\xi_w=\mathrm{Sig}_p$ when [the orbit set VV](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L285-L296) is nonempty, zero otherwise, and $J=\sum_w b_we_w\xi_w(z_w)_+$ on the same support. Then
$$
 \boxed{\phi_u(S^+_u)\le I_{T,u}+\sigma_u J,\qquad 0\le J\le x^{-\varepsilon}G^+.} \tag{1}
$$
Here $I_{T,u}$ is the original level charge and $\sigma_u=d_*/d_u$. [The level is noninert](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PowFourLtCeilThresholdPrime.lean#L92-L106) and the [net local term there is zero](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PowFourLtCeilThresholdPrime.lean#L186-L209). At an [unserved place off the level](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataExtra.lean#L27-L30), $P_w=R_w$ and [$\tau_w=0$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L336-L351).

At a served place off the level, write $l=\sum_j(F_{jw}-E_{ujw})$. In a basis adapted to $p^{\tau_w}R_w/P_w$, with exponents $\beta_i$, each column of the pairing has order at least
$$
 \max\{\lceil e_w(l+z_w)\rceil-\beta_i,\ \lceil e_w l\rceil\}.
$$
This uses [the unrounded estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean#L206-L221) on $P_w$ and [adm12](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean#L323-L328) on **all** of $R_w$, through [the same period identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GroupLattices/ServJointF.lean#L30-L83). The second estimate is also available at unserved places off the level. Relative to the real target $e_w(l+(z_w)_+)$, a column with $\beta_i=0$ has no shortfall. Even a bad column loses at most $e_w(z_w)_+$. Using real targets here matters. With $e=1,l=0,z=1/5$ the two ceilings differ by one.

At most $d_*\xi_w$ columns are bad. Indeed apply [the earlier cutoff](period-input.md#3-a-bound-for-each-cutoff) at zero. Alternatively open **one slot at a time**, finishing it before the next. The [slot rule](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L197-L215) with singleton $v$ costs $t_v/2$ to open, $D_p+1$ per expansion and $t_v$ to return to dual except at completion, which costs $t_v/2$. After $m$ steps this spends $m(t_v+D_p+1)$. There are at most $m$ images of that singleton's error set of size at most $d_*\kappa_v$. Summing gives $d_*\sum_v m\kappa_v=d_*\xi_w$. [The sandwich](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CornerGLContinuity.lean#L180-L201) uses the remaining $X.\mathrm{ep}(p)$. Modulo the [full product](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L453-L472) the shifted image thus needs at most that many generators. The [saturated injection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean#L1529-L1554) and [extension of the local bases](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/Lemmas.lean#L968-L999) preserve this bound over the DVR, since the nonzero exponents scale by a positive factor.

Consequently each $j$-minor loses at most $e_w(z_w)_+\min(j,d_*\xi_w)$ off the level. The earlier level estimate is unchanged because the target there is unchanged. Sum the place bounds, divide by $d_u$, and only then maximize in $j$. This proves (1). One can take the minimum with [the finer integrated count](period-next.md) at each place with $z_w\ge0$, since the local target is unchanged there. Use zero shortfall when $z_w<0$. The gain and the defect are attached to the same columns.

## The stronger target fits the original height budget

This step cannot be deduced by increasing $\mathrm{Ga}$ in a finished height inequality. In [gainD_sum_le](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/HookProducts/CardLiftsEq.lean#L39-L68) the majorant $gB(p)$ is nonnegative. Since $\tau_w\ge0$, it bounds $(z_w)_+$ too. Thus the [first placewise comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/HookProducts/CardLiftsEq.lean#L70-L96), [polynomial bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/HookProducts/CardLiftsEq.lean#L194-L202) and [power bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/HookProducts/CardLiftsEq.lean#L272-L284) work unchanged for $G^+$. In [the gauge estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/HookProducts/GaugeFormBoundOfUniformSize.lean#L39-L64) substitute this last bound. The other two summands are unchanged.

Write $C_H$ for the original height exponent, $b=\exp(x^\varepsilon)$, $m_0=\mu_{\min C}$ and $p_u=\mu_{\max R,u}-h_u$. At constant zero the [component proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/SlopeExcess/HeightBoundOfComponentBounds.lean#L80-L134) bounds **four** terms by $x^{C_H-1}b$ each. These are the level-zero maximum, $S^+_u$, the negative of [the height plus the mean log of κ](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/SlopeExcess/ConstRankBaseLePolyFourth.lean#L1056-L1060), and the dual correction $-m_0$ plus that same mean log. Use [the height tie](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/Divisibility/RecBridge.lean#L683-L689) and [adm26](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean#L621-L630). The κ terms cancel. We have
$$
 p_u+S^+_u-m_0\le H_0=4x^{C_H-1}b .
$$
There is no increase in the required exponent or change to the original heights.

## Combining the signs

Write $\langle\cdot\rangle$ for the $d_u$-weighted mean. Use the [absolute division estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L580-L591) and notation of [the signed calculation](g31-back.md#3-the-exact-arithmetic-cost). In particular $C_D$ is the sum of the two additive division charges and
$$
 B_u=Z_u-d'_u=E_u+\mu_C+h_u-\mathrm{Fo}-\mathrm{Main}-C_D .
$$
Here $B_u$ denotes a scalar. Keep its **upper estimate** from the actual division and count inputs for a noncircular test. Set
$$
 P(\lambda)=\left\langle I_{T,u}-\mu_{R,u}+
       \max\{\mu_{\max R,u},\lambda+B_u\}\right\rangle,\quad
 \bar\sigma=\langle\sigma_u\rangle.
$$
Use [the lower bound on the target rank fraction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L70-L79) $k=1-\delta\le d/D$. Set $a=x^{-1/2}$ and
$$
 \alpha=\frac{1+a+3x^{-C_H}/(2a)}{k(1-a)}
$$
the result is
$$
 \boxed{\displaystyle
 \mathrm{gapA}\le C_D+\mathrm{ASK}
 -\sum_w b_we_w(1-\alpha\bar\sigma\,\xi_w)(z_w)_+
 -\lambda+\alpha P(\lambda)+\frac{6b}{k(\sqrt x-1)}.} \tag{2}
$$
Indeed apply [the integral lattice test](lattice-live.md) at cutoff $z=\mu_C+G^+-\mathrm{Main}-C_D+\lambda$. Its sufficient width is
$$
 v=\left\langle \mu_{\max R,u}-\mu_{R,u}+\phi_u(S_u^+)+(z-p_u-S_u^+)_+\right\rangle
 \le P(\lambda)+\bar\sigma J .
$$
The equality $z-p_u-S_u^+=\lambda+B_u-\mu_{\max R,u}$ cancels the positive gain between the two sides. Since $z-H_0-m_0\le z-p_u-S^+_u$ for every word, this width also clears [the numerical height condition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L59-L90).

If the real shifts giving $v$ are only approached by rational shifts, use the corresponding widths $v_i=\max(v,\langle g+c_i+(z-p-t_i)_+\rangle)$ tending to $v$. Use $L_i=H_0+v_i$ and take an accumulation point of the two averaged fractions in $[0,1]^2$. All three following inequalities pass to the limit by continuity. When $z\ge\mu_C$ the lower bound on $d/D$ gives the first inequality. Otherwise use $Lq\ge0$ directly.

In [the centered trace estimate](lattice-later.md#a-centered-trace-estimate), use the averaged discarded fractions $q,\epsilon_s$, $L=H_0+v$, with
$$
 k(z-\mu_C)\le Lq,\quad L\epsilon_s\le v,\quad
 q\le\epsilon_s+\sqrt{e\epsilon_s/(1-e)}+\sqrt{\eta q}.
$$
Bound each radical $\sqrt{cy}$ by $ay+c/(4a)$. The [actual frame errors](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L602-L646) satisfy $\eta+e/(1-e)\le\eta+4\sqrt e\le6x^{-C_H}$. Thus $z-\mu_C\le\alpha v+6b/[k(\sqrt x-1)]$. Substitute and use [the gap identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37-L55) to prove (2). By [the component threshold](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/SlopeExcess/HeightBoundOfComponentBounds.lean#L73-L82) $C_H\ge1$, and [the rank deficit](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L55-L57) decays exponentially in a [positive power](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean#L837-L845). Hence $\alpha=1+O(x^{-1/2})$ for a fixed family. Since [$\sigma_u\le 1+b^{-2}$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L305-L311), the retained coefficients are uniformly $1-O(x^{-\varepsilon})$.

**Choosing the cutoff.** The minimum of $\alpha P(\lambda)-\lambda$ occurs at the rank-weighted $1/\alpha$ quantile of $\mu_{\max R,u}-B_u$. Its left and right derivatives are $\alpha$ times the fraction strictly below or at most the cutoff, respectively, minus one. Alternatively take $\lambda=W-R$ from [the original estimates](g31-back.md#4-a-uniform-bound-with-smaller-charges). [Count and local errors](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L19-L42) imply $B_u\le R$. By [the original slopes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L139-L141) and adm26,
$$
 P(W-R)\le W(2+m/k_{\rm rank})+\langle I_{T,u}+f\log(T_u-1)/(T_u-2)\rangle ,
$$
where $k_{\rm rank}$ is the arithmetic rank parameter. This bound uses one-sided estimates and no variation between words.

**Cost control.** For a direct comparison with [the scalar consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L291-L317), use $\mathrm{ASK}-G^+\le\mathrm{ASK}-\mathrm{Ga}$ and bound the period part of the width also by [the measured-share estimate](period-next.md), restricting its proof to positive places. Thus the extra term $\alpha\bar\sigma J$ **in the upper bound** may be replaced by the smaller of itself and $\alpha\bar\sigma L_x m n_T b x^{-8}/2$. This does not assert that $J$ itself obeys that second bound. Estimating the gain by its retained fraction alone may waste more than the scalar window permits. The conditional comparison supplies neither an earlier whole human use nor a new analytic exponent. [Exact tests](cost-fifteen.py) concern these deductions only.

## Earlier use of the cutoff calculation only

[Robert Andrew Martin’s PyPortfolioOpt](https://github.com/PyPortfolio/PyPortfolioOpt/blob/1db089602dee348f1eade9b981ca21cd35f1dcca/setup.py#L12-L19), version 1.4.1, [5 May 2021 snapshot](https://github.com/PyPortfolio/PyPortfolioOpt/commit/1db089602dee348f1eade9b981ca21cd35f1dcca), [credits the Rockafellar–Uryasev formulation](https://github.com/PyPortfolio/PyPortfolioOpt/blob/1db089602dee348f1eade9b981ca21cd35f1dcca/pypfopt/efficient_frontier/efficient_cvar.py#L14-L18). [The program](https://github.com/PyPortfolio/PyPortfolioOpt/blob/1db089602dee348f1eade9b981ca21cd35f1dcca/pypfopt/efficient_frontier/efficient_cvar.py#L112-L135) minimizes a threshold plus an amplified mean excess. [A worked consumer](https://github.com/PyPortfolio/PyPortfolioOpt/blob/1db089602dee348f1eade9b981ca21cd35f1dcca/tests/test_efficient_cvar.py#L14-L40) uses historical returns at 95 percent confidence and checks the optimized loss against the empirical tail. For fixed portfolio weights the same objective results here, up to a constant, by using threshold $-\lambda$, losses $B_u-\mu_{\max R,u}$ repeated $d_u$ times and confidence $1-1/\alpha$. [The implementation](https://github.com/PyPortfolio/PyPortfolioOpt/blob/1db089602dee348f1eade9b981ca21cd35f1dcca/pypfopt/efficient_frontier/efficient_cvar.py#L87-L101) allows this range even when the confidence is small. Its strict empirical tail check is approximate. For losses $0,0,1$ with tail mass $2/3$, the exact value is $1/2$ and the strict mean above threshold zero is one. This comparison applies to the new cutoff deduction. It earns no historical credit against the pinned proof or its arithmetic inputs.
