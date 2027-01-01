# One more independent jet row, even when an order is missing

At level $N\ge3$ the [balanced translate construction](bodies44.md#more-orders-on-every-original-frame) supplies every order from zero to $N-2$. **At least one of $N-1$ and $N$ is also available.** The last row may therefore be taken one step later in the determinant argument. This is a new deduction on the release hypotheses, outside Lean and without additional historical credit.

## A family of balanced shifts

Use the same [positive frame and theta law](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsThetaMeanSquareNorm.lean#L26-L62), a nonzero level-one $\theta$ and a nonzero direction $v$. Choose $x$ with $\theta(x)\theta(-(N-1)x)\ne0$. The two nonvanishing sets are open dense because scalar multiplication by $-(N-1)$ is invertible. By the zero argument in [the preceding note](bodies44.md), take $w=x+z_0v$ with $\theta(w)=0$. The functions
$$
 z\longmapsto\theta(w+zv),\qquad z\longmapsto\theta(-(N-1)w+zv)
$$
have finite orders $d\ge1$ and $r\ge0$ at zero. Indeed they are nonzero at $-z_0$ and $(N-1)z_0$ respectively. This avoids assuming anything about singularities of the theta divisor.

Choose a scalar $c$ and constants $a_j$ by factoring
$$
 \prod_{j=1}^{N-1}(Z+a_j)= Z^{N-1}+Z^{N-2}+c .
$$
Since $N\ge3$ the $a_j$ sum to one. For fixed $c$ form
$$
 B_s(y)=\left(\prod_{j=1}^{N-1}\theta(y+w+s a_jv)\right)
              \theta(y-(N-1)w-sv).
$$
The shifts sum to zero for every complex $s$. Each Taylor coefficient in $s$ is entire of level $N$ because the multiplier is independent of $s$. There is no need for the $a_j$ to depend analytically on $c$. For $y=zv$, the first homogeneous part has degree $L=(N-1)d+r$ and, up to a nonzero constant independent of $c$, is
$$
 \left(\prod_j (z+s a_j)^d\right)(z-s)^r.
$$
To find its coefficient at $z^k s^{L-k}$ set $s=1$ and inspect the coefficient of $Z^k$ in
$$
 Q_c(Z)=(Z^{N-1}+Z^{N-2}+c)^d (Z-1)^r.
$$
The term at $c^{d-1}$ is $d(Z^{N-1}+Z^{N-2})(Z-1)^r$. Its $Z^{N-1}$ coefficient is $d(-1)^r(1-r)$. Unless $r=1$ this gives $k=N-1$. When $r=1$ its $Z^N$ coefficient is $d$, so take $k=N$. In either case $L\ge k$ and some $c$ gives a nonzero coefficient. Even the $d+1$ choices $0,\ldots,d$ suffice. Therefore $[s^{L-k}]B_s$ has exact order $k$ on the chosen line, since higher total degrees cannot contribute at order $k$ or below. The gap at $N-1$ for the odd elliptic theta illustrates why the alternative is needed.

## Skipping a dependent row preserves the arithmetic bound

Take the [same arithmetic and supremum data](volume41.md#a-bound-from-a-single-jet-determinant). Fix $m\ge2$ and put $N=m^2$. The [spanning family](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsThetaSectionsBoundedStatement.lean#L11-L13) exists after the second extension and the [integral jets](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/ExistsIntegralJetBasisStatement.lean#L11-L13) cover all indices. As in [the original row test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/GeometryProofs/LineOfKeyDegree.lean#L213-L246), an exact order at one embedding supplies a vector annihilating all lower embedded rows and not the indicated row. Hence the indicated field row is outside the field span of the lower rows.

The rows through $N-2$ are independent. Take row $N-1$ if independent of them. Otherwise it is a **field** linear combination of them, and the alternative just proved forces row $N$ to be independent. Indeed an exact order $N-1$ at the chosen embedding would contradict that dependence. Write $\epsilon=0$ in the first case and $1$ in the second, and choose one nonzero minor on the $N$ rows with indices
$$
 I=\{0,\ldots,N-2,N-1+\epsilon\},\qquad
 S=N(N-1)/2,\qquad S'=\sum_{i\in I}i=S+\epsilon.
$$

When a row is skipped, its field relation survives restriction to the selected columns. It survives every embedding as well. Every vector annihilating the selected earlier rows thus annihilates **all** earlier rows for the final index. No integrality of the relation coefficients is needed for this zero test. Consequently [finite-place elimination](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicSpectrum/Proofs/AdelicProofs/IntegralFlagEmbeddingCriterion.lean#L263-L351) still gives an integral determinant. The jet identity shows that the corresponding analytic derivative row differs from the embedded field row by an element of the span of the preceding selected rows. Thus replacing all these rows does not change the determinant.

Let $A=\sum_{j=0}^{N-1}\log(j!)$. The sum of logarithmic factorials for the selected indices is $A+\epsilon\log N$. Apply the [column estimate](bodies44.md#consequence-for-the-integral-jet-bound) using just these Taylor coefficients. For the same nonzero integral vector $x$ put $\lambda_\sigma=\|x\|_\sigma$. At each embedding the minor $\Delta$ satisfies
$$
 |\sigma\Delta|\,R^{S'}\exp(-A-\epsilon\log N)
 \le M_\sigma^N\exp(N^2\lambda_\sigma^2R^2/2).
$$
Taking $R^2=S'/(N^2\lambda_\sigma^2)$ and using the product lower bound and the mean supremum budget gives
$$
 -\operatorname{mean}_\sigma\log\lambda_\sigma
 \le \frac{NU}{S'}+\frac12\log\frac{eN^2}{S'}
              +\frac{A+\epsilon\log N}{S'}.
$$
Taking the larger of these two bounds removes dependence on the unknown row choice.

## When this improves the previous level

For $t=m^2-1$, the previous prescription $\lceil\sqrt{t+2}\rceil$ uses $m+1$. Compare **the same number of rows**, the same vector and the same $U$. The requirement $U\ge0$ holds for [the stated choice of $U$](volume41.md#a-bound-from-a-single-jet-determinant), since the height is truncated below at zero and both constants are nonnegative. It matters in bounding $NU/S'$ by $NU/S$. As $A\ge0$, the new bound minus the previous one is at most
$$
 -\log(1+1/m)+\frac{\log N}{S+1}<0.
$$
Indeed $2\log m\le m$ for $m\ge2$, $S+1>m(m+1)$, and $\log(1+1/m)\ge1/(m+1)$. The second field extension may differ, as in the previous argument. For $t=3K^2$, the improvement holds along the infinite sequence $m^2-3K^2=1$ starting at $(2,1)$ and iterating $(m,K)\mapsto(2m+3K,m+2K)$. This includes $K=1$.

[Exact checks](spare44.py) recover the decisive coefficient by finite differences in 1,540 test cases, check the radius and comparison identities for 1,000 levels, and verify 40 Pell pairs. They test the algebra and indexing, with the existence of global theta sections and integrality justified above.
