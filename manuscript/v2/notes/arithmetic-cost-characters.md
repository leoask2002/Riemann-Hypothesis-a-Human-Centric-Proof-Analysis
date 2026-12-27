# A class group for a whole period of weights

Let $E$ be a totally imaginary abelian number field, $n=[E:\mathbb Q]$, and let $f$ be a multiple of its conductor. Fix a prime $p$, write $F=E(\mu_p)$, and let $\Delta=\operatorname{Gal}(F/E)$. Its faithful character $\omega:\Delta\to\mathbb F_p^\times$ has order $d$. For each $v\mid p$ in $E$, let $d_v$ be the order of the mod-$p$ cyclotomic image of its local Galois group. At $p=2$ the three groups of character values are trivial and the corresponding orders are one. Write $C$ for the $p$-primary part of the ideal class group of $F$ modulo the classes of all primes above $p$. Class field theory identifies $C$ with the maximal abelian unramified $p$-extension group in which those primes split, with the natural action of $\Delta$. All group orders below are finite. For $h\ge1$ put $A_h=(\mathbb Q_p/\mathbb Z_p)(-h)$ and

$$
Z_h=\ker\bigl(H^1(G_{E,S_p},A_h)\longrightarrow
                         \textstyle\bigoplus_{v\mid p} H^1(E_v,A_h)\bigr).
$$

Here $G_{E,S_p}$ permits ramification only at $p$ and infinity. The previously established finiteness of $Z_h$ also follows from duality and finiteness of the even $K$-groups. We use the $\Delta$-action on the class group itself when labeling eigenspaces.

**Proposition 1 (residual rank).** 
Set $u_h=\dim_{\mathbb F_p}(C/pC)_{\omega^{-h}}$.
There is an integer $l_h$ such that

$$
\dim_{\mathbb F_p}Z_h[p]=u_h+l_h-\mathbf1_{d\mid h},\qquad
       0\le l_h\le\sum_{v\mid p}\mathbf1_{d_v\mid h}.                 \tag{1}
$$

In particular, whenever $d_v\nmid h$ for every $v\mid p$, the entire group $Z_h$ is nonzero exactly when this one residual class-group eigenspace is nonzero. For $p\nmid f$ the local cyclotomic image is full, since an unramified extension of $\mathbb Q_p$ is disjoint from the totally ramified cyclotomic extension of level $p$. Then this test applies to all $h$ outside the zero class modulo $p-1$.

*Proof.* Let $Y$ be the inverse image of $Z_h[p]$ in $H^1(G_{E,S_p},A_h[p])$. The long exact sequence for multiplication by $p$ maps $Y$ onto $Z_h[p]$ with kernel $A_h^{G_E}/p$. The cyclotomic image is open and $h\ne0$, so its invariants on this divisible line are finite cyclic. They have a nonzero element of order $p$ exactly when $d\mid h$. The corresponding calculation at $v$ gives local boundary dimension $\mathbf1_{d_v\mid h}$. Write $l_h$ for the dimension of the image of $Y$ in the direct sum of local finite-coefficient cohomology. It is contained in the direct sum of the local boundaries. Its kernel is the strict group with coefficients $A_h[p]$. Restriction to $F$ identifies this last group with $\operatorname{Hom}_\Delta(C,\mathbb F_p(-h))$. Indeed the prime-to-$p$ extension kills the twist, the positive cohomology of $\Delta$ and its local subgroups vanishes by averaging, and unramified characters split at $p$ precisely when they factor through $C$. Equivalently use the unramified-away-from-$p$ Galois group throughout, since $F/E$ only ramifies at $p$. Thus the kernel has dimension $u_h$. Dimension subtraction proves (1). Every nonzero element of a $p$-primary group has a nonzero multiple killed by $p$. *Q.E.D.*

**Theorem 2 (sum over the weights).** 
For $W\ge1$ integral,

$$
\sum_{1\le h\le W}\log|Z_h[p]|
 \le \left\lceil\frac Wd\right\rceil\log|C/pC|
       +\sum_{v\mid p}\left\lfloor\frac W{d_v}\right\rfloor\log p
 \ \ll n(W+p)\log(2fp).                                             \tag{2}
$$

Indeed the $d$ character spaces form a direct sum and each occurs at most $\lceil W/d\rceil$ times. For the second estimate, $F$ has degree $nd$ and discriminant at most $(fp)^{nd}$ by the conductor-discriminant formula. Minkowski's theorem gives one integral ideal of norm at most $2^{nd}(fp)^{nd/2}$ in each class. The number of ideals of norm up to $D$ is at most $D^2\zeta_F(2)\le D^2\zeta(2)^{nd}$ by the Euler product. Thus $\log|C/pC|\ll nd\log(2fp)$. Use $d\lceil W/d\rceil\le W+d$ and the fact that at most $n$ places lie above $p$. The proof works at ramified primes with their actual $d,d_v$.

