# J20 · How much does the last scalar comparison cost?

**The least exponent with coefficient one is $C+2.8643394873\ldots$ in the power of $y=x^\varepsilon$ after removing $\sqrt x$.** This is a statement about precisely the two premises of [GrowthSizeBound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L122). Its proof [uses T1 and T2](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L522-L540) and [absorbs a factor of 26](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L580-L592) to give $C+3$. The [consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L440-L442) can still use that weaker conclusion. The optimizing sequence for the coefficient-one result uses the full scalar range $\varepsilon>0$. The underlying geometric families have additional restrictions. The following deduction gives no historical credit and has no Lean rebuild.

## Four terms that can reach their bounds together

Write $t=\sqrt x$, $y=x^\varepsilon$, $d=n_{T2}/n$, $\lambda=n/n_T$ and $K=n^2t/y$. The hypotheses give $y\ge y_0=26^{8/3}$, $x\ge3$, $d\ge1/y$, $\lambda\le2y^{1/8}$, $t/y\le m\le t\sqrt y$ and $xm\le k\le K$. Use the original $Q=n_Tmb>0$, divide the input by $Qd/2$ and use $a_E\le2xb$. As in [the earlier comparison](window-cost.md), $n_{T2}$ cancels in the fourth term. We obtain
$$
G_x\le 4ty+\frac4{xd}+y^C
\left(\frac{4x}{md}+\frac{4xm}{kd}+
\frac{4\lambda m y}{d}+\frac{2\lambda k y^2}{n^2}\right). \tag{1}
$$
All inequalities in (1) can be equalities by choosing $a_E=2xb$ and using equality for both the error and the input.

The first and third terms inside parentheses are bounded together by $4xy/m+8m y^{17/8}$. Put $r=m/(t\sqrt y)\in[y^{-3/2},1]$. In units of $t y^{21/8}$ this bound is $4y^{-17/8}/r+8r$. Subtracting it from its value at $r=1$ gives $(1-r)(8-4y^{-17/8}/r)\ge0$. This retains the dependence on the same $m$ in both estimates. The other two terms use $xm\le k$ and $k\le K$ respectively. Thus
$$
G_x\le 4ty+4y/x+y^C\left(8t y^{21/8}+4t y^{9/8}+4t\sqrt y+4y\right). \tag{2}
$$

**Sharpness.** For $\varepsilon=1/64$, $x=2^{1024j}$ with integer $j\ge1$, take $m=t\sqrt y$, $n=t y^{3/4}$, $n_T=n/(2y^{1/8})$, $n_{T2}=n/y$, $b=1$ and $k=xm=K$. All required counts are integers and $y^{3/8}\ge26$. With equality in (1), (2) is exact for every $C\ge0$. This establishes the optimal leading coefficient 8 as $y\to\infty$ and attains all the displayed correction terms at once.

As a separate test, replace 26 in the last size hypothesis by a positive integer. **Nine is the smallest integer that still guarantees the published exponent $C+3$.** For $y^{3/8}\ge9$ the right side of (2) in units of $t y^{C+21/8}$ is at most $8+20/y<9$. At $y=256$, $x=2^{512}$ and $\varepsilon=1/64$ the same counts give equality in (2), strictly exceeding $8t y^{C+21/8}$. This last example tests the relaxed hypothesis only.

## The exact exponent under the original cutoff

Define
$$
t_0=134/\sqrt{y_0},\quad
S=8+4y_0^{-3/2}+4y_0^{-17/8}
  +4y_0^{-13/8}(1+t_0^{-3}),\quad
\gamma=\frac{\log S}{\log y_0}.
$$
Then the exact least $\beta$ for which $G_x\le t y^{C+\beta}$ always holds is
$$
\boxed{\beta=21/8+\gamma.}
$$
The inequality is strict at finite admissible data. The role of the integral counts is important here.

