# G31 and J20 · A finite comparison using all the word slopes

The later [shortfall estimate](https://github.com/twinheterodox/riemann-hypothesis/blob/8b73d4b9b68cc4f968c71ed2a6a45a22f00d2dea/three-simplifications-dirichlet-grh/lean/ThreeSimplifications/Slopes.lean#L47-L68) and [integrated rank argument](https://github.com/twinheterodox/riemann-hypothesis/blob/8b73d4b9b68cc4f968c71ed2a6a45a22f00d2dea/three-simplifications-dirichlet-grh/lean/ThreeSimplifications/Slopes.lean#L70-L89) treat a weighted distribution. The [earlier audit calculation](lattice-later.md) already removes the logarithm and centers the trace. Here we keep the integer ranks, the maximum and the mean of **each** word, and the signed improvements of [Review 23](geometry-twenty-three.md). One sort replaces the cutoff search for this estimate. This is a mathematical deduction on retained witnesses, with [finite controls](ranks-twenty-four.py). No historical or Lean credit follows.

## Data and conclusion

Use the [original application](lattice-later.md#the-comparison-at-the-original-inputs) before projection to the numerical bound. Let $n_i$ be the positive source ranks over $K$, $N=\sum n_i$, $P$ the number of ambient rows, $Q$ the number of retained target rows, and $m=\mu_{\min C}$. We have [$N>0$ and $P\ge Q>0$](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L168-L202). Drop any zero source blocks. Keep the actual integral maps, archimedean height bounds $h_i$ for nonzero maps, bases, positive weights, $0\le e\le1/4$, $\eta\ge0$, and both frame estimates. Use the original sources or the integral auxiliary twists of Review 23, with gain $a_i^+$ in **both** maximum and mean. For the original sources set $a_i^+=0$. Write
$$
 t_i=\mu_{\max,i}+a_i^+-h_i,\qquad D_i=n_i(\mu_{\max,i}-\mu_i).
$$
Build a list for each word. When $t_i\le m$ put all $n_i$ entries at $m$. Otherwise start at $t_i$, lower one entry at a time to $m$, and spend $D_i$ this way, stopping once $n_i-1$ entries have reached $m$ or the budget runs out. One entry may stop partway. Ignore any unused budget. Sort the pooled list increasingly as $w_1,\ldots,w_N$.

With the rank bounds $C_j$ defined below, the new test is
$$
 \boxed{\displaystyle Q\mu_C\ \ge\ C_0m+\sum_{j=1}^N (C_j-C_{j-1})w_j.}\tag{1}
$$
The coefficients are nonnegative and sum to $Q$. The whole calculation applies at each selected point separately.

## An integer bound valid for every step

Let $j(u)$ and $\ell(u)$ count source and target entries strictly below $u$. Use the [normalized source lists](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L215-L275) with entries $2\,\mathrm{slopeList}+c_K-h_i$ for the chosen lattices and the [target list](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L324-L385) with entries $2\,\mathrm{slopeList}+c_K$, where $c_K$ is the slope normalizing constant. Divide all multiplicities by $[K:\mathbb Q]$. These really give integer lists. The step rank equality holds for each word at every real threshold, so differences of counts across each jump are multiples of the field degree. The same holds for the target. The normalized means and extrema are the ones above. The [image inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L277-L306) holds for all real thresholds, since this part of the proof places no sign restriction on $s-u$.

For any family of complex source subspaces of total codimension $j$, the codimension of its projected image span in the first $Q$ rows is at most
$$
 B_j=\min\{Q,\lfloor P\,r_\eta(b_e(j/N))\rfloor\},
\quad b_e(a)=\min\{1,a+\sqrt{ea(1-a)/(1-e)}\},\quad
 r_\eta(b)=\frac{2b+\eta+\sqrt{\eta^2+4\eta b(1-b)}}{2(1+\eta)}.
$$
Indeed [the basis changes and projection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L68-L102) identify the needed ranks for the steps. For general subspaces use the same matrices. Scale each by the square root of its weight, giving $A_i$. For $T=\sum_i\|A_i\|_{\rm HS}^2$ the [frame conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L45-L57) in the [operator conventions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/CorankShare/StatementFR.lean#L9-L24) give $T>0$ and
$$
 \|\textstyle\sum A_i A_i^*-(T/P)I\|_{\rm HS}^2\le\eta T^2/P,\qquad
 \|\textstyle\bigoplus A_i^*A_i-(T/N)I\|_{\rm HS}^2\le eT^2/((1-e)N).
$$
The second bound follows by centering at $T/N$ instead of 1 and completing the square $(T/N-(1-e))^2\ge0$. Let $R$ project onto the orthogonal complement of the projected image within the first $Q$ rows, extended by zero, and $S_i$ onto each discarded source space. Since $RA_i=RA_iS_i$, the trace paired with $R$ is at most the second trace paired with $\bigoplus S_i$ before centering. Subtract the scalar parts and use Cauchy–Schwarz on the centered projections. For $q=\operatorname{rank}(R)/P$, $a=j/N$ this gives
$$
 q-\sqrt{\eta q(1-q)}\le a+\sqrt{ea(1-a)/(1-e)}.
$$
Cap the right side at one, then solve the quadratic when $q>b_e(a)$. This proves the bound, including $B_0\le\lfloor P\eta/(1+\eta)\rfloor$. If the full projected image codimension is known, use it for $B_0$.

Where the [uncompressed matrices](lattice-later.md#before-compression-and-at-the-scalar-bound) are still available one can also take the minimum with
$\lfloor P r_{5\,\mathrm{sg}}(b_{e_0}(\Delta+(1-\Delta)j/N))\rfloor$.
Here $\Delta=1-N/N_f$ uses the total full source rank. The block isometries into the full sources carry any retained family to one with exactly that discarded fraction. This option needs those additional frame hypotheses.

There is an additional dimension check. With $j_i$ directions discarded in block $i$ and projected codimension $r$, each retained image in the ambient space has dimension at most $P-r$. Since each null direction costs one in the uncentered squared norm,
$
 \sum_i(n_i-j_i-P+r)_+\le\sum_i\dim\ker A_i\le\lfloor eN\rfloor .
$
Here $A_i$ still denotes the scaled matrix. Thus one may also cap $B_j$ at the largest integer $0\le r\le Q$ with $\sum_i(n_i-P+r)_+\le j+\lfloor eN\rfloor$. This cap is nondecreasing. At $j=0$ even $r=0$ is feasible by the same nullity argument. When the actual block counts are available, use the first inequality directly at each threshold. For a separate wordwise test put $d_i=(n_i-(P-Q)-\lfloor eN\rfloor)_+$. Retaining any subspace in that block loses at most $n_i-d_i$ dimensions in projection when $d_i>0$. Hence the largest $d_i$ target entries dominate in increasing order the smallest $d_i$ clipped entries of that word. Indeed at the $j$th such source entry strictly above $m$, at least $n_i-j+1$ directions of that word remain, giving at least $d_i-j+1$ target entries that high. At $m$ the floor suffices. Thus the sum of the smallest $d_i$ replacement entries for that word plus $(Q-d_i)m$ is another lower bound for $Q\mu_C$ by the prefix argument below.

Put $A_0=B_0$ and $A_j=\min(B_j,A_{j-1}+1)$. Indeed one can enlarge a retained family by one source dimension. Its image gains at most one dimension. Thus the recurrence remains an upper bound for every family. The $B_j$ are nondecreasing since $b_e$ increases to its cap at $1-e$ and $r_\eta$ is nondecreasing. So are $A_j$, with $A_N=Q$ by the zero subspace test. Take $C$ to be the least concave majorant of the points $(j,A_j)$ on $[0,N]$, writing $C_j=C(j)$. It joins some of the points, has nonnegative decreasing slopes, and keeps both endpoints. In particular $\ell(u)\le A_{j(u)}\le C_{j(u)}$.

## Proof of (1) and comparison to the scalar test

Clip the actual normalized source entries below $m$ up to $m$ and sort them as $x_1\le\cdots\le x_N$. For $u>m$ the count is unchanged. Take $z=\max(m,\max_i t_i)$. Integrating the target count from $m$ to $z$ gives $\sum (z-y)_+\ge Q(z-\mu_C)$ over the target entries $y$. On each interval between sorted source entries bound this count by $C_{j(u)}$. Summing the lengths gives
$$
 Q\mu_C\ge C_0m+\sum_{j=1}^N(C_j-C_{j-1})x_j .
$$
Ties give zero lengths. Within word $i$ with $t_i>m$, the smallest $r$ clipped entries sum to at least
$r t_i-\min(D_i,\min(r,n_i-1)(t_i-m))$.
The maximum is attained at least once by [HNExtreme](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/Statement.lean#L84-L89) and [polygon_extreme_slopes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/HNExtreme.lean#L114-L115). This bound is realized simultaneously for all $r$ by the constructed list. For $t_i\le m$ clipping fixes the entire list. Taking the minimum over allocations of any prefix length across the words proves $\sum_{j\le r}x_j\ge\sum_{j\le r}w_j$. Summation by parts with nonnegative decreasing coefficients now proves (1). If actual slopes are available, the preceding gap sum with $A$ and the actual $x$ can be retained as a still stronger bound.

To compare with Review 23 take **any** cutoff $z'$ and width $V=V(z')$ from [its equation (3)](geometry-twenty-three.md#further-deduction--round-each-applicable-step-before-composing). For $z'\le m$ (1) suffices. Otherwise the right side of (1) divided by $Q$ equals
$z-\int_m^z C(\#\{w_j<u\})\,du/Q$.
This expression as a function of its endpoint increases up to $z$ and is then constant. Use endpoint $z'$, extend the lower limit to $z'-V-H\le m$, and put $L=H+V$. In each word the total deficit below $z'$ of the constructed list is at most $D_i+n_i(z'-t_i)_+$. Thus the integral of the count is at most $NV$. Jensen gives the lower bound
$$
 z'-L C(NV/L)/Q .
$$
Here $L>0$ in this case. The smooth curve $\min(Q,P r_\eta(b_e(j/N)))$ majorizes $C$ since it is concave. Indeed $b_e$ is a capped concave function, and $r_\eta$ is concave by the square root formula, increasing since it inverts the increasing branch of $q-\sqrt{\eta q(1-q)}$. The same argument applies to the full version. This recovers the earlier centered estimate with $Q/P$ and hence its looser signed loss budget. No new increase in $H$ or change to the arithmetic ties is needed.

## Two tests that distinguish the arguments

* Take $N=P=Q=4$, $e=1/4$, $\eta=0$. The identity frame meets these inequalities. At $j=1$ the smooth bound gives two dimensions. The recurrence gives one. The hull then gives $C_j=j$. These are permissible frame data, without a claim of strict gain for an actual arithmetic family.
* Dropping concavification with only the means and maxima is unsafe. In the counting relaxation let $N=6$, $P=Q=3$, $e=\eta=0$, $m=0$. For the pooled bound $A_j=\lfloor j/2\rfloor$. Take words $(1/2,1/2,2)$ and $(2,2,2)$ and a target $(1/2,2,2)$ with lower bound zero. All count bounds hold, but using $A$ directly on the replacement list $(0,1,2,2,2,2)$ predicts a target sum of at least 5 instead of $9/2$. Here zero is a valid lower bound, not the exact minimum. To impose the exact minimum as well, prepend one word $(0,0,0)$ and another $(0,0,0)$, add three target zeros, and use $N=12$, $P=Q=6$. The discrepancy persists with the same ratio. These examples test the count inference only.
