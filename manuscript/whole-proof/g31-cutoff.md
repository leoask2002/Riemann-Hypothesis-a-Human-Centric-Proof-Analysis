# G31 · A finite test when the frame budget can vary

[The fixed-budget argument](g31-back.md) uses the sharper half of the [ramification theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L215-L258). Here we also optimize the numerical height budget in that invocation. The result tells a reviewer when this inequality can improve on the minimum slope. The proof uses the original maps and geometric witnesses. It supplies no independent construction of them and no new historical grade.

## Precisely what can change

Keep the ranks, frame, matrices and compression, $\eta,e,\delta$ and the original height majorants $h_i$ fixed as inputs. The [numerical premises](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L59-L90) allow a new majorant $h'_i\ge h_i$ inside the frame theorem, a scalar $s\le\sum_i\alpha_i(\mu_{N,i}-h'_i)$ for the normalized rank weights $\alpha_i$, width $v\ge0$ with $\mu_{\max N,i}-h'_i\le s+v$ for every $i$, and budget $H\ge\max(0,s-m_0)$, where $m_0=\mu_{\min C}$. In the [original data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L63-L72) the height is fixed by an equality. It must stay unchanged there, in DIV and in comparisons between words. The weaker [projected clause](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L185-L193) requires a positive budget and carries an additional loss. The case $H=0$ here is licensed by the earlier theorem.

Normalize the positive ranks to weights $\alpha_i$ of sum one. Write $p_i=\mu_{\max N,i}-h_i$, $g_i=\mu_{\max N,i}-\mu_{N,i}\ge0$, $k=1-\delta>0$, $c=\eta+4\sqrt e\ge0$, and $\bar g=\sum_i\alpha_i g_i$. For a cutoff $z$ let
$$
 s_z=\sum_i\alpha_i\min(p_i,z)-\bar g,\qquad
 v_z=z-s_z,\qquad H_z=(s_z-m_0)_+,\qquad
 s_{\max}=\sum_i\alpha_i p_i-\bar g.
$$
Define $L(s,v,H)=s-[4v\log(1+H/v)+cH]/k$, using zero for the logarithmic product at $v=0$.

**Exact optimum over these numerical choices.** If $s_{\max}<m_0$, the best lower bound on $\mu_C$ from this inequality is $s_{\max}$. Otherwise the best bound is
$$
 \max\left(\{m_0\}\cup\{L(s_z,v_z,H_z):z\in\{p_i\},\ s_z\ge m_0\}\right).
$$
All choices attaining the displayed bounds can respect an original budget ceiling $H_0\ge\max(0,s_{\max}-m_0)$.

Fix $z=s+v$. The upper bounds on the individual maximal slopes force $h'_i\ge h_i+(p_i-z)_+$. Choosing equality realizes every $s\le s_z$ with $v=z-s$ and maximizes the permissible $s$. The smallest legal budget maximizes the conclusion. For $s\le m_0$ the value is then $s$. For $m_0\le s\le s_z$ the expression $L(s,z-s,s-m_0)$ is convex in $s$. Indeed $v\log(1+H/v)$ is the perspective of the concave function $\log(1+t)$ and extends continuously to $v=0$ on bounded sets. Thus only the endpoints matter. For $s=s_z\ge m_0$, on each interval between neighboring $p_i$ the triple $(s_z,v_z,H_z)$ is affine, so the maximum again occurs at an endpoint. A crossing at $s_z=m_0$ gives only $m_0$. Above $\max p_i$ the mean has stopped increasing and larger width cannot help. Below $\min p_i$ apply the same convexity up to the crossing. This proves the claim.

## One cutoff decides strict improvement

Suppose $s_{\max}>m_0$. Among the distinct $p_i>m_0$, take the **first** $z_*$ for which
$$
 \sum_{p_i\le z_*}\alpha_i(p_i-m_0)\ \ge\ \bar g .
$$
There is such a point since the total left side exceeds $\bar g$. Also $s_{z_*}>m_0$ since the uncounted terms in the clipped mean contribute $(z_*-m_0)\sum_{p_i>z_*}\alpha_i$, and if no terms remain the total inequality is strict.

Put $r=v_{z_*}/(s_{z_*}-m_0)$. There exists a strict improvement over $m_0$ **if and only if**
$$
 c<k,\qquad r\log(1+1/r)<(k-c)/4
$$
with the left side defined as zero when $r=0$. To see why, on $s_z>m_0$ the derivative of the ratio away from breakpoints is
$$
 \frac{\sum_{p_i\le z}\alpha_i(p_i-m_0)-\bar g}{(s_z-m_0)^2}.
$$
This domain has $z>m_0$. The numerator can only increase there. Thus $z_*$ minimizes the ratio. The function $r\log(1+1/r)$ is increasing, and subtracting $m_0$ from the score gives the criterion. The cutoff deciding existence need not maximize the score.

For example take ranks $(1,99)$, $p=(1,2)$, $g=(0,0)$, $m_0=c=0$ and $k=1$. The first cutoff gives 1. At 2 the bound is $1.99-0.04\log 200>1$. Reversing the ranks gives $1.01-3.96\log(200/99)<1$ at 2. These are scalar controls, not asserted geometric realizations. The [exact checks](g31-controls.py) cover repeated cutoffs, unequal ranks, zero width, the seven signed margins and the historical examples.
