# G31 and J20 · A frame bound without the logarithmic loss

**Result.** The original Harder–Narasimhan steps give a stronger signed comparison. Average the ranks actually discarded across the steps before applying a scalar bound. The logarithm multiplying the width disappears. A second estimate using the original frame before compression also replaces a square-root charge for lost dimensions by a linear one. Both deductions use the geometric witnesses at the selected point, before projection to the scalar inequality. The later Sernau proofs use a different determinant argument, discussed below.

## The comparison at the original inputs

Use [`LatGeom` and `LatNum`](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L59-L90) and the [frame bounds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L194-L213). Write $C$ for the target lattice of rank $d$, $D$ for the dimension including the extra rows, $k=1-\delta\le d/D$, $R=\sum_i d_i>0$ for the sum of the source ranks. The ranks are over the coefficient field $K$. The [actual application](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L538-L600) uses $N_i=\mathrm{div.Nu}(i)$, $C=\mathrm{div.RR}^{\vee}$, and the maps `Bk`. The numerical conditions are
$$
 s\le \frac{\sum_i d_i(\mu_i-h_i)}R,\qquad
 \mu_{\max,i}-h_i\le z=s+v,\qquad
 \mu_{\min C}\ge s-H,\qquad H,v\ge0.
$$
Here $h_i$ bounds the archimedean map height for a nonzero map, and every map carries $N_i$ into $C$. Write $e\le1/4$ and $\eta$ for the nonnegative diagonal and trace errors. Put $L=H+v$, $a=v/L$. For $L=0$ the result is simply $\mu_C\ge s$. Otherwise set
$$
 b_e(a)=\min\left(1,a+\sqrt{\frac{e}{1-e}a(1-a)}\right),\qquad
 r_{\eta}(b)=\frac{2b+\eta+\sqrt{\eta^2+4\eta b(1-b)}}{2(1+\eta)} .
$$
Then
$$
 \boxed{\mu_C\ge s-F_*(v),\qquad
 F_*(v)=\min\{H,\ L\,r_{\eta}(b_e(a))/k-v\}.} \tag{1}
$$
One may replace $k$ by $d/D$. With $k=1$, $e=\eta=0$, the loss is zero at every width.

### Why the slope counts have these weights

