# G13 · A single maximum for each trace and each primitive order

**Result.** The integer test in [NumberU3U](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L30-L45) is equivalent, up to a factor of two in the logarithmic budget, to a test using one maximum per representation class for each primitive order. A correction to this maximum is needed at primes dividing the order. This works for arbitrary indexed families with the stated symmetry, including repeated values. It does not require counting the classes in advance.

The [earlier minimum](g13.md) sums all positive contributions. [The two-mark argument](trace-cost.md) and [the common-character test](depth-twenty-five.md) vary the marks or compare several probes. Here each computation stays at the **one** prescribed Frobenius. It requires neither the [arbitrary classifier test](trace-twenty-two.md) nor a separation of residual eigenvalues.

## Local assertion

Fix the original field, weight $e$, level, prime $p$ and place of norm $Q$. Keep one common choice of all subsequent local data at each odd $\ell\ne p$ and write $v(\ell)=1$. Put $A=Q^e$ and let
$$
 T_z=1+z/A+A/z
$$
be [the prescribed value](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/CongruenceNumberRankThree.lean#L121-L121) under the coefficient isomorphism. Take one representative of a class satisfying either admissibility predicate. Write $t$ for its inverse Frobenius trace. As in the original test, exclude zero gaps on all admissible singletons before any calculation with logarithms.

Write $P_r$ for the primitive $r$th roots, $r=m\ell^a$ with $\ell\nmid m$, and set
$$
 d=\max_{z\in P_r}v(t-T_z)_+,\qquad
 W_{\ell,r}(d)=d+\sum_{j=1}^a c_j\min\left(d,\frac{1}{\varphi(\ell^j)}\right).
$$
Here $x_+=\max(0,x)$, $c_j=\varphi(\ell^j)$ for $j<a$, and $c_a=(\ell-2)\ell^{a-1}$ when $a>0$. For $a=0$ the sum is empty. Then
$$
 W_{\ell,r}(d)\ \le\ \sum_{w\in P_r}v(t-T_w)_+\ \le\ 2W_{\ell,r}(d). \tag{1}
$$
If $A^{2m}\not\equiv1\pmod\ell$, equality holds on the left. In particular away from $r(A^{2r}-1)$ the sum is just $d$.

**Proof.** The case $d=0$ is immediate. Choose a maximizing $z$. For every $w$, including $w=z$ with $v(0)=\infty$, the summand is exactly
$$
 \min(d,v(T_z-T_w)).
$$
Indeed unequal valuations give equality by the ultrametric inequality, and in a tie maximality rules out further cancellation. The valuation of the target difference is the sum of two nonnegative terms because
$$
 T_z-T_w=(z-w)A^{-1}(1-A^2/(zw)).
$$

For the first term, the prime-to-$\ell$ part of $w$ must agree with that of $z$ to contribute. Prime-to-$\ell$ roots reduce injectively. In the remaining factor, fixing a primitive $\ell^a$ root $b$, there is one $w$ with the same component $b$. There are $c_j$ primitive components differing from $b$ by a root of exact order $\ell^j$. For $j<a$ all such ratios preserve primitivity. For $j=a$ the exponent of the ratio modulo $\ell$ must avoid both zero and the negative exponent of $b$. A primitive $\ell^j$ root differs from one by valuation $1/\varphi(\ell^j)$ since the conjugates have equal valuation and $\Phi_{\ell^j}(1)=\ell$. Thus the sum of the first terms truncated at $d$ is exactly $W_{\ell,r}(d)$.

For the second terms, reduction requires $\bar w=\bar A^2/\bar z$. Hence there is at most one choice of primitive $m$-component, and none when $A^{2m}\not\equiv1\pmod\ell$. If it exists, let $u$ be the product of the $m$-components of $z,w$. Then $A^2/u$ reduces to one and has $v(A^2/u-1)=v(A^{2m}-1)\ge1$ by factoring the difference of $m$th powers. The $\ell$-primary factors now have center $b^{-1}$ instead of $b$. The central term contributes at most $d$. All noncentral terms have the same valuations as before since $1/\varphi(\ell^j)<1$ at odd primes. Thus their truncated sum including the center is at most $W_{\ell,r}(d)$. Truncating the sum of two nonnegative terms costs at most the sum of their truncations. This works also when both contributing residue classes coincide. The argument never divides by a difference of eigenvalues, so the double-root cases $t-1=\pm2$ are included.

## Exact charge from the reduction of a quadratic

There is also an exact test. For $d=0$ the answer is zero. For $d>0$ the trace is integral at $\ell$ because every $T_z$ is. Over the algebraic closure of the residue field compute
$
 D=\gcd\big(X^2-\bar A(\bar t-1)X+\bar A^2,\ \overline{\Phi_m}(X)\big).
$
The roots of $\overline{\Phi_m}$ are distinct and precisely the primitive $m$th roots. The reduction of a maximizing label is one of them. Hence $\deg D=1$ or $2$. Put $L=v(A^{2m}-1)$ and $W=W_{\ell,r}(d)$. Denote the sum in (1) by $F_{\ell,r}(t,d)$.

1. If $\deg D=1$ and the quadratic has distinct roots, then $F=W$. The other root is absent from the primitive labels.
2. If $\deg D=2$, then $F=2W-d+\min(d,L)$. The two residue classes are disjoint. The center of the second class contributes $\min(d,L)$ in place of $d$, by the difference calculation above.
3. If the quadratic has a double root, the two residue classes coincide. With $a=0$ just one label contributes, giving $F=d$. With $a>0$ write $c=1/\varphi(\ell^a)$. Then
$
 F=d+\min(d,L+c)
 +2\sum_{j=1}^{a-1}\varphi(\ell^j)\min(d,c+1/\varphi(\ell^j))
 +(\ell-3)\ell^{a-1}\min(d,2c).
$

For the last formula, separate the primitive $\ell^a$ components by their exponent modulo $\ell$. The two centers $b,b^{-1}$ have different nonzero exponents since $\ell$ is odd. At the first center the difference is zero before taking the valuation, giving $d$ after truncation. At the other it has valuation $c+L$. Within either center's class every noncentral component has distance valuation $1/\varphi(\ell^j)$ from that center and $c$ from the other. Each remaining class has $\ell^{a-1}$ members with both valuations equal to $c$. This partitions the labels and accounts for collisions even if the original quadratic has distinct roots in characteristic zero.

## One integer before the local choices

Write $h_r$ for the number of copies of $P_r$ in the given indexed family. They exist by [the automorphism argument](g13.md). For each $\ell$ put
$$
 U_\ell=\sup_{\text{common local data}}
 \sum_{[\rho]}\sum_{r:h_r>0} h_r W_{\ell,r}(d_{\rho,r}).
$$
Keep isomorphism classes distinct even when their traces coincide. Infinite sums of nonnegative terms mean suprema of finite subsums, with empty sums zero. The maximum $d_{\rho,r}$ may use different primitive labels for different classes. This does not move any local choice outside its original quantifier. The finite sets in NumberU3U may be chosen independently for each indexed occurrence, with no repetitions of a class within a set. Thus any finite list of positive terms in the original sum is attainable, up to including all requested pairs in their respective sets. The [singleton and finite-set uses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L157-L172) require exactly this distinction.

By (1) the original local supremum lies between $U_\ell$ and $2U_\ell$. Hence both tests have the same finiteness and support conditions. If $Y=\prod_{\ell\ne2,p}\ell^{\lceil U_\ell\rceil}$ is finite, the least positive original integer is a multiple of $Y$ and divides $Y^2$. This follows prime by prime from $\lceil2u\rceil\le2\lceil u\rceil$. Any uniform bound of the required form on $\log Y$ therefore gives the original assertion with at most twice its constant. In the [actual kernel family](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L131-L145), a nonempty quotient character fiber of index $k$ contributes just the order $r$ of $Q$ modulo the kernel, with $h_r=\varphi(k)/\varphi(r)$. The general assertion also allows families unrelated to $N$.

Replacing $W$ by $F$ in the definition of $U_\ell$ gives the **exact** original supremum. Taking its ceiling in each exponent recovers the least integer itself whenever finite and supported on finitely many primes. This alternative needs the residue of the trace as well as the maximum. It keeps the same order of choices and does not authorize choosing separate local data for each summand.

**Sharp scalar check.** Take $A=7$, $t=-14$ and $\ell=3$. For $r=4$ the two gaps have valuation one. For $r=12$ the four gaps have valuation $1/2$. Indeed at $r=4$ the labels are $\pm i$ and the gaps are $-15\pm48i/7$, with no cancellation modulo three after division by three. At $r=12$ multiply those labels by primitive cube roots. Each target moves by valuation $1/2$ since the second factor in the difference formula is a unit. The two cases have $W=1$ and sum two. These examples use arbitrary local traces and make no assertion of admissibility.

The [independent finite check](orbit33.py) forms the target polynomial by a cyclotomic resultant and shifts it by an integer trace. The constant term gives the sum of valuations, since the leading coefficient is a unit and the roots are integral. For coefficients $c_i$ the maximum valuation is $\max_{i>0}(v(c_0)-v(c_i))/i$ by the first slope of the lower Newton polygon. Among 8,928 tests, 692 have positive total, 315 of these have $\ell\mid r$, 48 have a double root of the quadratic in the label in characteristic zero, and 166 attain the upper factor of two. The exact quadratic test recovers all 692 positive totals. There are 174 single simple matches, 173 cases with two distinct matches and 345 collisions modulo the prime, of which 210 have $a>0$.

The remaining requirements include exclusion of all zero gaps, control of these maxima across the coefficient primes, and a uniform logarithmic bound. No historical witness is inferred from this deduction.
