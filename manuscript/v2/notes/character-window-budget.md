# From weight-zero control to witnesses on a whole page

Fix $0<\varepsilon<1/52$, $A\ge1$, $Y\le x\le Y^A$, $w=Y^{\varepsilon/5}$ and $W=\lfloor x^{401}\rfloor$. Choose one analytic pair $q,d$ as in the preceding trace chapter. On the actual page let $E=K_\chi D_j(\sqrt{-q},\sqrt{-d})$; set $n=[E:\mathbb Q]$ and choose the indicated multiple $f$ of its conductor. The published page size gives

$$
n\ll_\chi x^{2+8\varepsilon},\qquad
       \log(2f)\ll_{\chi,A,\varepsilon} x^{\varepsilon/5}\log^2(2x).
$$

All characters on this page factor through $E$. In particular their orders divide $n$, which divides a fixed target-dependent integer times a power of two. An odd coefficient prime dividing $nf$ thus lies in a fixed set or equals $q,d$; both moving primes eventually exceed $x^{199}$ over this window.

**Most weights, all ordinary characters.** 
Taking the union of (M1) over eligible primes $\ell\le x^{199}$ leaves at most

$$
O_{\chi,A,\varepsilon}
            (x^{400+(41/5)\varepsilon}\log^2(2x))=o(W)                \tag{5}
$$

exceptional integers. For every other $h\le W$, each eligible length for *every* character is bounded by a polynomial in $x$ independent of the character and the particular pair, since its bound is $L_\ell(1+\log_\ell W)$. Indeed $\sum_{\ell\le x^{199}}L_\ell\ll n x^{398}\log(2fx^{199})$, which gives (5). For these slots the original numerical contribution can be charged against the product of trace integers on a polynomial number of polynomial comparison levels. To see this, take one prime $r_\ell$ in (1) with $b_\ell$ large enough that $\ell^{b_\ell}$ exceeds the uniform polynomial upper bound. Then $r_\ell\le (2N W p_K)^{O(1)}$; the original weights and all characters through $N$ use those levels. At each comparison level choose two good distinct rational probes so that at least one is different from $\ell$. Formula (1) and the trace-product theorem of the preceding chapter give a nonzero rational integer charging all the indicated costs, of logarithm $(2N W p_K)^{O(1)}$ after multiplication over primes and weights. This is an ordinary scalar estimate on the actual page. Its modular witnesses can ramify at the additional prime.

**A larger range on the original level.** 
For odd target conductor $M$, take the powers of the target and their moving quadratic twists as in (M1). For even $M$ one can take a fixed subfamily satisfying (4) in a common progression, with the same moving quadratic twists whenever admitted. The following improvement of the choice of $q$ works on the *original* level and designated field. For fixed $A,\varepsilon$ set

$$
P_0=Y^{\varepsilon/20},\qquad P_1=w/\log^2(2Y).
$$

At every sufficiently large $Y$ there is a single eligible pair for which every eligible $\ell\le P_1$ has $\ell^{b_\ell}\mid q-1$, with

$$
b_\ell\ge \left\lceil 10(A+1)\log Y/\log\ell\right\rceil,\qquad
 b_\ell\ge \lfloor P_0/\log\ell\rfloor\quad(\ell\le P_0).             \tag{6}
$$

