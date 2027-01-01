# J20 · The constant in the scalar growth comparison

**The cutoff 8.002 suffices in place of 26.** With the cardinalities required by the source, the infimum of sufficient cutoffs lies strictly between $8.0015852362293527533300979344$ and $8.0015852362293527533301014345$. The narrow interval concerns the single scalar implication. It does not establish that an arithmetic family can attain either endpoint.

Use the [size windows and weighted growth inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L122). Replace only $26\le x^{3\varepsilon/8}$ by a lower cutoff $z\le x^{3\varepsilon/8}$, retaining the upper bound for Err and the weighted inequality for $G_x$. The target remains $G_x\le x^{1/2+(C+3)\varepsilon}$. The [released argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507-L592) uses four [separate estimates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L31-L113), then absorbs 26 by an extra power. The cutoff here applies to that comparison alone. In particular, [the chain also records 26 in XLarge](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L76-L83). Any use elsewhere must retain its own hypotheses.

## A short proof of the improvement

Set $s=\sqrt{x}\ge\sqrt3$, $t=x^{\varepsilon/8}$, $P=x^{C\varepsilon}\ge1$, $d=n_2/n$ with $n_2=nT2$, and $Q=n_Tmb$. The windows give $Q,d,k>0$. Define

$$
 M=\frac{m}{st^4},\quad D=\frac{1}{dt^8},\quad N=\frac{n}{2tn_T},
 \quad a=\frac{a_E}{2xb},\quad U=\frac{xm}{k},\quad V=\frac{kt^8}{n^2s}.
$$

Here $t^{-12}\le M\le1$, $0\le a\le1$ and $D,N,U,V\in(0,1]$. Divide the weighted inequality by $Qd/2$ before bounding the error. With $R=G_x/(Pst^{21})$ the result is

$$
 R\le
 \frac4{Pt^{13}}\left(1+\frac D{s^3}\right)
 +\frac{4aD}{Mt^{17}}
 +\frac{4aDU}{st^{13}}
 +8MND+\frac{4NV}{t^{12}}. \tag{1}
$$

The last term loses its $n_2$ by cancellation against $d$. This division preserves the inequality for either sign of $G_x-4st^8$. The target is $R\le t^3$.

For $t\ge2$, the maximum of $8M+4/(Mt^{17})$ is at $M=1$. Indeed its deficit from the value there is

$$
 (1-M)\left(8-\frac4{Mt^{17}}\right)\ge \frac{63}{8}(1-M).
$$

This comparison also checks the opposite endpoint $M=t^{-12}$. Bounding the other factors in (1) gives

$$
 R\le H(t,s)=8+\frac4{t^{17}}+\frac4{t^{12}}
 +\frac4{t^{13}}\left(1+\frac1s+\frac1{s^3}\right).
$$

Thus $t^3\ge8.002$ implies $R\le H(2,\sqrt3)<8.001872< t^3$. Even the rational lower bound $s>1.732$ works. Under the **original** cutoff $t^3\ge26$, $t>2.9624$ gives the stronger coefficient $G_x<8.0000141\,x^{1/2+(C+21/8)\varepsilon}$.

If cardinalities are relaxed to positive real variables, the unique root of $t^3=H(t,\sqrt3)$ above 2 gives the exact cutoff $t^3\simeq8.00186941326$. Equality in (1) and all these estimates holds for $s=\sqrt3$, $C=0$, $b=1$, $a_E=2x$, $m=st^4$, $n=st^6$, $n_T=n/(2t)$, $n_2=n/t^8$, $k=xm$, with both input inequalities tight and $\varepsilon=8\log t/\log x$. In particular $n_2$ can be less than one in this relaxation. The two sides of the root equation move strictly in opposite directions.

## Integer cardinalities and a near extremizer

Write
$$
 B(t)=8+\frac4{t^{17}}+\frac4{t^{12}}+\frac4{t^{13}},\qquad
 F(t)=B(t)+\frac4{28^3 t}.
$$
Let $t_*>2$ be the unique solution of $t_*^3=F(t_*)$ and let $z_*=t_*^3$. Then
$$
 \boxed{\quad z_*\le \inf\{z:\ z\text{ suffices}\}\le z_*+3.5\cdot10^{-24}.\quad} \tag{2}
$$
Here $t_*=2.00013209429446933872779\ldots$ and $z_*=8.0015852362293527533300979344\ldots$. The upper and lower bounds do not decide sufficiency at $z_*$ itself.

For the lower bound take rational $t=p/q$ tending to $t_*$ from below, with $2\le t<t_*$. Set
$$
 m=28,\quad s=m/t^4,\quad x=s^2,\quad \varepsilon=8\log t/\log x,\quad
 (n,n_T,n_2)=(2p^8,p^7q,2q^8),\qquad k=n^2s/t^8.
