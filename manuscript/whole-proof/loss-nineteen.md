# G31 · One inequality for both losses

**Conditional result.** In the [eleven premises](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) the two loss estimates can be replaced by one weighted inequality. The coefficient is determined by a free real parameter. A specific choice recovers the downstream pointwise bound, with a smaller logarithmic cost, under the original hypotheses. A mean version requires only one mean inequality but cannot supply the pointwise consumer. The trade between multiplicity and arithmetic estimates in [G31](g31-history.md) still has to be realized.

## Which conjunction reaches the estimate?

The second reading splits the two G31 declarations into [25 clauses and grouping steps](receipts/reading-steps.csv) even though neither has a first-theorem pair. The clauses interact as follows.

* [ChainTied.core_of](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L123) retains the common witnesses and passes the last twelve assertions. It drops the first four tie proofs and inserts host facts at the selected index from a **separate** hypothesis. Dropping a proof at this point says nothing about how the witnesses were obtained.
* [The lower bound for s](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L50-L65) uses HidaSetting, DIV, EComp5, Count5, Slopes and QuotientSlopeBoundsWith. [The width estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L81-L103) replaces DIV by HComp. They have different hypotheses even on the same data.
* [The slope application](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L105-L160) uses the side conditions from HidaSetting, FParams and HHBound to instantiate SlopeIneq. [The final step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L175-L197) uses the two LossBounds separately. [The consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L607-L611) passes the eleven clauses in order and [uses the result before sizing the error](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L674-L686).

## A free parameter before collecting costs

Fix a base point $i$. Use $u_i=\mathrm{uF}_i$, $H_i=\mathrm{HH}_i$, $L_i$ the rank-weighted mean of Lo5, $D_i=\mathrm{ASK}_i-\mathrm{Ga}_i$ and $I_i=\mathrm{IO}_i$. With [the original constants](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L17-L30) and [data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L15-L54) put
$$
 H=x^{c_{\rm HH}}b,\quad \kappa=4/(1-\bar\delta),\quad
 c=c_{\rm Sl1},\quad P=\mathrm{LoP},\quad
 M=cP+K7v5=\mathrm{MLo5},\quad Q=K3+M=\mathrm{UBar5}.
$$
For $0<y\le1$ let $A_y=y-1-\log y$ and $w_y=c(1+\kappa A_y)$. Both are nonnegative. Replace the two loss conditions at $i$ by
$$
 D_i+w_y I_i\le (1+w_y)P. \tag{1}
$$
Keep the other ten premises on the same data. Then in [the pointwise conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L72-L75) replace the term
$$
 \kappa\log(1+x^{c_{\rm HH}})(Q+b)
 \quad\text{by}\quad \kappa(A_y Q+yH). \tag{2}
$$
All remaining terms are unchanged. For the [mean conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L199-L242) use the mean of (1), over a nonempty base and with the same $y$ throughout. Take the mean of the log word counts, as the source does.

**Proof.** Before the uniform logarithm estimate, the lower bound for $s$, the identity at lines 105–111 and the instantiated slope inequality give
$$
 \mathrm{ASK}_i-\mathrm{Main}_i-\log|W_i|-K0v5
 \le D_i+L_i+\kappa u_i\log(1+H_i/u_i)
       +(\bar\eta+4\sqrt{\bar e})H/(1-\bar\delta).
$$
The original bracket is nonnegative. Hence enlarging the reciprocal and the coefficient of the height is valid. The [side conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L151-L163) include $0<H_i\le H$. We have $0\le u_i\le K3+L_i$ and $L_i\le c I_i+K7v5$ by the cited width bound and [weighted count](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L162-L171). For $u_i>0$ apply $\log z\le z-1$ at $z=y(1+H_i/u_i)$. This gives
$$
 u_i\log(1+H_i/u_i)\le A_y u_i+yH_i.
$$
At $u_i=0$ the product is zero in the source convention and in the continuous extension. Therefore
$$
 D_i+L_i+\kappa u_i\log(1+H_i/u_i)
 \le D_i+w_y I_i+(1+\kappa A_y)K7v5+\kappa A_y K3+\kappa yH
 \le P+M+\kappa(A_y Q+yH).
$$
For the mean case average before applying the second inequality. No positivity of $D_i$ or $I_i$ is needed. If the mixed inequality has slack $r_i$ on the right, the resulting cost increases by that same $r_i$.

**How to use the freedom.** The original losses imply (1) for every $y$, and $Q\ge0$ at an actual point by the width bound. The original mean losses give the same conclusion by averaging. Taking $y=(1+x^{c_{\rm HH}})^{-1}$ saves exactly
$$
 \kappa[(1-y)Q+b(\log(1/y)-(1-y))]>0
$$
against the original term. This is also a sufficient criterion with just (1) at that $y$ and $Q\ge0$. With all $y$ available the minimum for $Q>0$ occurs at $Q/(Q+H)$ by differentiation and costs $\kappa Q\log(1+H/Q)$. For $Q=0$ the infimum is zero. At fixed $y$, $A_y$ is the least universal coefficient on $u$ given the coefficient $y$ on $H$. For $y<1$ take $H/u=1/y-1$ for equality, and for $y=1$ take the limit at zero.

**Stronger claims fail.** One mixed bound at a fixed $y$ gives no right to change $y$. At $c=1,\kappa=4,P=1,D=0,I=2$ it holds with equality for $y=1$ and fails for every $y<1$. Nor can one use only the mean to certify every point. The pairs $(D,I)=(2,2),(0,0)$ have both means equal to 1, while the first violates (1) for every $y$. These are controls on the loss inequalities alone. They make no claim that these data come from a tied family.

## Earlier use and a normalization check

In [the worked CVXPY example](https://github.com/cvxpy/cvxpy/blob/7d24ec688f8cd4716745c10816fdeaddbaff8d35/doc/source/examples/applications/optimal_power_gaussian_channel_BV4.62.rst#L1-L48) Gowers, Hill, Al-Izzi, Pollington and Briggs use $u=W_i$, $H=\beta_iP_i$ for channel bandwidth and scaled power. The identity for natural logarithms is
$$
 u\log(1+H/u)=H-\mathrm{kl\_div}(u,u+H).
$$
[The code and output](https://github.com/cvxpy/cvxpy/blob/7d24ec688f8cd4716745c10816fdeaddbaff8d35/doc/source/examples/applications/optimal_power_gaussian_channel_BV4.62.rst#L69-L123) optimize the sum with weights $\alpha_i$. In the displayed example, both coefficient lists have maximum $2.8$ in the last channel. Replacing every coefficient by its maximum and applying the last tangent bound with $y=1/2.4$ to every channel gives $2.8\log(2.4)$ since the total bandwidth is 1 and power is 0.5. Allocating both to the last channel attains this value by the continuous convention at zero. It rounds to 2.451, as printed. The prose uses base two, which would give about 3.536 and requires division by $\log 2$. The optimizer is unchanged. This verifies the optimum analytically without replaying the solver. [The record](loss-nineteen-uses.csv) is a constituent comparison for the logarithmic term only. It supplies neither the mixed inequality nor the whole lift construction.