**Lower bound.** Take $y=y_0$, $x=t_0^2>3$, $\varepsilon=\log y_0/\log x$, $m=134$, $b=1$ and $C=0$. For positive integers $n\to\infty$, round $n/(2y_0^{1/8})$ and $n/y_0$ upwards to obtain $n_T,n_{T2}$, and use $k=K$. Eventually $xm\le K$ and $n_{T2}\le n$. The other conditions hold directly. With equality in (1) the ratio $H=G_x/(t y^{C+21/8})$ tends to $S$. The second term of the bracket tends to zero after normalization. Hence any smaller exponent fails. Here $\varepsilon\approx7.84548$. This argument determines a constant for the released scalar statement only.

**Upper bound.** Suppose $H\ge S(y/y_0)^\gamma$. Write
$$
1+u=\frac{2y^{1/8}n_T}{n},\qquad
1+v=\frac{y n_{T2}}n,\qquad
1+w=(y/y_0)^{1/8},\qquad P=(1+u)(1+v).
$$
All three excesses are nonnegative. Since $S>8>y_0^{1/8}$, $\gamma>1/8$. The normalized third term in (1) is $8r/P$. All other terms sum to at most
$$
4y^{-5/8}+4y^{-3/2}+12y^{-13/8}<1/50
$$
by $5932<y_0<5933$ and $y_0^{5/8}>220$. Thus $r>399/400$, $P<400/399$ and $1+w<401/400$. In particular $m>(399/400)\sqrt{3y_0}>133$, so $m\ge134$. Also $\sqrt y<81$, $\lambda>2$ and $n^2\ge tmy$ by feasibility, giving $n>1000$.

The bound (2), keeping the factor $1/P$ where appropriate, would allow a contribution $4y^{-13/8}/t$ from the second term. If $t\ge6$, then $1/t+1/t^3\le37/216<t_0^{-3}$, since $t_0<7/4$. Thus (2) gives $H<S$, a contradiction. Henceforth $t<6$ and $m<486$. Since $m\ge134$, the normalized contribution of $4/(xd)$ is at most $4y^{-13/8}/t^3\le4y^{-1/8}/134^3\le4y_0^{-13/8}/t_0^3$.

For the second and fourth terms together we may replace $k$ in (1) by $K$. Indeed the difference in their sum at $K$ and $k$ is
$$
(K-k)\left(\frac{2\lambda y^2}{n^2}-\frac{4xm}{d k K}\right)\ge0,
$$
because $k\ge xm$ and $\lambda t d y>2$. The normalized second term at $K$ is bounded by $4m/(n^2 y^{5/8})<10/n^2$. In the joint first and third terms keep the loss $8r(1-1/P)\ge7(u+v)$ from the third, since $P-1\ge u+v$ and $8r/P>7$. Consequently
$$
 S+8w\le H < S+10/n^2-7(u+v).
 \tag{3}
$$

To rule this out, put $a=26^{1/3}$, so $y_0=676a^2$. If $n_T^2\ne169n n_{T2}$ then
$$
\frac{4a^2}{n^2}
\le\left|\frac{(1+u)^2}{(1+w)^2}-\frac{1+v}{(1+w)^8}\right|
\le 3u+v+6w.
$$
The lower estimate uses a nonzero integer. The upper uses $u<1$ and $(1+w)^{-2}-(1+w)^{-8}\le6w$. Since $a^2>8$, this implies $u+v+w>5/n^2$, contradicting (3).

Otherwise write $n_T/n=p/q$ in lowest terms. The equality implies $np^2/q^2=169 n_{T2}$, hence $q^2\mid n$. Since $208=8\cdot26$ is not a cube,
$$
 n^{-3/2}\le\frac{1}{q^3}
 \le\left|208(p/q)^3-1\right|
 =\left|\frac{(1+u)^3}{(1+w)^3}-1\right|
 \le4(u+w).
$$
The last inequality follows by factoring a difference of cubes with $1+u,1+w<1.01$. Again $u+v+w>5/n^2$ since $n>1000$. This rules out (3) in both cases.

[Exact checks](costs34.py) independently evaluate the original unexpanded inequalities, test the two branches of the integer estimate and enclose the exponent by rational arithmetic. They support the calculation above. They cannot certify the existence of geometric data for either extremal example.
