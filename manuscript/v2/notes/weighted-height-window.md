# How densely must good scales occur?

Fix a primitive Dirichlet character $\psi$ of order $o$. Let $F$ be the
primitive representatives of its powers, including the conductor-one
character. Give that character weight $1$ and each remaining member weight
$w=(3o+1)^{-1}$. At a good scale $t$ suppose the arithmetic construction
has actually supplied $H(t)\le C t^\theta$ for this one family, where
$1/2<\theta<1$. An auxiliary host may vary with $t$.
The conclusion below excludes zeros to the right of $\theta$ as soon as
every scale in arbitrarily late power windows is within $O(x^{1-\delta})$
of a good scale, for any fixed $\delta>0$. This allows samples at the
integer $k$-th powers for every fixed $k$, however large.

**The observable and its two kinds of control.** 
Write $u_+=\max(u,0)$, and put $D_\chi=L'/L(\,\cdot\,,\chi)$. Direct
expansion of the centered prime sum gives

$$
\begin{split}
 H(x)&=\sum_{n\ge2}{\Lambda(n)b_n\over n}(x-n)_+-x\log x+c_Fx,\\
 b_n&=1+w\sum_{\chi\in F,\ \chi\ne{\bf1}}\Re\chi(n),\qquad
 c_F=1+\gamma+w\sum_{\chi\in F,\ \chi\ne{\bf1}}\Re D_\chi(1).
 \end{split}                                                     \tag{W1}
$$