Only primes prime to $2Mp_K$ are included in the product. The stage-one modulus is the fixed progression modulus times the product of these powers, using the larger displayed lower bound at small primes. Its logarithm is $O_{M,A,\varepsilon}(P_0^2+P_1)$, since $\pi(P_1)\log Y\ll_{\varepsilon}P_1$. With $U=\exp w$ and $Z=Y^{400A}$, one has $\log U/(\log(mZ^2)\log Y)\to\infty$ and $\sqrt{\log U}/\log Y\to\infty$. Hence the relative Chebotarev and exceptional-denominator estimates in the original selection proof apply with arbitrary fixed power savings in $Y$. The primes dividing the enlarged modulus contribute $O((P_1+1)\log Z)=o(\sqrt Y)$ to the mean-square argument, the progression still contains at least $U^{0.9}$ candidates, and the zero-density removal and second-stage construction of $d$ are unchanged. Thus all the analytic clauses hold.
[Thorner--Zaman, Theorem 1.4](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf#page=6);
Detailed normalization, exceptional character and two stages in Proposition 5.

The Euler factor at $q$ now supplies type-II capacity at least $\ell^{b_\ell}\ge Y^{10(A+1)}$ on the literal level. The common field for the bounded-degree family has $n\le8\operatorname{ord}\chi$, $f\mid8Mqd$. Its bound (M1) lies below this capacity uniformly for $\ell\le P_1$, $h\le Y^{401A}$. Consequently all these primes, moving twists and marks meet the full inequality outside at most $O_{\chi,A,\varepsilon}(P_1^2\log(2fP_1))$ weights on the selected pair. The union concerns the entire fixed interval and the varying family members that are admitted there: the bounded-degree field uses $q,d$ and the fixed conductor only, so the exceptional sets can be computed once with $W=\lfloor Y^{401A}\rfloor$. Keeping the second inequality in (6) preserves the earlier all-weight cofinal deductions for fixed fields. This improvement comes from matching the cost of the prime selection to the polynomial bound on nonexceptional lengths.

**How to detect the exceptional ordinary inputs without Iwasawa roots.** 
In (M1) set $T_\ell=L_\ell(1+\lfloor\log_\ell W\rfloor)$ and $a=T_\ell+1$. One finite class group suffices to find every actual ordinary input with $V>T_\ell$. Put $F_a=E(\mu_{\ell^a})$, $C_a=\mathrm{Cl}(\mathcal O_{F_a}[1/\ell])\{\ell\}$, take a splitting unramified coefficient ring $\mathcal O$, and for each admitted pair $\lambda,h$ use $\beta=\lambda^{-1}\omega^{-h}$. Read $\gamma$ as its image in $\mathrm{Gal}(F_a/F)$. Compute

$$
Q_{\beta,h,a}=
 \frac{e_\beta(C_a\otimes\mathcal O)}
      {(\ell^a,\ \gamma-u^{-h})e_\beta(C_a\otimes\mathcal O)} .      \tag{7}
$$

Here $u^{-h}$ is read modulo $\ell^a$. Its length exceeds $T_\ell$ precisely when the original normalized length does.

Indeed the tame inertia at $\ell$ is nontrivial on $\beta$. The kernel and local obstruction in the proof of (M2) are again killed by its projector at level $F_a$. Thus $e_\beta(C_a\otimes\mathcal O)$ is $X_\beta/(\gamma^{\ell^{a-1}}-1)X_\beta$. Under $\gamma=u^{-h}$ the extra relation vanishes modulo $\ell^a$ by the binomial theorem. At positive weight restriction from $\mathbb Q$ to $F$ identifies the rational strict group with its twisted invariant part: the index is prime to $\ell$ in global, inertia and decomposition restriction, and the corresponding inflation and obstruction groups vanish by averaging. Restriction from $F$ to its cyclotomic tower at that twist has zero kernel globally and at the places over $\ell$, by surjectivity of a nonzero $u^{-h}-1$ on the divisible coefficient line; the procyclic group has cohomological dimension one. The extra level conditions agree for the prime-to-$\ell$ character order. Consequently the full specialization of the $\beta$ module has length $V$ over the unramified coefficient ring. Formula (7) truncates each invariant factor of that module to exponent $a$. For integers $d_i\ge0$, $\sum_i\min(d_i,T_\ell+1)>T_\ell$ if and only if $\sum_i d_i>T_\ell$. This proves the test, including $L_\ell=0$. At most $L_\ell$ distinct weights survive the test. Larger depths may still be needed to price the surviving inputs. This finite calculation specifies what to measure on a given field; the bound (5) alone does not control their total cost.
