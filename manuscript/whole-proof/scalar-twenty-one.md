# G31 · Exact worst case of the eleven numerical premises

**Result.** Fix the input sizes, count parameters, word ranks and common constants at one base point. The largest possible value of ASK minus Main under [SizeData₂](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L19) can be found by varying **one word of minimum rank** and spending at most three linear increments in order. A two-word example forces an interior optimum. This solves the scalar optimization at fixed inputs. [ChainTied](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L97-L124) requires additional geometric, arithmetic and identification data. There is no assertion that a maximizing numerical example comes from those data.

The [lower estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L50-L65) and [width estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L67-L103) charge errors from the same words. Each can use a different extreme value when bounded separately. In the joint calculation a large error on a particular word helps the maximum but also enters the mean with that word’s rank. This is a different optimization from choosing better height majorants for a **given geometric frame** in [the earlier result](g31-cutoff.md).

## What is fixed

Take a nonempty finite set of words, with positive weights $\alpha_i=d_i/\sum_j d_j$. Put $\omega=\min_i\alpha_i$. Fix the [data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L15-L97) except the word levels $T_i$, the four M and N slopes, heights $h_i$, per-lift errors EeJ, the two CC slopes, Ga, ASK, IO, HH and the three actual frame parameters del, η, e. In particular the barred constants, the base weights $w$, Fo, the number of lifts $m$, $X''$ and the constants in C are fixed. Require at least one feasible scalar datum. Work pointwise, or take a singleton base. The released [slope condition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L151-L163) uses $\log\#\mathrm{Word}$. Retain it.