The inequality $b_n\ge 1-w(o-1)>0$ includes ramified prime powers.
Thus $H+x\log x$ is convex. A second, independent control comes from the
variation of the centered prime-counting function
$E(x)=\sum_{n\le x}\Lambda(n)b_n-x$. Neither fact requires a monotonicity
assumption on $H$. The [ramp and centerings](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/CharFamily.lean#L10-L22)
and [cyclic choice of weights](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/ExplicitFormulaErrorOfHostConditions.lean#L105-L125)
specify the target of this comparison.

**Sampling with a power saving in the distance.** 
Suppose $\lambda>1$, $0<\delta<1$ and $C,D>0$ are fixed. Assume
there are arbitrarily large $Z$ such that for each $x\in[Z,Z^\lambda]$
there exists $t\ge1$ satisfying

$$
|t-x|\le D x^{1-\delta},\qquad H(t)\le C t^\theta.       \tag{W2}
$$

Then every member of $F$ is zero-free in the open strip
$\theta<\Re s<1$. A sample on just one side of $x$ suffices. It may
also lie just outside the window if the arithmetic bound holds there.

*Proof.* Otherwise let $B>\theta$ be the supremum of the real parts
of the nontrivial zeros of all members of $F$. We first show

$$
|H'_+(x)|\ll_{F,B} x^{B-1}\log^2(2x)\qquad(x\ge2).      \tag{W3}
$$

For $B<1$, the truncated explicit formula at a half-integer $v$, with
height $T\asymp v$, gives $E(v)=O_F(v^B\log^2(2v))$. Indeed the
principal main term is $v$; each zero contributes at most
$v^B/|\rho|$, and summation by parts in $N_\chi(T)\ll_F T\log(2T)$
gives $\sum_{|\Im\rho|\le T}|\rho|^{-1}\ll_F\log^2(2T)$.
The finitely many low zeros are absorbed in the fixed-family constant.
The truncation error is $O_F(\log^2(2v))$. Moving from $v=\lfloor
x\rfloor+1/2$ to $x$ leaves the prime sum unchanged and changes its
linear centering by at most $1/2$. See
[Davenport, *Multiplicative Number Theory*, Chs. 16--19](https://link.springer.com/book/10.1007/978-1-4757-5927-3) and
[Kroemer
(2020), Theorem 1.1, (1.2)](https://w3.impa.br/~goncalves/NotesDavenport.pdf#page=33).

The identity $(x/n-1)_+=x\int_1^x {\bf1}_{n\le u}\,du/u^2$
expresses (W1) as $H(x)=x\int_1^x E(u)du/u^2+c_Fx$.
The integral to infinity is $-c_F$: integrate the Euler product at
real $s>1$, then let $s\downarrow1$. The principal term is
$-\zeta'(s)/(s\zeta(s))-1/(s-1)\to-1-\gamma$; a nonprincipal term is
$-D_\chi(s)/s\to-D_\chi(1)$. The bound just proved permits dominated
convergence. Therefore

$$
H(x)=-x\int_x^\infty {E(u)\over u^2}\,du,\qquad
 H'_+(x)={E(x)\over x}-\int_x^\infty {E(u)\over u^2}\,du .
$$

Integration gives (W3), with a constant allowed to depend on $1-B$.
For $B=1$, differentiate the finite ramp sum directly:
$\left|H'_+(x)\right|\ll_F 1+\log x+\sum_{n\le x}(\log n)/n
\ll_F\log^2(2x)$. This case uses no uniform estimate as $B\uparrow1$.

The function $H$ is absolutely continuous on compact intervals.
For (W2), all intermediate scales are comparable to $x$ for large $Z$.
By (W3),

$$
H(x)\le C' x^\theta+O_{F,B,D}\!\left(x^{B-\delta}\log^2(2x)\right)
       \ll x^\sigma,\qquad \sigma=\max\{\theta,B-\delta/2\}<B.   \tag{W4}
$$

The Mellin transform $\Phi(s)=\int_1^\infty H(x)x^{-s-1}dx$ initially
converges on the right and continues meromorphically to $\Re s>0$.
At each zero $\rho$ its residue is a strictly positive weighted sum of
multiplicities divided by $\rho(1-\rho)$. Indeed the ramp transform is
$-D_\chi(s)/(s(s-1))$ before centering, and taking real parts of the
character sums averages the transforms for $\chi,\bar\chi$.
Every pole on the real interval $(\sigma,1)$ thus has positive residue.
The one-sided window criterion excludes all poles to the right of $\sigma$.
For completeness, multiply $H$ by $1+\cos(\tau\log x)$, avoiding the
countably many $\tau$ that produce collisions of original and shifted
pole ordinates or of the two shifts. Subtract $c_\beta x^\beta$ for each
real pole $\beta>\sigma$ of residue $c_\beta$, and then subtract
$Kx^\sigma$ with $K$ greater than twice the constant in (W4). The
result is strictly negative throughout these windows. Its transform is
regular at the real point $B$ and preserves the supremum $B$ of
singular abscissae, since a removed real pole has surviving shifted copies.
This contradicts the sign change on every sufficiently late
$[T^{1-\alpha},T]$, with $\alpha>0$ small and $T=Z^\lambda$,
in [Kaczorowski--Pintz (1986), Thm. 1, (2.2), Cor. 1](https://secure.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf#page=3).
The proof allows $B$ to be an unattained supremum.

**What an arithmetic estimate would have to supply.** 
On $[Z,Z^{3/2}]$, successive integer $k$-th powers have spacing
$O_k(x^{1-1/k})$. Upper bounds at the interior powers suffice, since
the nearest interior power also covers each end for all large $Z$.
There are $O_k(X^{1/k})$ samples per dyadic band and $O_k(Z^{3/(2k)})$
in the window. Equivalently, one may provide at least one good point
in each consecutive subinterval of length comparable to $X^{1-\delta}$
in every band at scale $X$. A bound $O(X^{1-\delta})$ on the total
bad length in each such *dyadic band* is also sufficient if the band
has length comparable to $X$: every open unsampled component then has
length at most the total bad length. The two ends of the power window
can be folded into comparable adjacent bands. These conclusions concern
the actual fixed-$\psi$ height inequality after its conversion to (W1).
A density of Frobenius classes by itself places no good scales along this
real axis. The proof also gives no fixed power saving from gaps of size
$x/\log x$. Even positive density in every dyadic band allows a model
with off-line poles: for $1/2<B<1$,
$x^B\cos(2\pi\log x/\log2)$ is nonpositive on half of each logarithmic
period and has Mellin poles at $B\pm 2\pi i/\log 2$.
Adding $x\log x$ makes this example convex for sufficiently large $x$.
It tests deductions from density and curvature alone.

**A direct integral estimate from the same samples.** 
There is a second way to use the spacing when a numerical upper bound is
needed for the integrated window itself. Let $a,b$ be consecutive
certified samples, $g=b-a$, and $I_{a,b}H$ the chord. Convexity in
(W1) and $(x\log x)''=1/x$ give

$$
H(x)\le I_{a,b}H(x)+{(x-a)(b-x)\over 2a}.
$$

This is the earlier fourth-power estimate;
the chord inequality itself is in
[Jensen (1906), pp. 177--180](https://www.cs.cmu.edu/~suvrit/teach/papers/1906_jensen_sur_les_fonctions_convexes_et_les_inegalites_entre_valeurs_moyennes.pdf#page=3).
If the endpoint heights are at most $Ct^\theta$, with $C\ge0$,
concavity gives $I_{a,b}H(x)\le Cx^\theta$. Integrating each gap, with
the power-window ends certified, gives the irregular-mesh estimate

$$
\int_Z^{Z^{3/2}} H(x)_+\,{dx\over x^{1+\theta}}
 \le {C\over2}\log Z+{1\over12}
          \sum_{[a,b]}{(b-a)^3\over a^{2+\theta}} .               \tag{W5}
$$

In particular $\sum g^3\ll X^{2+\theta}$ for gaps starting in each
dyadic band $[X,2X)$ keeps the integral $O(\log Z)$.
At the half-line threshold finitely many exceptional gaps per band of
length $O(X^{5/6})$ are affordable alongside an ordinary fourth-power
mesh. For comparable gaps filling a band the same budget gives
$g=O(X^{(1+\theta)/2})$. The cubic power is sharp for this curvature
comparison: on one gap set $H=I_{a,b}(x\log x)-x\log x$ and put
$H=0$ elsewhere. The two derivative jumps are upwards, and inside
the gap $H\ge(x-a)(b-x)/(2b)$. Its positive integral for $b\le2a$
is therefore comparable to $g^3/a^{2+\theta}$.

**A signed test using the actual prime powers in each gap.** 
Define $A(u)=u^{-1}\int_u^{2u}H(x)\,dx$. An upper bound
$A(u)\ll u^\theta$ for every moving $u\in[Z,Z^{4/3}]$, on arbitrarily
late windows, gives the same zero exclusion. Indeed its Mellin transform
equals $(2^{s+1}-1)\Phi(s)/(s+1)$ up to an entire function from the
lower cutoff. This follows by writing $A(u)=\int_1^2 H(uv)\,dv$,
extending $H$ by zero below one and interchanging the integrals on the
initial half-plane. The multiplier is nonzero for $\Re s>-1$ and
positive for real $s>0$, so the preceding oscillation proof applies.
For large $Z$, $2Z^{4/3}\le Z^{3/2}$.

The signed average is computable from sampled endpoint values and a
weighted prime-power remainder. For a gap $J=[a,b]$, define its
Dirichlet Green kernel

$$
K_J(x,t)={(\min(x,t)-a)(b-\max(x,t))\over b-a}\quad(x,t\in J).
$$

Put $K_J=0$ outside $J^2$, $I H=I_{a,b}H$ on $J$, and
$W_{J,u}(t)=\int_u^{2u}K_J(x,t)\,dx$.
The distributional identity
$H''=\sum_n\Lambda(n)b_n\delta_n/n-dx/x$ gives, exactly,

$$
\begin{split}
 u A(u)={}&\int_u^{2u} I H(x)\,dx\\
 &+\sum_J\left\{\int_J W_{J,u}(t){dt\over t}
       -\sum_{n\in J}{\Lambda(n)b_n\over n}W_{J,u}(n)\right\}.
 \end{split}                                                       \tag{W6}
$$

Indeed $H-I H$ has zero boundary values on $J$ and the kernel
inverts $-d^2/dx^2$. At a shared endpoint the kernel is zero.
For a complete gap inside $[u,2u]$ its integrated kernel is
$(t-a)(b-t)/2$. Partial end gaps keep exactly the displayed
$W_{J,u}$, so no value of $H(u)$ or $H(2u)$ has to be supplied
between sample points. Thus an upper bound $O(u^{1+\theta})$ on the
right of (W6) for every such $u$ permits prime mass on one gap to
compensate a deficit on another. One signed average for the entire power
window supplies no corresponding moving-window bound. Neither (W2) nor
the arithmetic sum in (W6) is established here on cofinal windows.
