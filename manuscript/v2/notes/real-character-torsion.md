# Real characters and torsion at two

## 1. Local conditions cost one order of magnitude less

Set $b_m(K)=\prod_p |H^2(\mathcal O_K[1/p],\mathbb Z_p(m))|$ and $S_m(K)=\sum_p\log|Z_{p,m-1}(K)|$. Here $K=E$ or $F$. Both products of group orders relevant to these expressions have finite support by the comparison with finite even $K$-groups, with a finite real-place correction at 2. We claim

$$
\sum_{m=2}^H\big|\log b_m(K)-S_m(K)\big|
       \ll_\psi nH\log(2nH).                                      \tag{2}
$$

First impose all real restrictions as well. Poitou--Tate duality pairs this stricter $H^1$ kernel with the localization kernel inside $H^2$. The image of localization in $H^2$ bounds the discrepancy and has order at most the product of the local $H^2$ orders. By local duality a $p$-adic place $v$ contributes $|A_{p,h}^{G_{K_v}}|$, where $h=m-1$. Complex places contribute 1. At a real place the Tate-modified $H^2$ has order at most 2 and occurs only at 2. Removing the real restrictions from the strict $H^1$ enlarges its order by at most $2^{[K:\mathbb Q]}$, since each real $H^1$ is zero or of order two. These estimates cover both parities with their original finite-place definition. [Poitou--Tate duality and Tate-modified archimedean groups, Geisser--Schmidt, Theorems A and B](https://arxiv.org/abs/1709.06913) $\cdot$ [Comparison for the totally imaginary and real signatures, Rognes--Weibel, Theorems 0.4 and 0.6](https://sites.math.rutgers.edu/~weibel/archive/papers-dir/RognesWeibel.pdf#page=3)

For odd $p\nmid 2Mqd$, the local field is unramified over $\mathbb Q_p$, so its cyclotomic image is the whole $\mathbb Z_p^\times$. The local invariants are trivial unless $p-1\mid h$, and then have order $p^{1+v_p(h)}$. Summing $\log p$ over all appearances of $p-1\mid h$, $h<H$, costs at most $\log((2H)!)$, since $\lfloor H/(p-1)\rfloor\le\lfloor2H/p\rfloor$. The extra $v_p(h)\log p$ over all $p,h$ costs at most $\log(H!)$. Multiply by at most $n$ places. At the bounded set of remaining primes, an invariant of order $p^a$ forces the cyclotomic image modulo $p^a$ into the subgroup killed by $h$. This image has index at most the local degree. The unit group is cyclic at odd $p$, and cyclic times a group of order at most two at 2. It follows that $p^a\le4nh$ in every case. Their combined cost is $O_\psi(nH\log(2nH))$. This proves (2).

For later use put $w_m(K)=|H^0(K,(\mathbb Q/\mathbb Z)(m))|$. A global invariant restricts into the local invariants at any one place; their orders for the positive and negative $m$-th twists agree. The same factorial count, now with the weight $m$ itself and one place at each prime, proves

$$
\sum_{m=2}^{H}\log w_m(K)\ll_\psi H\log(2nH).                      \tag{3}
$$

## 2. Descent at 2 without dividing by two

Fix one $m$ and let $B=Z_{2,m-1}(E)$, $I=\ker(c-1)$, $J=\ker(c+1)$. If $r$ is the number of cyclic summands of $B$, then

$$
\big|\log |B|-\log |I|-\log |J|\big|\le r\log2.                     \tag{4}
$$

Indeed $2B\subset I+J$ by writing $2b=(b+cb)+(b-cb)$, and $I\cap J\subset B[2]$. Both indices in the order formula are at most $2^r$. Corestriction preserves the strict group by the local transfer formula, both on inertia away from 2 and on decomposition groups at 2. Thus $2I\subseteq\operatorname{res} Z_{2,m-1}(F)\subseteq I$. The restriction kernel injects into $H^1(\operatorname{Gal}(E/F),A_{2,m-1}^{G_E})$ by inflation--restriction on absolute cohomology. It is killed by two and is a subquotient of a cyclic group, since the invariants are finite in the rank-one divisible coefficient. Its order is at most two. We obtain

$$
\big|\log |I|-\log|Z_{2,m-1}(F)|\big|\le (r+1)\log2.               \tag{5}
$$

Uniformly in $m$, $r\log2\ll n\log(2f)$. Indeed $B[2]$ is a subquotient of $H^1(G_{E,S_2},\mathbb F_2)=H^1(\mathcal O_E[1/2],\mu_2)$ by the multiplication-by-two sequence. Kummer's exact sequence bounds this space by the product of the dyadic-unit quotient modulo squares and the 2-torsion of the localized class group. The unit dimension is at most $2n$. Minkowski supplies an ideal of norm $\le 2^n\sqrt{D_E}$ in every ordinary class, and the number of ideals with norm $\le Y$ is at most $Y^2\zeta(2)^n$. Use $D_E\le f^n$. [Kummer sequence](https://stacks.math.columbia.edu/tag/03PK) $\cdot$ *Pooling the Tate twists on each moving arithmetic field*, (1)--(3)

At odd $p$, the two sign projectors are integral. The transfer identities identify $Z_{p,m-1}(E)^+$ with $Z_{p,m-1}(F)$ for every $m$. Consequently the total logarithmic contribution of the plus subgroup equals $S_m(F)$ up to the error (5). The minus contribution equals $S_m(E)-S_m(F)$ up to (4) and (5). Insert (2) to obtain

$$
\begin{split}
 C(E,H)={}&\sum_{\substack{2\le m\le H\\m\ {\rm even}}}\log b_m(F)
   +\sum_{\substack{3\le m\le H\\m\ {\rm odd}}}
              \log\frac{b_m(E)}{b_m(F)}
   +O_\psi(nH\log(2nfH)).
\end{split}\tag{6}
$$

In particular at *odd $m$* the complete contribution on $E$, including the noncritical sign, equals the contribution on the totally real $F$ plus an explicit relative class-number term, up to the accumulated error (2). There is no exceptional dyadic weight in this statement.

## 3. Evaluating the two critical products

For even $m$, the totally real abelian field $F$ has regulator rank zero in degree $2m-1$. Equation (2.4) of Burns--de Jeu--Gangl--Rahm--Yasaki gives the unconditional formula

$$
|\zeta_F(1-m)|=2^g
 \frac{|K_{2m-2}(\mathcal O_F)|}{|K_{2m-1}(\mathcal O_F)|}.
$$

At odd primes the integral comparisons identify the even group with $H^2$ and the odd group with the higher roots of unity, since the odd group in question has rank zero. At 2, Rognes--Weibel, Theorem 0.6, has in degree $2m-2$ either the full $H^2$ or the kernel of its surjection onto $g$ real groups of order two. In degree $2m-1$ the group order has dyadic part either $w_m(F)_2$ or $2^g w_m(F)_2$. Hence

$$
\log b_m(F)=\log|\zeta_F(1-m)|+\log w_m(F)+O(g).
$$

The functional equation at positive $m$ supplies

$$
|\zeta_F(1-m)|=D_F^{\,m-1/2}
 \left(\frac{2(m-1)!}{(2\pi)^m}\right)^g\zeta_F(m).
$$

Here $1\le\zeta_F(m)\le\zeta(2)^g$. [Burns et al., Theorem 2.3, Corollary 2.6 and functional equation (2.9)](https://arxiv.org/pdf/1909.09091#page=6) $\cdot$ [Rognes--Weibel, Theorem 0.6](https://sites.math.rutgers.edu/~weibel/archive/papers-dir/RognesWeibel.pdf#page=4)

For odd $m\ge3$, $b_m(E)/b_m(F)$ is precisely the higher relative class number in Kolster's theorem. Put $\eta$ for the quadratic character of $E/F$. The abelian-over-$\mathbb Q$ case includes the full 2-part. Voight's equations (7) and (8) give

$$
\frac{b_m(E)}{b_m(F)}
  =\left(\frac{D_E}{D_F}\right)^{m-1/2}
    \left(\frac{(m-1)!}{(2\pi)^m}\right)^g
    L(\eta,m)\frac{w_m(E)Q_m(E)}2 ,
 \qquad Q_m(E)\in\{1,2\}.
$$

The factors $2^g$ in the relative functional equation cancel exactly. The Euler product gives $|\log L(\eta,m)|\ll g$ for $m\ge3$. These formulas have rank zero on the selected signs, so their estimates require no lower bound for a higher regulator. [Voight, definition of $b_m$, Propositions 1.2--1.3, equations (7)--(8) and Lemma 2.1](https://jvoight.github.io/articles/higherrel-062618.pdf#page=3)

Write $A_e=\sum_{2\le m\le H,\ m\ {\rm even}}(m-\tfrac12)$ and $A_o=\sum_{3\le m\le H,\ m\ {\rm odd}}(m-\tfrac12)$. Inserting the two formulas and (3) into (6) gives the more precise parity-resolved expression

$$
\begin{split}
 C(E,H)={}& A_e\log D_F+A_o\log(D_E/D_F)\\
 &+g\sum_{m=2}^{H}\log\frac{(m-1)!}{(2\pi)^m}
 +O_\psi(nH\log(2nfH)).
\end{split}\tag{7}
$$

Each $A$ equals $H^2/4+O(H)$, and $\log D_E\le n\log f$ absorbs the endpoint difference. Stirling's formula and summation give $\sum_{m=2}^H\log((m-1)!)=\tfrac12H^2\log H-\tfrac34H^2+O(H\log(2H))$. Finally $\sum_{m=2}^H m=H^2/2+O(H)$ and $g=n/2$, proving (1).

## 4. Exact orders on the Gaussian and moving quadratic subfields

Let $k=\mathbb Q(i)$. At every even $h\ge2$ the entire anti-invariant strict group on $k$, across all coefficient primes, has order

$$
\prod_p|Z_{p,h}(k)^-|=
 \frac{|E_h|}{\displaystyle\prod_{\substack{p\equiv1\bmod4\\p-1\mid h}}
                                  p^{1+v_p(h)}} .                       \tag{8}
$$

Here $E_h$ is the Euler number defined by $\operatorname{sech}t=\sum E_h t^h/h!$. For the original target $\chi_{-4}$, $k$ is contained in every host with 2-power relative degree. All of the odd-primary groups in (8) embed by restriction, preserving the conjugation sign, independently of $q,d,j$.

To prove (8), $m=h+1$ is odd. Voight's higher roots and higher unit index have $w_m(k)=4$ and $Q_m(k)=2$: there is no odd ramification, $\mathbb Q$ has one dyadic place and class number one, and no odd prime contributes higher roots since its full cyclotomic image contains $-1$. Equations (6) and (8) in Voight therefore yield $b_m(k)/b_m(\mathbb Q)=2|L(-h,\chi_{-4})|=|E_h|$. For the last equality, the Mellin transform of $1/(2\cosh t)=\sum_{j\ge0}(-1)^j e^{-(2j+1)t}$ equals $\Gamma(s)L(s,\chi_{-4})$ initially for $\Re s>1$. Subtracting finitely many Taylor coefficients at zero and comparing residues at $s=-h$ gives $L(-h,\chi_{-4})=E_h/2$ for even $h$.

At any odd $p$, the quotient of the two global $H^2$ orders has $p$-part equal to the ratio of the full $p$-primary orders. For the rational field, local and global cyclotomic images coincide and there is only one $p$-adic place. The local correction in (1) of the regulator supplement is consequently zero. Over $k$ the corresponding correction is zero at inert $p$ for the same reason. At split $p\equiv1\bmod4$ there are two places and the local and global images are still all of $\mathbb Z_p^\times$; the correction is the logarithm of a single invariant group, giving the denominator in (8). Restriction identifies the plus subgroup with the rational strict group. At 2 the entire strict group of $k$ vanishes: a class of order two lifts to a quadratic character, and the local connecting class at the unique dyadic place can be removed globally since both cyclotomic images coincide. The resulting character is unramified everywhere, hence trivial by class number one. The Euler numbers $E_{2r}$ are odd, by the recurrence from $\cosh t\cdot\operatorname{sech}t=1$ and $\sum_{j\ {\rm even}}\binom{2r}{j}=2^{2r-1}$. Thus the odd-prime computation accounts for the entire integer in (8). It gives orders $1,1,61,277$ at $h=2,4,6,8$, respectively. [Voight, Proposition 1.2(d) and Proposition 1.3](https://jvoight.github.io/articles/higherrel-062618.pdf#page=4) $\cdot$ *All prime powers in the moving-field budget and the higher regulator*, (1) and Section 4

There is a corresponding exact expression on the actual moving quadratic factors. Let $\ell=q$ or $d$, $k_\ell=\mathbb Q(\sqrt{-\ell})$, and $\chi_\ell$ its primitive quadratic character. For the same even $h$, put $m=h+1$ and

$$
T_{\ell,m}=\tfrac14 w_m(k_\ell)|L(1-m,\chi_\ell)|,\qquad
 P_{\ell,h}=
 \prod_{\substack{p\ {\rm odd},\ \chi_\ell(p)=1\\p-1\mid h}}p^{1+v_p(h)}.
$$

Then $\prod_{p\ {\rm odd}}|Z_{p,h}(k_\ell)^-|=(T_{\ell,m})_{\rm odd}/P_{\ell,h}$, where the numerator denotes the odd divisor of the positive integer $T_{\ell,m}=b_m(k_\ell)/b_m(\mathbb Q)$. The odd ramified prime makes $Q_m(k_\ell)=1$ by Voight's Proposition 1.2(c). At this prime $\ell$ the quadratic field lies in $\mathbb Q(\mu_\ell)$, and its completion is the quadratic subfield of $\mathbb Q_\ell(\mu_\ell)$. Thus the local and global cyclotomic images on $k_\ell$ coincide, and there is a single prime over $\ell$; the ramified prime costs no local factor. At all other odd primes the preceding split/inert argument applies. Here $w_m(k_\ell)=2\ell^b$, where $b=1+v_\ell(m)$ if $(\ell-1)/2\mid m$ and $b=0$ otherwise. This follows from the index-two image at $\ell$, trivial odd contribution at every unramified prime, and $i\notin k_\ell$. Since $\ell\equiv3\bmod4$, the quadratic conductor and discriminant assertions apply to both actual auxiliary primes. On each host these two anti-invariant groups inject at every odd $p\nmid\operatorname{ord}(\psi)$ by transfer. Their images have the two distinct quadratic characters and therefore intersect trivially there. For $\psi=1$ this includes every odd prime. The formula is an exact order on these subfields; the host can contain further characters and classes. [Voight, Lemma 1.1 and Propositions 1.2--1.3](https://jvoight.github.io/articles/higherrel-062618.pdf#page=3)

## 5. The remaining budget

Let $U(E,H)=\sum_{m,p}\log|Z_{p,m-1}(E)^{(-1)^{m-1}}|$ over the same ranges, and let $S(E,H)=\sum_{m=2}^H S_m(E)$ count the whole groups. Equation (4) gives

$$
|S(E,H)-C(E,H)-U(E,H)|\ll nH\log(2f).
$$

Thus (1) is an explicit quantity to add to the still unknown opposite sign, with an error uniform before any auxiliary pair or interval is selected. It also gives a lower bound for $S(E,H)$ since $C$ counts subgroups. At the original cutoff the expansion establishes the all-scale critical contribution on every host. It leaves open the size of $U$ on the same fields and the marked trace comparison. No conclusion among the five endpoints follows independently from this estimate.
**Exact replay.** The companion Python program compares fifteen Euler numbers with generalized Bernoulli evaluations, tests the split-prime divisor on 120 moving-factor examples, and enumerates 208 integral dyadic involutions. These checks exercise the arithmetic formulas and the group-order error in (4). The cohomological identification uses the theorems proved or cited above.