Use the notation of [the original formulas](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L15-L53) and [the level bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L17-L31). Write $n_T$ for the number of top indices, $A=\sum_t a_t$, $P=\mathrm{LoP}$, and put
$$
\begin{aligned}
 W&=c_{\rm Slope}n_Ta\,{\rm La}, &N&=W(1+m/k), &R&=c_{\rm Sl1}mB_0,\\
 E&=c_E mB_0, &K_h&=c_H(n_Ta\,{\rm La}+mB_0), &K&=2E+K_h,\\
 \beta&=c_{\rm Sl1}n_Tm(a/k+b'), &L(t)&=c_{\rm Sl1}(P+X'')+1+\beta t,& B(t)&=N+W+R+L(t).
\end{aligned}
$$
Here $t$ in $L(t)$ is a log level. The [common signs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L111-L129) give $A,\beta\ge0$. The error, height and count comparisons force $E,K_h,D=c_{\rm Count}\log k\ge0$. Write $\Lambda=\mathrm{Lam5}$, $U=c_{\rm Count}m\,{\rm L}$, and $\mathcal L=\Lambda+c_{\rm Count}({\rm La}+m^2{\rm La}/k)$. Define
$$
 [\ell,U]=[\Lambda,U]\cap\{t:B(t)\ge0\},\quad
 \Delta=U-\ell,\quad d=\min(D,\Delta).
$$
The intersection is necessary. Combining the two quotient estimates with the M slope bounds and $\mu_N\le\mu_{\max N}$ forces $B(\log T_i)\ge0$ even after enlarging IO to $P$. No extra positivity of $L(\ell)$ is assumed.

Set $H=x^{c_{\rm HH}}b$ and
$$
 f(v)=\frac{4v\log(1+H/v)+(\bar\eta+4\sqrt{\bar e})H}{1-\bar\delta}
$$
on $v\ge0$ with zero product at zero. Let $C_D$ be the sum of the two additive DIV charges in [the source](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L118-L121). The fixed part of the answer is
$$
 C_* = P+\log\#\mathrm{Word}+C_D+N+E+L(\ell)+A(\mathcal L-\ell).
$$

## Formula

For $0\le z\le K$, let $y$ and $C$ be given in the table. Then the exact maximum is
$$
 \boxed{C_*+\max_{y,z}\big\{ f(B(\ell)+Ay+z-C)-C\big\}.} \tag{1}
$$

| Range | $y$ | $C$ |
|---|---|---|
| $A>\beta$ | $0\le y\le\Delta$ | $(A-\beta)[\omega y+(1-\omega)(y-d)_+]+\omega z$ |
| $A\le\beta$ | $\Delta$ | $(A-\beta)\Delta+\omega z$ |

**Reduction.** Put $x_i=\log T_i-\ell$ and $e_i=E-(\mathrm{Ee}_i-mA\,\mathrm{lg})$. Let $v_i$ be the right side of DIV minus its left side. Then $0\le e_i\le2E$, $v_i\ge0$, $\max v_i-\min v_i\le K_h$ by HComp. Set
$$
 q_i=Ax_i+e_i+v_i,\quad C=\sum_i\alpha_i(q_i-\beta x_i),\qquad
 b_0=\mathrm{Ga}+\mu_{CC}-\mathrm{Main}-C_D-E-N-L(\ell)-A(\mathcal L-\ell).
$$
By [the key identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L105-L111) the arithmetic sum before subtraction of the level is $\mathrm{Main}+A\mathcal L-mA\,\mathrm{lg}$. Substituting DIV, its slack and the [two slope bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L139-L141) into the quotient estimates gives
$$
 b_0+q_i-\beta x_i\le\mu_{N,i}-h_i\le\mu_{\max N,i}-h_i
 \le b_0+B(\ell)+q_i .
$$
Thus $s\ge b_0+C$, $0\le u_F\le B(\ell)+\max q_i-C$. Since $f$ is increasing, SlopeIneq, HHBound, FParams and $\mathrm{ASK}-\mathrm{Ga}\le P$ give
$$
 \mathrm{ASK}-\mathrm{Main}\le C_*+ f(B(\ell)+\max q_i-C)-C. \tag{2}
$$

Subtract $\min_i v_i$ from all $v_i$ in the optimization. This leaves the width unchanged and only improves the objective. Choose a word $j$ maximizing $q_i$ and hold its $x_j=y$ and $z=e_j+v_j$ fixed. All other slacks can be zeroed. When $A>\beta$ take all other $x_i=(y-d)_+$, the least allowed by the count comparison. These choices preserve the maximum and minimize $C$. When $A\le\beta$ increase all $x_i$ to $\Delta$. This weakly increases the maximum and weakly decreases $C$. In each case the least possible weight on $j$ gives the smallest $C$. This proves the upper bound in (1).

**Attainment in the stated scalar problem.** Make the choices just described on a minimum-weight word. Split $z$ as $\min(z,2E)$ and the remainder for the two slacks. Set $T_i=\exp(\ell+x_i)$. Realize Ee by assigning its sum to the first lift, with the others zero. For $m=0$ the sum is automatically zero. Choose $\mu_{CC}=0$ and determine $h_i$ by the prescribed DIV slack. Set $\mu_M=-N$, $\mu_{\max M}=W$, $\mathrm{IO}=P$ and both quotient estimates to equality. Their separation is $B(\ell+x_i)\ge0$. Set the actual frame parameters to the barred values, $\mathrm{HH}=H$, and choose Ga so that $s=\log\#\mathrm{Word}+f(u_F)$. This is possible since shifting Ga shifts both N slopes equally and leaves the width unchanged. Set $\mathrm{ASK}=\mathrm{Ga}+P$ and $\mu_{\min CC}=s-H$. Then every scalar premise holds with (2) sharp. The source requires no additional ordering of the two CC fields in these eleven clauses. Imposing a geometric meaning on those fields would change this optimization.

## Evaluating the maximum

When $A>\beta$, start with width $B(\ell)$ and cost zero. The following increments describe changes per unit of their parameter.

| Increment | Available amount | Increase in width | Increase in $C$ |
|---|---:|---:|---:|
| First part of $y$ | $d$ | $A(1-\omega)+\omega\beta$ | $\omega(A-\beta)$ |
| Rest of $y$ | $\Delta-d$ | $\beta$ | $A-\beta$ |
| Slack $z$ | $K$ | $1-\omega$ | $\omega$ |

For $A\le\beta$ start at $B(U)$ with cost $(A-\beta)\Delta$ and use only the last row. Ignore zero-width increments. Order by increasing cost per unit width, putting the first part of $y$ before the second in a tie. This respects precedence since the first part is always at least as efficient as the second. If both have zero width neither is needed. Exchanging equal amounts of width proves that the sorted order minimizes cost for fixed width. On each segment the derivative of $f$ is
$$
 f'(v)=\frac{4}{1-\bar\delta}\left(\log(1+H/v)-\frac{H}{v+H}\right).
$$
It decreases strictly from infinity to zero. Stop at a breakpoint or at equality with the current cost per width. This gives a single real search on at most three segments. [Tests and an independent enumeration](scalar-twenty-one.py) check both possible orders of the last two increments.

## A counterexample to saturating all allowances

Take two words of equal rank share. Set $m=f=n_T=x=k=1$, $v=\pi$, $w=T_i=1$, $b=2$, $c_E=B_0=1$. Set all remaining free inputs and constants to zero unless specified here. Then $A=\beta=0$, $K=2$, $B(\ell)=1$, $f(v)=4v\log(1+2/v)$. Choose $\mathrm{Ee}=(1-z,1)$, $\mu_{\max N,i}=\mathrm{Ga}-\mathrm{Ee}_i$, $\mu_{N,i}=\mu_{\max N,i}-1$ and
$$
 \mathrm{ASK}=\mathrm{Ga}=2+\log2+f(1+z/2)-z/2,\qquad
 \mu_{\min CC}=\log2+f(1+z/2)-2,\quad \mathrm{HH}=2.
$$
All eleven clauses hold, with $0\le z\le2$. In particular $s=\log2+f(1+z/2)$ and $u_F=1+z/2$. Since $4(\log3-2/3)>1$ and $4(\log2-1/2)<1$, neither endpoint maximizes the gap. This test concerns the scalar clauses alone. The [actual size comparison](count-twenty-one.md) gives a separate saving for the tied proof without realizing this extremizer.

## Transfer

The [pointwise call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L607-L611) invokes the eleven clauses before [the size comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L674-L688). The sharp maximum is bounded by the original error expression since that expression depends only on the fixed inputs and bounds every feasible realization. Formula (1) can therefore replace that intermediate estimate. It does not lower the published exponent or establish existence of the geometric witnesses.
