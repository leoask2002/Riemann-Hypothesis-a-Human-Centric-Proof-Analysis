# G31 · Bounding the loss when only a few prime levels are known

[The exact search](lift36.md) takes finite sets as input. A count interval in the proof may contain too many primes to list. There is also a certificate using any nonempty **common** set of admissible levels. The certificate bounds a numerical relaxation. It has no historical grade.

## What to compute

Keep the hypotheses, variables and additive constants of the [eleven-clause calculation](scalar-twenty-one.md) and its [prime restriction](chain35.md). At one base point the continuous log offsets are in $[0,\Delta]$, the allowed spread is $D$, the least word weight is $w$, and the allowed scalar slack interval is $[0,K]$. Let $S$ be a finite nonempty subset of offsets known to be allowed on every word. Let $g$ be the largest spacing of $S\cup\{0,\Delta\}$, with zero for a singleton. The added endpoints serve only to measure spacing.

Let $M$ be the continuous maximum and $M_S$ the maximum with every offset in $S$. Define
$$
 \lambda=A-\beta,\quad
 L=\begin{cases}\beta+2\lambda(1-w)&\lambda>0,\\ \beta&\lambda\le0,\end{cases}
 \qquad F(t)=f(B+t)-f(B).
$$
Then
$$
 0\le M-M_S\le |\lambda|g+F(Lg).
$$
For $\lambda>0$ with both endpoints in $S$ one may use the smaller bound
$$
 \lambda(1-w)g+F((A-\lambda w)g).
$$
If the full scalar prime maximum is $M_P$ and $S$ is any such sample of the primes, then $M_S\le M_P\le M$. In particular any computed upper bound for $M$ may be intersected with the bound $M_S+|\lambda|g+F(Lg)$. No lower bound on the maximum over data satisfying the geometric ties follows. The sample can include primes not realized by any tied datum.

## Proof

In the continuous optimizer put the distinguished offset at $y$, all the others at $m$ and keep the optimizing slack $z$. The cost excluding slack is $c=\lambda(wy+(1-w)m)$. The width charged to this word is
$$
 u=B+Ay-c+(1-w)z.
$$
It suffices to construct a sampled trial with cost increase at most $|\lambda|g$ and width decrease at most $Lg$. Both widths will be at least $B$. The objective changes by the difference of the two frame terms and the opposite difference of costs. Increasing concave $f$ loses at most $F(Lg)$ even at $B=0$, using the continuous extension. Indeed for $H>0$ the second derivative of $u\log(1+H/u)$ is $-H^2/(u(u+H)^2)$ on $u>0$. At $H=0$ the term vanishes.

For $\lambda\le0$ the continuous trial has $y=m=\Delta$. Take all offsets at $\max S$. The cost increases by $|\lambda|(\Delta-\max S)$ and the width decreases by $\beta(\Delta-\max S)$.

For $\lambda>0$ take $m=\max(0,y-D)$. Round $y$ down in $S$ to $y'$, using $\min S$ if no lower point exists. Round $\max(0,y'-D)$ up in $S$ to $m'$. Then $m'\le y'$ and the sampled spread is feasible. Both offsets move by at most $g$. In fact if $y'\le y$, the lower threshold moves down by at most $g$ and rounding it up costs at most $g$. If $y'>y$ then $m'=y'=\min S\le g$. This proves the cost estimate. Both widths exceed or equal $B$ since $Ay-c=\beta y+\lambda(1-w)(y-m)\ge0$, and the same holds after rounding. The exact width decrease is
$$
 (A-\lambda w)(y-y')+\lambda(1-w)(m'-m),
$$
which is at most $Lg$. With both endpoints present set $a=y-y'\in[0,g]$. If $y'\le D$ then $m'=0$. Otherwise $m'\le y'-D+g$. In both cases $m'-m\le g-a$. Substitution gives width decrease at most $\beta a+\lambda(1-w)g$ and cost increase at most $\lambda(1-w)g-\lambda a$. This proves the improvement, including the case of a single word. Scalar attainability for a trial is exactly the one in the [prime calculation](chain35.md).

**Why the common-set condition matters.** Two words with allowable sets $\{0,2\}$ and $\{1,3\}$ and $D=0$ have no feasible tuple. Even arbitrarily small separate spacings cannot fix this, as is seen by rescaling the offsets. A shared set is sufficient to keep the spread. Separate density bounds do not imply it.

[The exact arithmetic test](mesh36.py) enumerates all nonempty subsets of a six-point interval, including samples missing both endpoints. It checks the actual charges and widths for each trial, separately testing the stronger inequalities where applicable. It also checks the concavity comparison with a rational increasing concave function. The logarithmic bound follows from the derivative above.
