# Prime-power samples and logarithmic grids

**Sampling at primes that meet a splitting condition.** 
Let $M/\mathbb Q$ be any fixed finite Galois extension and $\mathcal C$ a nonempty conjugacy class. Fix an integer $k\ge1$. It suffices for (W2) that the required bound for the original $H$ be available at $p^k$ for all unramified primes of that class in arbitrarily late power windows. In this assertion $p^k$ is the *argument* of $H$; its defining sum still runs over all prime powers with their prescribed character weights.

Here are the quantitative requirements. Write $d=[M:\mathbb Q]$, and put $c(M)=d$ for $d\ge3$, $c(M)=8/3$ for $d=2$ and $c(M)=12/5$ for $d=1$. For any $0<\eta<1/c(M)$, Balog--Ono's short-interval Chebotarev theorem gives

$$
\#\{y<p\le y+y^{1-\eta}:\mathrm{Frob}_p\in\mathcal C\}
 \sim\frac{|\mathcal C|}{|\operatorname{Gal}(M/\mathbb Q)|}
               \frac{y^{1-\eta}}{\log y}.
$$

Take $y=x^{1/k}$. A prime from this interval gives $0<p^k-x\ll_k x^{1-\eta/k}$ by the mean value theorem. To use only the interior samples of $[Z,Z^\lambda]$, apply the result on the shorter window $[Z^{1+\epsilon},Z^{\lambda-\epsilon}]$ for $0<2\epsilon<\lambda-1$; it is again a power window and the nearest forward test is inside the original one. Thus (W2) applies with $\delta=\eta/k$. One may even discard $O(Y^{1-\sigma})$ primes from each comparable dyadic band of prime indices $p\asymp Y$, if $\sigma>0$ is fixed: choose $\eta<\min\{\sigma,1/c(M)\}$, and the discarded count in an intersecting pair of dyadic bands is little-oh of the displayed short-interval count. A residue class prime to a fixed modulus is the cyclotomic case. For instance in a quadratic field and with $k=4$, the choice $\eta=1/4$ gives $\delta=1/16$. The field $M$ used for selecting samples may depend on the fixed target; the cited theorem supplies no such uniform conclusion for an unrestricted sequence of growing composita. It places tests along the scale axis. Establishing that the original arithmetic and geometry deliver the height bound on those tests is a separate requirement. [Balog--Ono (2001), (1.4) and Theorem 2](https://uva.theopenscholar.com/files/ken-ono/files/062.pdf#page=3).

**A different test when the supremum of zero abscissae is attained.** 
Fix $a>1$ and an integer $k\ge1$. Assume that a nontrivial zero of the fixed family has real part equal to the supremum $B$ of all its zero abscissae, and $B>\theta$. Then there is a $c>0$ such that *each sufficiently late* interval $[Z,Z^\lambda]$, for any fixed $\lambda>1$, contains a point $x=a^{j^k}$, $j$ a positive integer, with $H(x)\ge c x^B$. Consequently cofinal upper bounds at this sparse grid exclude an attained rightmost zero to the right of $\theta$. The mesh (W2) in the preceding section covers the additional case of an unattained supremum. No attainment hypothesis is known from the definition of $B$.

For a proof let $m_\rho$ be the positive sum of weighted zero multiplicities, averaged with conjugate characters as in (W4), and put $b_\rho=m_\rho/[\rho(1-\rho)]$, counted once per distinct zero. The integrated explicit formula for the finite family gives

$$
H(x)=\sum_\rho b_\rho x^\rho+O_F(1+\log x),
               \qquad \sum_\rho |b_\rho|<\infty.                   \tag{W7}
$$

Mellin inversion of the uncentered ramp on $\Re s=2$ uses the absolutely integrable function

$$
-\frac{L'(s,\chi)}{L(s,\chi)}
                  \frac{x^s}{s(s-1)} .
$$

 Move to $\Re s=-1/2$ through heights tending to infinity that stay $\gg_F 1/\log T$ from the zero ordinates (take a sufficiently small constant and use the $O_F(\log T)$ local zero count). The standard partial fraction bound $O_F(\log^2 T)$ on the horizontals makes them tend to zero at fixed $x$. On the new vertical line the functional equation gives $O_F(\log(2+|t|))$ for the logarithmic derivative, so its integral is $O_F(x^{-1/2})$. The pole terms at $1$ are exactly the centerings in (W1), and the pole of order at most two at zero contributes $O_F(1+\log x)$. The residues at the nontrivial zeros have the sign in (W7). The count $N_F(T)\ll_F T\log(2T)$ ensures absolute summability. Equivalently, integrate the classical distributional explicit formula with $t^{-2}$.
{ [Platt--Ramaré, Lemmas 2.1--2.2](https://research-information.bris.ac.uk/ws/files/67056122/PsiTilde_12_2.pdf#page=10); [Davenport, Chs. 16--19](https://link.springer.com/book/10.1007/978-1-4757-5927-3).}

After dividing (W7) by $x^B$, dominated convergence removes all terms with $\Re\rho<B$ as $x\to\infty$, even if further zeros approach $B$. Write $S=\sum_{\Re\rho=B}\Re b_\rho>0$. Indeed $\Re[\rho(1-\rho)]=B(1-B)+(\Im\rho)^2>0$. The surviving series evaluated at time zero thus has positive real value. Retain finitely many of these terms with absolute tail $<S/8$. Whenever all the retained phases are sufficiently close to $1$, the real part of the full series exceeds $S/2$.

To find those phases on the grid, put $v=(e^{i\Im(\rho)\log a})_\rho$ for the retained terms, and $G$ for the closure of the subgroup generated by $v$ inside their finite-dimensional torus. Its identity component $G^0$ is a torus of finite index $m$; the powers of $v^m$ are dense in $G^0$. Raising to any positive integer power maps a torus onto itself. Thus $v^{m^k}$ also generates a dense subgroup of $G^0$. Each nontrivial continuous character of $G^0$ takes an irrational angle on this generator. Weyl's polynomial equidistribution theorem and its character criterion then yield equidistribution of $v^{(mj)^k}$ in $G^0$. This includes the trivial torus directly. A neighborhood of the identity with boundary of Haar measure zero therefore contains a positive asymptotic proportion of the phases. For $a^{(mj)^k}\in[Z,Z^\lambda]$, the limits for $j$ have ratio $\lambda^{1/k}>1$; subtracting the two counting asymptotics gives a return in every such late window. Inserting this into (W7) proves the assertion, for instance with $c=S/4$. There are only $O_{a,k,\lambda}((\log Z)^{1/k})$ points on this grid in a power window. The positivity at the identity and the possibility of sampling at that phase are both used. [Weyl's equidistribution theorem (1916)](https://doi.org/10.1007/BF01475864).
