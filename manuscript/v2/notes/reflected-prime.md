# Reflected primes and higher orders

## 1. The obstruction and the result

Let $E/\mathbb Q$ be a finite abelian extension of conductor $f$, let $p$ be an odd prime with $p\not\mid f\varphi(f)$, and let $h\ge1$. Write $A_h=(\mathbb Q_p/\mathbb Z_p)(-h)$ for the discrete module on which Galois acts by the inverse $h$th power of the cyclotomic character. Let $Z_h$ be the kernel of localization at every $v\mid p$ on $H^1(G_{E,S},A_h)$, where ramification is allowed only above $p$ and infinity. Let $c$ be complex conjugation, and write $N_h=Z_h^{c=(-1)^h}$. This is the sign that the special-value estimate in the earlier manuscript leaves to be bounded. The original sum charges $\log |N_h|$ for each prime and weight.

**Theorem 1.** Write $B=\operatorname{Gal}(E/\mathbb Q)$, $g=\#\{v\mid p\}$, and let $\mathcal O$ be the integers in a finite unramified extension of $\mathbb Q_p$ containing the values of all characters of $B$. For each character $\chi$ of parity $\chi(-1)=(-1)^h$, take its primitive Dirichlet representative of conductor $d$. Choose an integer $k\ge1$ prime to $dp$. Put $m_a=dp^a$ and define

$$
s_a(\chi,h;k)=\sum_{\substack{1\le u<m_a\\(u,m_a)=1}}
 \left\lfloor\frac{ku}{m_a}\right\rfloor\chi(u)^{-1}u^{-h-1}
 \quad\text{in }\mathcal O/p^a .
 \tag{1}
$$

The residues define $s\in\mathcal O$. If for every parity component a chosen $s$ has finite valuation $t_\chi$, then

$$
\frac{\log |N_h|}{\log p}\ \le\ (g-1)b_h+\sum_{\chi}r_{\chi,h}t_\chi,
 \qquad b_h=\begin{cases}1+v_p(h)&p-1\mid h,\\0&\text{otherwise}.\end{cases}       \tag{2}
$$

Here $r_{\chi,h}$ is the residual dimension of the $\chi$-part of $N_h[p]\otimes\mathcal O$ over $\mathcal O/p$. The rank is finite. A single residue of valuation $t<a$ already certifies $t_\chi=t$. When $g=1$ or $b_h=0$, the full $\chi$-component has exponent at most $p^t$.

An example with every positive weight occurs over $\mathbb Q(\sqrt{-11})$. At each of $13,19,29,41$, the entire group $N_h$ vanishes for all $h\ge1$. Section 6 gives verifiable finite certificates. Section 5 shows how a simple zero bounds the combined cost of every weight in a branch except at most one.

## 2. From a strict class to an ideal

Put $V=A_h[p^a]$, $K=E(\mu_{p^a})$ and $\Delta=\operatorname{Gal}(K/E)$. All completions of $E$ over $p$ are unramified. The cyclotomic extension at $p$ is totally ramified, so the global and each local cyclotomic image are $\mathbb Z_p^\times$ and each decomposition group for $K/E$ is all of $\Delta$. The invariants $A_h^{G_E}$ and $A_h^{G_{E_v}}$ are the same subgroup $I$ of order $p^{b_h}$. Indeed the tame units force zero unless $p-1\mid h$. In that case $(1+p)^h-1$ has valuation $1+v_p(h)$ by the binomial theorem.

Let $U_a$ denote the kernel with the same local conditions in $H^1(G_{E,S},V)$. The coefficient sequence for $p^a:A_h\to A_h$ gives an injection $U_a\hookrightarrow Z_h[p^a]$. A finite-coefficient class that maps to zero comes from $I/p^a I$. Its restriction to any completion has the identical boundary group, so local triviality forces it to be zero. Conversely lift any class of $Z_h[p^a]$ to finite coefficients. Its localizations lie in $I/p^a I$; changing the lift adds the same element in each of the $g$ places. Thus

$$
Z_h[p^a]/U_a\ \hookrightarrow\ (I/p^aI)^g/\operatorname{diag}(I/p^a I).
 \tag{3}
$$

