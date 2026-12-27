# What a tower of theta lifts can buy

In the released prime-sum argument, the output of each theta transfer
enters the next. The length $m$ of the chain varies with the scale of
the sum. Its arithmetic purpose is to accumulate divisibility while
keeping the size of the same integral determinants under control.
Gritsenko's 2010 work provides an earlier construction in which one can
see both the successive transfers and the price of taking another step.
That price determines the geometry of three modular varieties.
[Released transfer matrices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L55-L71);
[divisibilities, heights and sum on the same data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/SChain.lean#L17-L35).

**Six transfers with a visible cost.** 
For $2\le k\le8$, Gritsenko starts with the Jacobi form

$$
\psi_k(\tau,z)=\eta(\tau)^{24-3k}\prod_{i=1}^k\vartheta(\tau,z_i).
$$

Its lift $F_k$ is an orthogonal modular form of weight $12-k$ on a
domain of dimension $k+2$. Its first Fourier--Jacobi coefficient is
$\psi_k$. The odd theta factor has a simple zero at $z_k=0$. Removing
that transverse zero and restricting to the mirror produces the next
lift, up to normalization. Thus $F_8$ yields $F_7$, then $F_7$
yields $F_6$, and the same operation continues to $F_2$.
At the intersection of $j$ of these coordinate mirrors, the original
form has total normal order exactly $j$ at a generic point. It is
divisible by the product of the $j$ normal coordinates, and the
coefficient left after dividing and restricting is a nonzero multiple
of $F_{8-j}$.
[Gritsenko, equation (10) and Theorem 3.2](https://arxiv.org/pdf/1005.3753#page=13);
[successive quasi-pullbacks, proof of Corollary 3.4](https://arxiv.org/pdf/1005.3753#page=18).

After $j=8-k$ steps the weight is $4+j$ and the dimension is
$10-j$. Their difference changes sign at the third step. Gritsenko
also checks the cusp and branch-divisor conditions for the relevant
quotients. His Theorem 2.2 shows that the $D_7$ quotient is of general
type, the $D_5$ quotient has Kodaira dimension zero, and the $D_3$
quotient has Kodaira dimension $-\infty$. Ma subsequently gave a
formula for the quasi-pullback of a Borcherds product as another
Borcherds lift, up to a constant. Its input is contracted against a
theta series of the complementary lattice, subject to his Witt-index
condition.
[Gritsenko, Theorem 2.2](https://arxiv.org/pdf/1005.3753#page=9);
[Ma, Theorem 1.1](https://arxiv.org/pdf/1801.08333#page=2).

**An exact finite-prime calculation.** 
Let $q=\exp(2\pi i\tau)$ and $t=\exp(\pi iz)$. Pairing opposite
exponents in the odd theta series gives

$$
\vartheta(\tau,z)=q^{1/8}(t-t^{-1})U(q,t),\qquad
  U(q,t)\in\mathbb Z[t,t^{-1}][[q]],\quad U(0,t)=1 .
$$

Indeed every $t^a-t^{-a}$, for positive odd $a$, is divisible by
$t-t^{-1}$ over the integral Laurent polynomial ring. Since $\eta$
starts with $q^{1/24}$, the coefficient of $q\prod_i t_i$ in
every $\psi_k$ is $1$. Thus every stage has a Fourier coefficient
which is a unit at every prime.
[Gritsenko's theta series and its normalization](https://arxiv.org/pdf/1005.3753#page=12).

The arithmetic gain appears at specified evaluations. Fix an odd prime
$\ell$. In $\psi_8$ specialize $j$ coordinates to
$t_i=1+\ell^{b_i}u_i$, with $b_i\ge1$ and
$u_i\in\mathbb Z_\ell^\times$; leave the others as Laurent variables.
Since $t_i-t_i^{-1}=(t_i-1)(t_i+1)/t_i$, each specialized factor
pays precisely $b_i$. Thus the minimum valuation over all coefficients
of the resulting series equals

$$
b_1+\cdots+b_j .
$$

The factorization gives the lower bound; the first $q$-coefficient
attains it. For example, $t_1=6,t_2=26$ at $\ell=5$ give minimum
valuation three. This calculation follows from Gritsenko's seed. His
geometric theorem uses its vanishing at the mirrors. Applying the
finite-prime calculation to the released matrices would require proving
that their period evaluations lie in the indicated neighborhoods.

**What can be checked on the actual matrices.** 
At a place where integral lattices for the released chain have been
identified, let $A_1,\ldots,A_m$ be the step matrices over the
fraction field of a discrete valuation ring, with uniformizer
$\varpi$. Suppose $B=A_m\cdots A_1$ has rank at least $s$.
Let $c_s(A)$ be the minimum valuation of its $s$-rowed minors,
and $T_i=\varpi^{-c_s(A_i)}\bigwedge^s A_i$. Each $T_i$ is
integral and has a unit entry. Exterior powers of compositions give

$$
c_s(B)-\sum_i c_s(A_i)
     =\min_{a,b}v\bigl((T_m\cdots T_1)_{ab}\bigr).
$$

Extra divisibility of order $h$ is therefore equivalent to vanishing
of this product modulo $\varpi^h$. The difference is unchanged by
rescaling any step. Such a rescaling changes its finite valuations and
archimedean norm, so a period identity up to scalar alone cannot give
the individual costs. The test applies to a supplied integral
realization and does not assert uniformity over the moving covers.

**Historical disposition.** 
He also gives arbitrary-length chains of local orthogonal--symplectic
theta lifts under explicit rank inequalities; the output may vanish.
Wu's global unitary return theorem recovers the starting cuspidal
representation up to twist under her nonvanishing and cuspidality
hypotheses. Both concern genuine iteration. Gritsenko adds a
geometrically meaningful cost and an application independent of the
Cantor--Straus/Voutier determinant tradition. The general map therefore
retains two earlier uses for all 58 methods. The optional stricter
G31-only sensitivity count remains at 57 of 58: none of these passages uses accumulating
finite-prime divisibility to balance the arithmetic cost of an
adjustable theta chain in its final estimate. G31's uniform signed
height and integral determinant estimates remain open.
[He, §7.3](https://arxiv.org/pdf/math/0210370#page=26);
[Wu, Theorems 5.1 and 5.4](https://arxiv.org/pdf/1409.0770#page=15);
original method card.