**An enlarged portion of the arithmetic budget.** 
At an eligible scale $x$ let $t=x^\varepsilon$, $0<\varepsilon<1/52$, $B=\exp(t/2)$, $W=\lfloor x^{401}\rfloor-1$, $n\ll_\psi x^{2+8\varepsilon}$, and $\log(2f)\ll_{\psi,\varepsilon}t^{1/5}\log^2(2x)$. Put

$$
a_p=\left\lfloor\frac{B}{x^5p(W+p)}\right\rfloor.
   \qquad
   \sum_p\sum_{h=1}^W\log|Z_{p,h}(E)[p^{a_p}]|
      =o_{\psi,\varepsilon}(B/x^2).                                 \tag{3}
$$

To see this, each increase in depth costs at most $\log|Z_h[p]|$ by multiplication by $p$. Only $p\le\sqrt{B/x^5}$ contribute. Multiply (2) by $a_p$, then sum using $\sum_{k\le P}1/k\le 1+\log P$ and $\log(2fP)\ll t$ for large $x$. The result is $O_{\psi,\varepsilon}(B x^{-3+10\varepsilon})=o(B/x^2)$. The earlier depth was $\lfloor B/(x^{406}p^2)\rfloor$. Formula (3) reaches primes on the scale $B^{1/2}x^{-5/2}$, as $W=o(B^{1/2}x^{-5/2})$. At small primes the useful part grows approximately linearly with $p$ relative to the earlier depth. The inequality counts a truncated group, whose deep quotient may still be large.

# When the class group determines every coefficient depth

Suppose $p$ is odd and $d_v\nmid h$ for every $v\mid p$. Let $C_{\omega^{-h}}$ denote the Teichm\"uller component of the finite group $C$. This decomposition over $\mathbb Z_p$ exists since $\Delta$ has order dividing $p-1$. Let $e$ be its exponent in logarithmic units, so the exponent is $p^e$, including $e=0$ for the zero group.
For all integers $1\le b\le1+v_p(h)$ there is an identification

$$
Z_h[p^b]\ \simeq\
       \operatorname{Hom}(C_{\omega^{-h}},\mathbb Z/p^b\mathbb Z)     \tag{4}
$$

as abelian groups after choosing a generator of the target line. On $G_F$ the cyclotomic character takes values in $1+p\mathbb Z_p$. Its $h$-th power is $1$ modulo $p^b$ in this range by the binomial theorem. Over $E$ the residual finite-order factor lifts to the Teichm\"uller character because $\Delta$ has prime-to-$p$ order. There are no local or global invariant elements of order $p$, hence no boundaries in the multiplication-by-$p^b$ sequence. The finite-coefficient strict group is consequently the full truncated group. Prime-to-$p$ descent and the class-group quotient now give (4).

If $v_p(h)\ge e$, formula (4) calculates the *whole* $Z_h$, abstractly isomorphic to the dual of $C_{\omega^{-h}}$. Indeed at depth $e+1$ every element on the right is killed by $p^e$; an element of larger order in $Z_h$ would supply an element of exact order $p^{e+1}$ on the left. This argument includes $e=0$. Each nontrivial tame residue class meeting the local test therefore contains an explicit infinite progression of weights on which the full group is determined by a single finite class group. Its step divides $d p^e$. At an unramified $p>W+1$, every required weight meets the local test, and (1) identifies exactly which weights have any contribution at all. An effective simultaneous bound for the class-group data and the complementary deep groups on the varying hosts remains a separate question.

**Antecedents.**  Herbrand and Ribet used the mod-$p$ character components of the cyclotomic ideal class group to distinguish divisibility of individual Bernoulli numbers. Jaulent and Michel related finite quotients of higher wild kernels to twists of logarithmic class groups under a roots-of-unity hypothesis. Here strict splitting leads directly to an ordinary $S$-class group at the tame layer; the comparison range in (4) follows from the weight itself, and (2) counts each tame component once per complete period.
[Ribet, Inventiones 34 (1976), 151--162](https://math.berkeley.edu/~ribet/Articles/invent_34.pdf);
[Jaulent--Michel, preprint (2008), Theorem 3](https://arxiv.org/abs/0801.0919);
[Milne, Class Field Theory, global reciprocity](https://jmilne.org/math/CourseNotes/CFT.pdf).