These maps respect $B$ and the conjugation signs (the copies at the places are permuted with their coefficient actions). Their orders give one total loss of at most $p^{(g-1)b_h}$. A basis of $V$ fixes the identifications below.

Restriction to $K$ injects $U_a$ into the homomorphisms $\operatorname{Cl}(K)\to\mathbb Z/p^a$ that vanish at the prime classes above $p$. Indeed the action on $V$ over $K$ is trivial, and the restricted class is everywhere unramified and split at those places by the Artin map. A class in the kernel of restriction inflates from $H^1(\Delta,V)$. Restricting at any place above $p$ gives the same inflation, which is injective by inflation--restriction. Thus such a strict class is zero.

Identify the additive target with $\mu_{p^a}$ by choosing a primitive root. Kummer theory now embeds these characters in $K^\times/K^{\times p^a}$. If $\alpha$ represents a character, $K(\sqrt[p^a]{\alpha})/K$ is unramified and split above $p$. For every finite place $w$, $p^a\mid v_w(\alpha)$, since the extension is unramified and contains a $p^a$th root. Consequently $(\alpha)=J^{p^a}$ for a unique fractional ideal $J$. Its class in $\operatorname{Cl}(K)[p^a]$ is independent of the representative. The map to $[J]$ is equivariant for the natural action on the Kummer radical. Its kernel is represented by global units. The distinction between equivariance on additive characters and on roots of unity determines which sign of the class group can be used.

## 3. Why the reflected character is odd

The product decomposition $\operatorname{Gal}(K/\mathbb Q)=B\times\Delta$ comes from $E\cap\mathbb Q(\mu_{p^a})=\mathbb Q$. Lift $B$ by elements fixing all $p$-power roots of unity. If $\delta\in\Delta$ acts on a primitive root by the power $u$, the original additive character obeys $\phi(\delta x)=u^{-h}\phi(x)$. On characters with values in roots of unity the natural action is $\delta_\mu\circ\phi\circ\delta^{-1}$, hence the scalar is $u^{1+h}$. On $B$ the original action is preserved. On the $\chi$-component coming from $N_h$, total complex conjugation acts by $\chi(-1)(-1)^{1+h}=-1$.

**Lemma 2.** On these components the ideal map of §2 is injective.

**Proof.** A minus unit class in $\mathcal O_K^\times/\mathcal O_K^{\times p^a}$ is represented by a root of unity. Indeed $v/\bar v$ is a unit whose complex conjugates all have absolute value one, so it is a root of unity by Kronecker's theorem. On the minus part the operator $1-c$ is multiplication by two, which is invertible. The same argument uses the CM property when $E$ is real, because $K$ is CM. At a place $w\mid p$ the local group of $p$-power roots is exactly $\mu_{p^a}$. The $p$-cyclotomic ramification degree increases by $p$ at the next level and the unramified base extension leaves it unchanged. A global $p$-power root that is a local $p^a$th power must therefore be $1$. Prime-to-$p$ roots are already global $p^a$th powers. Splitting at $w$ forces the radical class to be a local $p^a$th power. This eliminates the entire kernel. Scalar extension to $\mathcal O$, which is flat over $\mathbb Z_p$, preserves the injection. 

For the character $\chi$, let $E_\chi$ be the subfield fixed by its kernel. An invariant $p$-primary ideal class descends to $E_\chi(\mu_{p^a})$ after the coefficient extension. In fact, ideal extension after norm sums over $\ker\chi$, hence multiplies this component by the unit $|\ker\chi|$. Extend the descended ideal class further to $L=\mathbb Q(\mu_{dp^a})$. Norm after extension is multiplication by the degree, a divisor of $\varphi(d)$ and a $p$-unit. Both operations preserve the specified eigencharacters. Thus an element of the strict $\chi$-part injects, up to multiplication by units, into $\operatorname{Cl}(L)[p^a]\otimes\mathcal O$, with $\sigma_u$ acting there by $\chi(u)u^{1+h}$. Using the primitive conductor prevents extra primes in $f/d$ from adding avoidable factors to (1).

Choose a generator of $\mu_{p^a}$ only to construct the additive isomorphism. Changing it multiplies the image by a unit. Neither the eigencharacter nor any order or vanishing test in this paper depends on that choice.