The [slopes are nonincreasing](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/Statement.lean#L74-L89). A step retains the slopes **at least** its threshold, so the discarded count is [strictly below it](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameHermSharpB.lean#L62-L81). Put $c_K=-\log 2+\log|\mathrm{disc}(K)|/[K:\mathbb Q]$ in the [source normalization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameHermSharpB.lean#L80-L124). Let $x_{ij}=2\,\mathrm{slopeList}(N_i)_j+c_K-h_i$ and $y_j=2\,\mathrm{slopeList}(C)_j+c_K$. The [realized ranks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L194-L224) are $[K:\mathbb Q]$ times the $K$-ranks, including at every step. Thus the [source list](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L228-L275), pooled with ordinary multiplicities, has mean at least $s$ and entries at most $z$. The [target list](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L324-L342) has floor $s-H$ and [mean](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L374-L382) $\mu_C$.

For $0\le t\le L$ retain the steps at normalized threshold $z-t$. The raw source threshold is $(z-t+h_i-c_K)/2$ and the target threshold is $(z-t-c_K)/2$. The [image inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) holds at every real threshold, including $z-t>s$. It uses the integral image and map height. Let $\epsilon(t)$ be the discarded source fraction and $q(t)$ the discarded target rank over $K$ divided by **$D$**. With a bar denoting uniform average over $[0,L]$,
$$
 L\bar\epsilon=\operatorname{mean}_{ij}\min\{L,(z-x_{ij})_+\}\le v,\qquad
 L\bar q=\frac dD\,\operatorname{mean}_j(z-y_j)_+\ge\frac dD(z-\mu_C).
 \tag{2}
$$
Indeed $x<z-t$ occupies length $\min(L,(z-x)_+)$, and the target floor makes truncation unnecessary there. All integrals are finite step sums. Even with the [original rank estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L47-L60), centering at $s$ instead and integrating the actual discarded fractions gives loss at most $(4vH/(H+v)+(\eta+4\sqrt e)H)/k$, since $\min(H,(s-x)_+)\le H(z-x)/(H+v)$ for $x\le z$. The [released calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L308-L322) replaces the fraction first by $v/(v+t)$, whose [integral](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L343-L368) produces the logarithm.

### A centered trace estimate

At the selected complex place use the [given basis changes and first rows](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L62-L116). Set $A_i=\sqrt{\gamma_i}\,\mathrm{Ball}_i$, $Q=\sum_i A_i A_i^*$ and $K_0=\bigoplus_i A_i^*A_i$. The [operator conventions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/CorankShare/StatementFR.lean#L9-L22) and [two frame hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L46-L57) give
$$
 \|K_0-I\|_{\rm HS}^2\le eR,\qquad
 \operatorname{tr}Q^2\le(1+\eta)T^2/D,\qquad T=\operatorname{tr}Q=\operatorname{tr}K_0>0 .
$$
Indeed $T=0$ would force $K_0=0$. If $u=T/R$ then
$$
 \|Q-(T/D)I\|_{\rm HS}^2\le\eta T^2/D,\qquad
 \|K_0-uI\|_{\rm HS}^2\le R(e-(u-1)^2)\le \frac{e}{1-e}\frac{T^2}{R}.
$$
The last inequality reduces to $(u-(1-e))^2\ge0$.

Take $P_i$ orthogonal to the retained source spaces, meaning the projections onto their orthogonal complements. Let $P$ project onto the complement of the retained target within its first $d$ rows, extended by zero on the extra rows. All steps here are in the auxiliary complex coordinates. Inclusion gives $PA_i=PA_iP_i$. Hence
$$
 \operatorname{tr}(PQ)=\sum_i\|PA_iP_i\|_{\rm HS}^2
 \le\operatorname{tr}((\bigoplus_i P_i)K_0).
$$
Pair the centered operators with $P-qI$ and $(\bigoplus_i P_i)-\epsilon I$, whose squared norms are $Dq(1-q)$ and $R\epsilon(1-\epsilon)$. Cauchy–Schwarz gives
$$
 q-\sqrt{\eta q(1-q)}
 \le\epsilon+\sqrt{e\epsilon(1-\epsilon)/(1-e)} .
$$
The same holds for the averages by Cauchy–Schwarz in $t$. The left side is at most one. The capped right side $b_e$ increases up to $a=1-e$ and then equals one. Thus $\bar q-\sqrt{\eta\bar q(1-\bar q)}\le b_e(a)$. For $\bar q>b_e(a)$ square and take the larger root, giving $\bar q\le r_\eta(b_e(a))$. The same bound holds below that cutoff since $r_\eta(b)\ge b$. Now use (2) and $\mu_C\ge s-H$ to get (1).

### Before compression and at the scalar bound

The [ramified construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L215-L252) supplies $\mathrm{Ball}_i=B_i^f V_i$, $V_i^*V_i=I$, $\eta=5\,\mathrm{sg}+3\sqrt{\mathrm{de}}$ and $e=2e_0$. There is another valid choice. Retain $V_i$ of each high source space in the **full** source of $B_i^f$. The same first-row inclusion holds on that subspace. With $\Delta=1-R/R_f\le\mathrm{de}$ the discarded fraction is exactly $\Delta+(1-\Delta)\epsilon(t)$. Apply the [linear estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L164-L184) to the full matrices with identity compressions and zero rank deficit. This gives $\eta_f=5\,\mathrm{sg}$, and [the diagonal input](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L30-L35) directly gives $e_f=e_0$ by [the norm identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L48-L56). In (1) one can therefore also use
$$
 r_{5\,\mathrm{sg}}\bigl(b_{e_0}(\Delta+(1-\Delta)a)\bigr)
$$
in place of the original root. Take the smaller root bound. With $b=b_e(a)$ one has $r_\eta(b)\le\eta+2b$ by $2\sqrt{\eta r}\le\eta+r$. Thus $r_\eta(b_e(a))\le\eta+3a+e/(1-e)$, giving a linear charge for $\Delta$ in the full version.

For comparison to the previous calculation, $r=r_\eta(b_e(a))$ gives $F_*\le Hr/k$ by separating $r\ge k$ and $r<k$. Hence
$$
 0\le F_*(v)\le
 \frac{2Hv/(H+v)+(\eta+\sqrt{e/(1-e)})H}{k}
 \le\frac{4v\log(1+H/v)+(\eta+4\sqrt e)H}{k},
$$
using $\log(1+x)\ge x/(1+x)$ and the usual zero convention at $v=0$.

In [the signed calculation](g31-back.md) sections 3–4, keep its $V,W,P,R,C_D$ and $\mathrm{LoP}$, where $R$ now denotes the arithmetic error. Take $z=V+W-R$, $v=W+P$, $s=z-v$, and $h'_i=h_i+(\mu_{\max,i}-h_i-z)_+$ **only for the frame**. Equation (4) there gives $\langle\mu_i-h'_i\rangle\ge z-v$ and the maximum is at most $z$. The [original height budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L713-L728) still bounds $s-\mu_{\min C}$. Since $V=\mu_C+\mathrm{Ga}-\mathrm{Main}-C_D$, (1) yields
$$
 \boxed{\mathrm{gapA}\le C_D+\mathrm{LoP}+P+R+F_*(W+P).}
$$
The original [scalar consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L122) therefore still accepts the earlier error budget. Neither a new exponent nor a historical source for the input construction follows.

## What the two later proofs use

The [Sernau repository](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/README.md#L5-L18) at `72fead10` (commit dated 25 November 2026) credits the common Alpöge and Claude proof and the work of the Anthropic team with Claude. Its two editions are related reorganizations. They supply a different route to the analytic input, without identifying the original word lattices or their slopes with later rows.

* **Readable.** For the same data, the [short spanning forms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L254-L286) work for every translate and automorphism. [Enough translates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L443-L453) and the [index bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L370-L379) produce [one independent family](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L87-L134) of $n\ge(1-4/b^2)d$ forms, with $d$ now the target dimension. Write $M=\mathrm{mainAmount}$, $U=f a\log^4 b$, $\Pi=m\,\mathrm{totalRemainder}$. After applying the embedding to the coordinates in the rational metric, the logarithm of the squared covolume is at most $n(M-\Pi+U)$ at every conjugate. [One family of twists](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L136-L151) works for all single lifts. The [index matrices](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L144-L164) work for every allowed twist at a given embedding. For $\iota$ and $\iota\circ\mathrm{conj}$ the [two matrices](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L450-L463) are applied to the **same** twist $\theta_\iota$. There is no need for $\theta_{\bar\iota}=\theta_\iota$.
* **Compact.** [`IndexLe`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L128-L141) allows the matrix to depend on the twist. The [one-determinant proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean#L124-L149) only needs the two matrices for the selected twist. [Theorem C](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L39-L71) uses the same fit family on both sides, squaring the forward volume ratio to cancel the squared inverse. The [basis and index](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L75-L92) have the same joint role. The [final comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121-L145) bounds the missing share times the negative of the shortness exponent explicitly.

The [readable completion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L214-L248) gives, **before** bounding the cost of the $j=d-n$ added vectors and dropping the sign of $M$,
$$
 n\Pi\le (n+d)U+2\delta_{\rm index}+db+j(2x_1^2 b^2+b-M).
$$
This follows by substituting the shortness exponent at line 239. Thus any positive $n$ and matching family for which this right side is at most $n f a\log^5 b$ suffice at this comparison. Near-spanning is used to pay for completion. The signed $-jM$ term would be lost by first replacing $n$ by $d$ on the upper side. [The main inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L130-L156) feeds [the prime remainder](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33-L67), [the real-scale bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L197-L235) and [the induced character](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L239-L267). In [compact](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L149-L190) the window supplies a new `logX₁` and the comparison is invoked on the updated datum.

**A weaker common height test.** For a nonvanishing family $F_\iota$ in either edition it suffices for the product-formula comparison to bound
$$
 \limsup_{N\to\infty}\sum_{\ell<N}
 \frac1{[E:\mathbb Q]}\sum_{\tau:E\hookrightarrow\overline{\mathbb Q}_\ell}
 \sup_{\iota|_E=\tau}\log|\iota F_\iota|_\ell
$$
over primes, for some finite number field $E\subset\mathbb C$. Use finite local suprema and allow a limsup of $-\infty$. Every embedding of $E$ extends to an isomorphism of $\mathbb C$ with $\overline{\mathbb Q}_\ell$ by matching transcendence bases. Both fields are algebraically closed of the same uncountable cardinality over countable fields, hence have that cardinal as transcendence degree. Field enlargement only decreases each summand since embeddings extend with equal multiplicities. Each actual height witness implies this bound with the same cost. Indeed the [readable](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L38-L48) and [compact](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L15-L23) definitions bound all conjugates of a common multiplier $H\ne0$, so $H$ is algebraic (a transcendental can be sent to arbitrarily large transcendentals by automorphisms). Take $E$ containing $H$. Subtracting the averaged local logarithms of $H$ adds its mean archimedean logarithm for sufficiently large $N$, by the [rational product formula on its norm](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L189-L221). This is at most the charged archimedean bound.

For the [readable product](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L489-L508) apply the test to the three displayed factors and the inverse constant Gram determinant, whose multiplier is that determinant. For the compact product use the two cancelling families. Use a common compositum and the same $\iota$ for all factors before taking suprema. The sum of local upper bounds is nonnegative because the product is one, so the same total cost inequality follows. The test even allows grouping factors under one supremum. The readable definition additionally requires nonnegative prime losses on every finite set. For example, pair consecutive primes $p<q$ and use $F_\iota=p^2$ above $p$ and $q^{-1}$ above $q$. Each pair contributes $\log q-2\log p<0$ by Bertrand's postulate. Compact accepts cost zero with $H=1$. Readable cannot give a finite cost since any algebraic $H$ is a unit off finitely many primes and the positive charges at the second primes diverge. This example separates the abstract height tests only.

[Finite controls](lattice-later.py) check the rank counting, trace comparison, loss bounds, determinant signs and choice of local matrices. These are mathematical deductions and source checks without a new Lean build. The historical G31 and J20 input questions remain open.
