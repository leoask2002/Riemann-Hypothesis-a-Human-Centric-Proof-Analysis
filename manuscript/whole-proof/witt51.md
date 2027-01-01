# One Witt matrix and several lifting distances

The [earlier calculation](k50.md) determines the first error of a powered contraction for a pair of matrices linked by a congruence. In the [actual proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L62-L108) both matrices come from the **same** inverse Witt matrix. This gives a stronger conclusion. One row and, in one case, one column determine the precision at every position of that frame. In particular the shortest distance gives the worst precision. The result concerns the local error of G31. It gives no simultaneous nonvanishing or global cost bound.

## A formula without matrix inversion at each position

Use the [Witt ring and shifts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/ObjPol.lean#L309-L323) of the release. Write $H=g^{-1}$ over $W(k)$ for $k=\mathbf F_{p^f}$, with $f>0$, $p\ge5$, and let $F$ denote Witt Frobenius. Use $v(p)=1$ on this ring. The image of any unit is a unit, and $w^2=p\ne0$ in the coefficient DVR. Thus the order there is exactly $2v$. Set
$$
 \lambda(z)=v(z-[\bar z]),\qquad v(0)=+\infty ,
$$
where the brackets denote the Teichmüller representative. Choose any unit $u=H_{0c}$ and normalize the first row by $x_j=H_{0j}/u$. Define
$$
 a=\min\big(2\lambda(u),\,2\min_j\lambda(x_j)-1\big).
$$
This is the same for every unit pivot, by the proof below.

At a segment distance $d>0$ and initial shift $s$, the two matrices in [the substitution](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L70-L90) are $M=F^s H$ and $B=F^{s+d}H$. We use $N=B^{-1}$, $q=p^d$. The Frobenius power may be reduced modulo $f$ because the field is finite. Keep $d$ unreduced in the ordinary exponent. The [segment conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/BinomialRatio/SegmentStatementHolds.lean#L111-L125) give a positive odd distance at the caller.

Write $\alpha(d)=\nu(S/w-X_0^qZ_0)$ with the coefficient order of [Review 50](k50.md). In dimension $m+1=1$ it equals $a$. For $m>0$ put
$$
 D_d=\begin{cases}
 2d &\text{if the first row has at least two units},\\
 2d+1+2h,\quad h=\min_{i>0}v(H_{ic})&\text{if it has just one}.
 \end{cases}
 \qquad
 \alpha(d)=\min(a,p^d-1,D_d).
$$

**Proof.** For any $z=[\bar z]+e$ the difference $z^q-F^d z$ has order $\lambda(z)$. Indeed $[\bar z]^q=F^d[\bar z]$. For $e\ne0$ every term of $z^q-[\bar z]^q$ has order at least $v(e)+1$, since the linear term has a factor $q$ and every higher term has at least two factors of $e$. But $F^de$ has order exactly $v(e)$. This includes nonunits. If $e=0$ the difference vanishes. Frobenius preserves $\lambda$.

Take $t=F^su$ and $y=F^sx$. With entrywise powers let $\delta=y^{[q]}-F^dy$ and $z=\delta N$. Then
$$
 (M_{0*})^{[q]}N-e_0=
 \big(t^q/F^dt-1\big)e_0+t^q z .
$$
Since $y_c=1$, we have $0=\delta_c=(zB)_c$. Because $B_{0c}$ is a unit, $v(z_0)\ge\min_{j>0}v(z_j)$. Multiplication by an invertible integral matrix preserves the minimum entry valuation, by applying the lower bound also to its inverse. Thus the tail minimum is precisely $\min_j\lambda(x_j)$. Empty minima are infinite. The tail coordinates lose one unit of $w$-order in the contraction, so if the scalar term controls the minimum, it strictly dominates $z_0$. Otherwise the tail already realizes the minimum. This proves that $A$ of Review 50 equals $a$. The support and the column valuation are invariant under the shift. The formula now follows, including the case of a tied minimum.

For a fixed prime and matrix the precision increases strictly with positive $d$ until it reaches $a$, then stays constant. For a common positive power $r$, the [powered error](contraction49.md) has order $r+\alpha(d)+2v_p(r)$ at each position. With different powers one must take the minimum of the adjusted orders separately. A sum of local errors may have cancellation.

## Exact joint counts for lifting a prescribed residual frame

Fix one invertible reduction of $H$ over $k$ and count its lifts modulo $p^n$ uniformly. Inverting the matrix is a bijection, so fixing the corresponding reduction of $g$ gives the same counts. Require $\alpha(d_i)\ge b_i$ at finitely many positions with positive integral thresholds. Suppose $m>0$. Any $b_i>p^{d_i}-1$ is impossible. For several unit entries also reject $b_i>2d_i$. Otherwise put
$$
 L=\max_i\lceil b_i/2\rceil,\qquad
 R=\max_i\lceil(b_i+1)/2\rceil,\qquad
 T=\max\left(0,\max_i\lceil(b_i-2d_i-1)/2\rceil\right).
$$
Use $T=0$ in the several-unit case. If $T>0$, the residual tail of column $c$ must vanish. Subject to these tests and $n\ge\max(1,L,R,T)$ the exact fraction is
$$
 |k|^{-(L-1)-m(R-1)-m\max(0,T-1)} .
$$

Indeed the free first-row lifts correspond bijectively to a pivot lift and $m$ ratio lifts. The pivot must agree with its representative through precision $L$ and each ratio through precision $R$. The sole-unit case also requires divisibility by $p^T$ in the other $m$ entries of column $c$. These coordinates are disjoint from the first row. Each additional prescribed digit costs a factor $|k|$. Every lift is invertible. For $m=0$ only the pivot condition remains. This counts lifts of a fixed residual matrix, without imposing any global compatibility of the lifts.

For instance, at $p=5$ in dimension two with identity reduction, $d=1$ and threshold four, the fraction is $|k|^{-3}$. Adding $d=3$ with the same threshold leaves it unchanged. Multiplying the two marginal fractions would count the same three digits twice. The position tests can therefore be very far from independent.

## Historical scope and verification

The [two earlier applications](witt51-uses.csv) involve raising different lifts to the same prime power and evaluating Witt maps by Teichmüller digits. Neither chooses an unwrapped segment and transports it into a common frame. They receive constituent credit only. The [order consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L222-L226) needs first divisibility. The [identity symbol](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/RestRawTail1Of.lean#L70-L78) imposes an additional condition. No local precision result here replaces that separate test.

[Exact arithmetic](witt51.py) checks 3,456 expansions of two-dimensional frames at 5 and 7 in unramified quadratic rings modulo $p^8$. It realizes Frobenius by conjugation, computes representatives by iteration, and collects each polynomial coefficient directly before taking its order. It includes two shifts, distances 1 and 3, swapped columns, both support cases and long digit agreement. Orders at least 15 are compared only up to that precision. These are algebraic tests in a quadratic subring of an even-degree Witt ring. They do not construct the global data. For a separate test over the prime field the script exhausts 3,026 triangular lifts modulo $p^3$. The pivot and upper-right entry vary over every lift of 1 and 0. It checks the row bound $a$ alone at thresholds 1 through 5, before imposing either distance cap.