## 4. An integral annihilator and its precision

For $L=\mathbb Q(\mu_m)$ let $\theta_m=m^{-1}\sum_{u}u\sigma_u^{-1}$, summing over $1\le u<m$ prime to $m$. Stickelberger's theorem says that integral elements of $\mathbb Z[\operatorname{Gal}(L/\mathbb Q)]\theta_m$ annihilate $\operatorname{Cl}(L)$. Multiplication by $k-\sigma_k$ gives at $\sigma_u^{-1}$ the coefficient $(ku-[ku]_m)/m=\lfloor ku/m\rfloor$, where $[ku]_m$ is the least positive residue. Evaluating on §3's eigencharacter gives (1). This proves annihilation on the strict finite-coefficient image, even if the order of $\Delta$ is divisible by $p$; only the action on that image was evaluated. See [Washington (1997), Chapter 6](https://doi.org/10.1007/978-1-4612-1934-7), or [1, Theorem 4.5.6].

To compare $a+1$ with $a$, write $m=dp^a$. All $p$ lifts $u+jm$ of a unit are units. Since $k$ is prime to $p$,

$$
\sum_{j=0}^{p-1}\left\lfloor\frac{k(u+jm)}{pm}\right\rfloor
 =\left\lfloor\frac{ku}{m}\right\rfloor+\frac{(k-1)(p-1)}2 .
 \tag{4}
$$

Write $kj=pq_j+r_j$ and sum using the permutation $j\mapsto r_j$ to see this identity. The values of the weight $\chi(u)^{-1}u^{-1-h}$ are constant modulo $p^a$ on these lifts. The additional constant in (4) has zero weighted sum: the weight is odd and units pair as $u,-u$ modulo $m$. Thus $s_{a+1}\equiv s_a\bmod p^a$.

If $s_a$ has valuation $t<a$, each later level has the same valuation. The strict $\chi$-part there is killed by $p^t$. Its number of cyclic generators over the unramified DVR $\mathcal O$ is at most $r_{\chi,h}$, because its $p$-torsion embeds in the corresponding part of $N_h[p]\otimes\mathcal O$. Finiteness at residual depth follows, for example, from the finite ideal class group in §3 and the finite quotient in (3) at $a=1$. The $\mathcal O$-length is at most $r_{\chi,h}t$. Add over the characters using the integral idempotents ($p\not\mid |B|$) and use (3) just once. Scalar extension to an unramified DVR preserves length. Taking arbitrarily large $a$ proves (2); the increasing $N_h[p^a]$ exhaust the torsion group $N_h$. If (3) vanishes the exponent assertion follows at every level. 

**Cost of the local discrepancy.** For $1\le h<H$, only $p\le H$ can have $b_h>0$. Writing $n_E=[E:\mathbb Q]$, summing $(g-1)b_h\log p$ over all admissible primes and weights costs at most $2n_E H^2\log(2H)$. Indeed $g\le n_E$ and $b_h\log p\le\log p+\log h$. On the project's fields this is polynomial in the scale, and fits inside any fixed positive fraction of its exponential allowance for large scales. Equation (2) still requires the weighted lengths coming from (1).

## 5. One possible large weight on a simple branch

Fix $\chi,k,h_0$ as above, $q=p-1$, and let $s(j)=s(\chi,h_0+qj;k)$ for $j\ge0$. Suppose $s(0)\equiv0\bmod p$, and define, for $m=dp^2$ and $Q_p(u)=(u^{p-1}-1)/p\bmod p$,

$$
D=-\sum_{u\in(\mathbb Z/m)^\times}\left\lfloor ku/m\right\rfloor
 \chi(u)^{-1}u^{-1-h_0}Q_p(u)\pmod p .
$$

Take least positive representatives in the floors. For $r\ge1$ and $b\ge0$,

$$
s(j+bp^{r-1})-s(j)\equiv bp^r D\pmod {p^{r+1}} .                   \tag{5}
$$

Indeed $u^{-qbp^{r-1}}\equiv1-bp^r Q_p(u)\bmod p^{r+1}$ by the binomial theorem for odd $p$. In the difference of the two level $r+1$ sums, the remaining weights modulo $p$ depend only on $u$ modulo $dp^2$. In (4) all constant corrections disappear after weighting: $Q_p(-u)=Q_p(u)\bmod p$ and the other factor is odd. Repeated projection to level two proves (5).

If $D\ne0$, at most one digit $b\in\mathbb F_p$ can lift a zero from one level to the next. Over residue degree one there is exactly one; for larger residue fields the prospective digit may lie outside $\mathbb F_p$. At depth $a$ the surviving $j$ lie in at most one class modulo $p^{a-1}$. For $J$ consecutive nonnegative indices, remove a weight $j_*$ of largest valuation, allowing infinity. Then

$$
\sum_{j\ne j_*}v_p(s(j))\le (J-1)+v_p((J-1)!).                    \tag{6}
$$

For depth one the count remaining is at most $J-1$. At depth $a\ge2$ the count before removal is at most $1+\lfloor(J-1)/p^{a-1}\rfloor$ when nonempty. Removing a maximizer removes one from every nonempty depth. Sum the floors and use Legendre's formula. Thus at most one integer weight can have infinite valuation on a simple branch. Multiplying (6) by the maximum residual dimension and by $\log p$ bounds the corresponding strict costs with the possible largest weight and (3) accounted for separately. A branch with $D=0$ requires additional information. A zero scalar gives no lower bound on any cohomology group.

**Example.** For $E=\mathbb Q$, $p=37$, $h=4+36j$, $k=2$, the depth-two coefficient at $j=0$ is $296=8\cdot37$ and $D=1$. The next possible zero has $j\equiv29\bmod37$. At depth three the only surviving residue is $j\equiv29+8\cdot37=325\bmod1369$. All other weights on the branch have the certified exponent bound indicated by the first level at which their coefficient is nonzero. The factor $p-1$ in the progression comes from the tame cyclotomic action, and the additional factors of $p$ from successive lifts.

{*Figure 1.* Each dot is a possible next digit. The highlighted digit is the sole one for which the annihilator still vanishes at the indicated precision. Following both digits gives $j=325\bmod1369$.}

## 6. Worked fields and arithmetic checks

**Corollary 3.** For $E=\mathbb Q(\sqrt{-11})$ and $p=13,19,29,41$, one has $N_h=0$ for every $h\ge1$.

**Proof.** Each listed prime is a quadratic nonresidue modulo 11, so there is one place of $E$ above it. The group $B$ has two characters. The required one is trivial for even $h$ and is the Legendre symbol modulo 11 for odd $h$. At depth one the exponent of $u$ is periodic in $h$ with period $p-1$, including its zero residue. The following reproducible calculation evaluates all $98$ residues across the four primes. Every entry found is a unit. Equations (1)--(3) now give the assertion at all depths. 

| $p$ | 13 | 19 | 29 | 41 |
|---|---|---|---|---|
| weight residues tested | 12 | 18 | 28 | 40 |
| weight residues with a unit | 12 | 18 | 28 | 40 |
| smoothers needed | 2 | 2,3 | 2 | 2,3 |

Here is the complete finite verification procedure. For $h=1,\ldots,p-1$ set $(d,\chi)=(1,1)$ or $(11,(\cdot/11))$ by parity. For $k=2,3$ evaluate (1) modulo $p$, using modular inverses for negative powers. At $p=19$ the first unit at each successive weight is

$$
3,11,18,7,16,2,16,16,6,9,3,15,4,8,4,12,13,6 .
$$

Only the ninth weight needs $k=3$. This includes the exceptional weight $18$.

**Depth-two tests.** The broader replay covers $186$ parity components for the trivial character or the character modulo 11, at the primes $7,13,17,19,23,29,31,37,41,43,47,53,59$, retaining $p>d$ and $1\le h\le\min(16,p-3)$. The first test is a unit in $182$ cases. The four other base weights have valuation exactly one at depth two:

| $p$ | $d$ | $h_0$ | $s_2$ with $k=2$ | $D$ | next $j\bmod p$ |
|---|---|---|---|---|---|
| 17 | 11 | 9 | 102 | 5 | 9 |
| 17 | 11 | 11 | 238 | 6 | 9 |
| 37 | 1 | 4 | 296 | 1 | 29 |
| 59 | 1 | 14 | 236 | 15 | 43 |

The script checks all one-digit lifts in these four cases and compares direct group-ring multiplication with the floor sum. For the two conjugate quartic characters modulo $5$, $p=13$, $h=3$, $k=2$, the residues at depth two are $143$ and $164$ (send $2\bmod5$ to the root of $i^2=-1$ lifting $5\bmod13$, and to its inverse respectively). Only the first reduces to zero. This tests the inverse character in (1). Across the broader scan the depth-one values are checked independently by the Bernoulli formula on the next page. These calculations certify the stated cases and do not determine the order of a group when the test gives a nonunit.

## 7. Historical inputs and the open sum

For $n=p-1-h$, $2\le n\le p-2$, put $\lambda=\chi^{-1}$. The independent residual check used in §6 is

$$
s_1\equiv\big(k-\chi(k)k^{1-n}\big) B_{n,\lambda}/n \pmod p.       \tag{7}
$$

Here $B_{n,\lambda}=d^{n-1}\sum_{a=1}^d\lambda(a)B_n(a/d)$, with the usual zero extension and $B_1(x)=x-\tfrac12$. To verify (7), set $m=dp$. Compare $(ku)^n$ with $[ku]_m^n$ by the binomial theorem modulo $p^2$. After summing with $\lambda(u)$ the difference is $(k^n-\chi(k))\sum_{(u,m)=1}\lambda(u)u^n$. Dividing by $mnk^{n-1}$ gives the floor sum modulo $p$. To evaluate the normalized power sum, include multiples of $p$ temporarily. For each unit $a\bmod d$ take $1\le a\le d$ and use

$$
\sum_{j=0}^{p-1}(a+dj)^n
 =\frac{d^n}{n+1}\big[B_{n+1}(a/d+p)-B_{n+1}(a/d)\big].
$$

The linear term after division by $dp$ is $d^{n-1}B_n(a/d)$; all higher terms vanish modulo $p$. Their Bernoulli indices are at most $n-1<p-1$, so the coefficients are $p$-integral, and $p\not\mid n+1$. The omission of multiples of $p$ changes the normalized sum by a multiple of $p^{n-1}$. Finally $u^{n-1}\equiv u^{-h-1}\bmod p$. This proof also explains why a fixed positive $h$ tests a Bernoulli index that moves with $p$.

*Historical uses.* Scholz--Leopoldt reflection compares character ranks by Kummer duality; Gras [2] treats local splitting and ramification. Herbrand's cyclotomic class-group criterion evaluates an integral Stickelberger annihilator on an odd component [1]. Kellner [3, Theorems 3.1 and 7.2, Corollary 7.3] lifts nonsingular irregular pairs uniquely and reconstructs each negative odd zeta value from both its exceptional-prime denominators and its complementary irregular-prime numerators, including singular branches. The corresponding formula for Bernoulli numbers and its zeta restatement are one application. Brent--Harvey [4, §2] give the denominator correction and a storage bound for an entire list of Bernoulli numbers; the storage argument uses the integer part. These are comparisons for the prime partition. An all-prime, all-weight upper estimate for the growing cohomology groups still requires its own proof.

*Remaining estimate.* At primes $p\not\mid f\varphi(f)$ the boundary loss in (2) is affordable. Unit tests and (6) control specified branches. Uniformly bound the residual ranks times the remaining valuations over all required primes and weights, or bound the corresponding groups directly where a scalar vanishes. A large exterior prime can exceed the whole weight range, leaving just one weight on its branch. Neither the factorial bound nor a finite scan pays for those weights across varying primes. Primes excluded by the hypothesis, the second sign, trace divisibility, geometric estimates and common-window requirements retain their respective inputs. The reconstruction of the G14 estimate and the five endpoints remains open.

{ [1] [Sharifi, *Iwasawa Theory*, §§4.4--4.5](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch04.html), including classical Stickelberger and Herbrand. [2] [Gras, *Th\'eor\`emes de r\'eflexion* (1998)](https://www.numdam.org/item/JTNB_1998__10_2_399_0/). [3] [Kellner, *On irregular prime power divisors of the Bernoulli numbers* (2007)](https://doi.org/10.1090/S0025-5718-06-01887-4). [4] [Brent and Harvey, *Fast computation of Bernoulli, tangent and secant numbers* (2011 preprint)](https://arxiv.org/abs/1108.0286). Pinned arithmetic operation and dependencies.}

## 8. Two historical uses of the combined prime estimate

The G14 card isolates two operations in the original exterior count. A congruence in the weight limits the exceptional coefficient primes; a joint estimate pays for the complementary primes. The costs are added over the same weight range. Here are two earlier applications of that method to different quantities. The range estimates below spell out the transfer from their per-weight formulas.

**Special values at negative odd integers.** Write $|\zeta(1-2e)|=U_e/V_e$ in lowest terms. Kellner [3, Corollary 7.3, p. 434] gives an unconditional product over all primes. Those with $p-1\mid 2e$ contribute $p^{-1-v_p(2e)}$. The other nonunit factors have positive valuation described by the ordinary or singular branches of irregular pairs. Thus $V_e=\prod_{p-1\mid2e}p^{1+v_p(2e)}$, and all complementary costs together equal $\log U_e$. Since $p\le2e+1$ on the exceptional set, $\log V_e\le\log(2e)+(2e+1)\log(2e+1)$. Euler's formula gives $|\zeta(1-2e)|=2(2e-1)!\zeta(2e)/(2\pi)^{2e}$. Charging both signs positively gives the common sum

$$
\sum_{1\le e<t}\sum_p |v_p(\zeta(1-2e))|\log p
 =\sum_{e<t,\ e\ge1}(\log U_e+\log V_e)=O(t^2\log(2t)).
$$

At $e=6$ the complementary cost includes $\log691$. The map counts the published combination once. The displayed summation is our consequence of its uniform formula.

**Higher relative class numbers.** Let $K/F$ be an absolutely abelian CM extension with $F=K^+$, $n=[F:\mathbb Q]$, and $m\ge3$ odd. Voight uses the integer $w_m$ of higher roots of unity and a special value to estimate the full integer $h^-_m(K)$ in a Brauer--Siegel type theorem and in a classification. By his Lemma 1.1, if $p^j\mid w_m$, odd $p$, then $\varphi(p^j)\mid2nm$. For $p=2$ the corresponding cyclotomic field lies in $K$. Thus every such $p^j$ is at most $4nm$, and $\log w_m\le 4nm\log(4nm)$. Write $|L(\xi,1-m)|=U/V$ in lowest terms for the quadratic character of $K/F$. Proposition 1.3 gives

$$
2^{n+1}Vh^-_m=Uw_mQ_m,\qquad Q_m\in\{1,2\}.
$$

In particular $V\mid w_mQ_m$. Every prime outside $2w_m$ contributes exactly its valuation in $U$. Including the primes in $2w_m$ adds at most $\log(w_mQ_m)$ beyond the total numerator allowance $\log U$. Equations (7)--(8) and Lemma 2.1 bound $\log^+|L(\xi,1-m)|$ by $O(m\log(d_K/d_F)+nm\log(2m))$ for absolute discriminants $d_K,d_F$. Together these give $O(t^2[\log(d_K/d_F)+n\log(2nt)])$ for $\sum_{3\le m<t,\ m\ {\rm odd}}\sum_p v_p(h^-_m)\log p$. This uniform corollary keeps the factorial dependence on $m$. The published asymptotic itself fixes $m$. At $K=\mathbb Q(i),m=5$, $w_m=4$, $Q_m=2$, $|L|=5/2$, and $h^-_m=5$ (Table 4.1). The correcting prime is 2 and the surviving numerator prime is 5. The author's broader result states a dyadic hypothesis; the absolutely abelian case used here satisfies the exact formula. [Voight (2008), Propositions 1.3 and 2.2, equations (7)--(14)](https://jvoight.github.io/articles/higherrel-062618.pdf#page=4).

*Disposition.* G14 now has two indirect historical uses of the whole prime-accounting method. Neither special-value formula estimates the missing noncritical group on the original moving fields. The later 58-method register includes the subsequent G01 and G31 comparisons. The open mathematical operations, connections and endpoints retain their previous statuses.