$$
Use $C=0$, $b=1$, $a_E=2x$ and equality in the error cap and weighted inequality. Then $x\ge3$ since $28>\sqrt3(2.001)^4$, $M=D=N=V=1$, and $n\ge mt^2$ gives $k\ge xm$. All cardinalities are positive integers. Equation (1) now reads
$$
 R=F(t)+\frac{112}{n^2t^5}>t^3.
$$
For example, $t=2.0001320942944693387$ gives $R-t^3>3.33\cdot10^{-19}$. This family tests a cutoff under the stated scalar windows, which have no small upper bound on $\varepsilon$. For a check retaining 26, the same construction with $t=2.9625$ and $m=134$ gives $t^3>26$ and $R>8.000012$.

## How close a counterexample must be

Suppose $t^3\ge z_*$ and $R>t^3$. The short proof leaves only $t_*\le t<2.001$. Keeping the deficits in (1) gives
$$
 R\le H(t,s)-\frac{63}{8}(1-M)-8M(1-ND). \tag{3}
$$
Consequently $M>0.99$, so $m>0.99\sqrt3\cdot16>27$ and $m\ge28$. If $n<256$, then $D=n/(n_2t^8)\le255/256$ and (3) is below 8. For $256\le n<400$, $4n_T\ge 2n/t>n-1$, hence $4n_T\ge n$. This gives $N\le2/t$ and
$$
 R<8.001872-8(0.99)(1-2/2.00013)<z_*.
$$
Thus $n\ge400$.

The two remaining costs involving $k$ cannot be maximized independently. Since $A=4/(st^{13})\le B_1=4/t^{12}$,
$$
 AU+B_1V\le B_1+AUV,\qquad
 B_1+AUV-AU-B_1V=(1-V)(B_1-AU)\ge0.
$$
Here $AUV=4m/(n^2t^5)$. Also $s\ge m/t^4$, and $xm\le n^2s/t^8$ gives $m\le n/t^2$. Therefore
$$
 R\le B(t)+\frac4t\left(\frac1{m^3}+\frac{m}{n^2t^4}\right)
 -\frac{63}{8}(1-M)-8M(1-ND).
$$
The expression in parentheses is convex in $m$. At $m=n/t^2$ its contribution including $4/t$ is
$$
 \frac{4t^5}{n^3}+\frac4{nt^7}
 \le \frac{4(2.001)^5}{400^3}+\frac4{400\cdot2^7}
 <\frac4{28^3(2.001)}.
$$
The other endpoint $m=28$ thus gives the upper bound. Because $F$ decreases, every putative violation satisfies
$$
 (t^3-z_*)+\frac{63}{8}(1-M)+8M(1-ND)<\frac{112}{n^2t^5}\le\frac{3.5}{n^2}. \tag{4}
$$
For $n\ge10^{12}$ this already proves the upper bound of (2). Stopping at $n\ge400$ would give the simpler sufficient cutoff $8.001608$.

## A finite certificate for the remaining denominators

By (4), $t-t_*<0.3/n^2$ and $1-D<0.45/n^2$. For $\alpha=t_*^8$ these imply
$$
 \frac n{n_2}=Dt^8>255,\qquad
 \left|\alpha-\frac n{n_2}\right|
 \le \max\{t^8-t_*^8,\,(1-D)t^8\}
 <\frac{310}{n^2}<\frac1{200n_2^2}.
$$
The numerical bound uses $8(2.001)^7(0.3)<310$ and $(2.001)^8(0.45)<310$.

The following 24 integers exclude this approximation up to $n<10^{12}$.
$$
 256,7,2,1,1,3,1,19,2,2,1,3,1,1,4,1,1,1,1,1,1,1,15,24.
$$
Start with $v_{-2}=(0,1)$, $v_{-1}=(1,0)$ and put $v_j=(p_j,q_j)=a_jv_{j-1}+v_{j-2}$ using these integers in order from $j=0$. Successive pairs have determinant $\pm1$. The denominators increase from $q_0=1$ to $q_{23}=8\,283\,373\,406$. The errors $e_j=q_j\alpha-p_j$ alternate in sign and $q_j|e_j|>0.04$ for $0\le j<23$. The [rational checks](scale-nineteen.py) verify the signs and bounds by enclosing $t_*$ between consecutive multiples of $10^{-60}$.

For $0<q<q_{23}$ choose $q_j\le q<q_{j+1}$. Express $(p,q)=u v_j+v v_{j+1}$ with integer coefficients. If $v=0$ then $u\ge1$. Otherwise $u,v$ have opposite signs by the denominator bounds, so their error terms have the same sign. In either case $q|q\alpha-p|\ge q_j|e_j|>0.04$. Taking $q=n_2<n/255$ rules out every remaining violation. No coprimality hypothesis is needed.

Run `python3 scale-nineteen.py` to check the rational bounds, the determinant certificate and direct substitution into the unexpanded error cap and growth inequality. This is a scalar derivation with a finite arithmetic check. The Lean release is unchanged.
