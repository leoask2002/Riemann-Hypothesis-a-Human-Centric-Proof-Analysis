# Full depths outside a finite set of exceptional weights

The elementary class-group estimate treats many primes on a moving field. There is a complementary estimate at a *fixed* abelian field $E$ and a fixed odd prime $p$. It controls elements of arbitrary order at all but a bounded number of weights, whatever cutoff $W$ is chosen. The exceptional weights may change with $W$.

Put $F=E(\mu_p)$, let $F_\infty=E(\mu_{p^\infty})$, and fix a generator $\gamma$ of $\Gamma=\operatorname{Gal}(F_\infty/F)\simeq\mathbb Z_p$. Write $\kappa$ for the cyclotomic character and put $s=v_p(\kappa(\gamma)-1)$. Consider the Galois group $X$ of the maximal abelian pro-$p$ extension of $F_\infty$ unramified everywhere with all primes above $p$ split completely. It is a quotient of the ordinary unramified Iwasawa module. By Ferrero--Washington's theorem for the abelian number field $F$, the ordinary module has $\mu=0$ and is finitely generated over $\mathbb Z_p$ by the structure theorem for torsion Iwasawa modules. Hence $T=X_{\rm tors}$ is finite and $X/T$ is free of finite rank $\lambda$. This $\lambda$ refers to the split quotient. It may be smaller than the ordinary invariant.
[Ferrero--Washington (1979)](https://doi.org/10.2307/1971116);
[Kolster--Movahhedi (2000), pp. 37--39, cyclotomic description of wild kernels](https://www.numdam.org/item/AIF_2000__50_1_35_0/).

**Theorem 3.**  There exists $D_W\subseteq\{1,\ldots,W\}$, $|D_W|\le\lambda$, for which

$$
\sum_{\substack{1\le h\le W\\h\notin D_W}}\log|Z_{p,h}(E)|
 \ \le\ W\log|T|+\lambda W\left(s+\frac1{p-1}\right)\log p .           \tag{5}
$$

Thus the full-depth cost at the other weights grows at most linearly in $W$ for the fixed field and prime. The theorem does not give uniform $\lambda,T$ on moving fields or bound the exceptional terms.

*Proof.* Restriction from $E$ to $F$ injects the strict group since $[F:E]$ divides $p-1$. Over $F_\infty$ the coefficients $A_h$ are trivial. Inflation--restriction identifies strict classes over $F$ with $\operatorname{Hom}(X,A_h)^\Gamma$, using continuous maps. In detail $H^1(\Gamma,A_h)=A_h/(\kappa(\gamma)^{-h}-1)A_h=0$ because the scalar is nonzero and the module is divisible, and $H^2(\Gamma,A_h)=0$ by cohomological dimension one. The same $H^1$-vanishing at each $v\mid p$ uses the open local cyclotomic subgroup. Thus local triviality descends. Apply the global sequence with ramification restricted to $p$. This proves the asserted identification and fixes the sign of the twist.

Set $u_h=\kappa(\gamma)^{-h}$. The strict group over $F$ is dual to $X/(\gamma-u_h)X$. This quotient is finite by the even $K$-group comparison, so $\det(\gamma-u_h\mid X/T)\ne0$. Its log order is bounded by

$$
\log|T|+\log p \sum_{i=1}^{\lambda}v_p(u_h-\alpha_i),
$$

where the $\alpha_i$ are the eigenvalues of $\gamma$ on $(X/T)\otimes\overline{\mathbb Q}_p$, counted with multiplicity. Indeed Smith normal form gives the valuation of the determinant on the free quotient and the remaining kernel is a quotient of $T$. Each $\alpha_i$ is an algebraic $p$-adic unit, and every displayed valuation is nonnegative. For each $\alpha_i$ select $k_i$ maximizing $v_p(u_k-\alpha_i)$ among $1\le k\le W$; take $D_W$ to be the set of selected indices. For $h\ne k_i$, the ultrametric inequality gives

$$
v_p(u_h-\alpha_i)\le v_p(u_h-u_{k_i})=s+v_p(h-k_i).
$$

The identity follows by the binomial theorem for odd $p$ and $\kappa(\gamma)\in1+p\mathbb Z_p$, first for an exponent prime to $p$ and then for each multiplication by $p$. Sum over $h\ne k_i$. The extra sum is $v_p((k_i-1)!(W-k_i)!)\le(W-1)/(p-1)$ by counting multiples of $p^a$ at each $a$. Removing the other indices of $D_W$ can only reduce the bound. Summation over eigenvalues proves (5). *Q.E.D.*

**Why an exceptional term matters.**  Even rank one prevents a uniform bound based on rank and separation alone. On $X=\mathbb Z_p$, let $\gamma$ act by $u_k(1+p^N)$ at one chosen weight $k$, with $N>s+\log_p W$. This defines a continuous procyclic action, and its coinvariant quotient at $k$ has order $p^N$; for each $h\ne k$ in the interval the valuation is exactly $s+v_p(h-k)$. This is an algebraic example, with no assertion that the action occurs in a number field. It explains why dropping the exceptional weights would change the arithmetic problem even if the bound (5) held uniformly. Across a fixed finite set of primes the union of the exceptional weight sets has size at most the sum of their $\lambda$'s and the remaining costs add. The common-window budget still charges all weights and primes.

**Corollary 4 (all the weights for finitely many fixed inputs).** 
Prescribe finitely many pairs $(E,p)$ with $E$ totally imaginary abelian and $p$ odd. For every fixed $0<\varepsilon<1/52$ and every sufficiently large $Y$, there is $Z\in[Y,Y^C]$, with $C$ depending only on these pairs and $\varepsilon$, such that uniformly for $Z\le x\le Z^2$,

$$
\sum_{(E,p)}\sum_{1\le h\le x^{401}}\log|Z_{p,h}(E)|
       =o\bigl(\exp(x^\varepsilon/2)/x^2\bigr) \quad(Y\longrightarrow\infty).   \tag{6}
$$

This includes every coefficient depth and every weight for the designated inputs. The estimate applies to their restriction images on any larger page field. It gives a common interval for this finite list.

*Proof.* Put $R=\sum_{(E,p)}\lambda(E,p)$, $\eta=\varepsilon/4$, and choose a fixed $D>802/\eta$. For $0\le i\le R$ put $X_i=Y^{D^i}$. Apply (5) separately to the pairs, with the same ultimate integer cutoff $W_*=\lfloor X_R^{802}\rfloor$, and form the union of their exceptional indices. There are at most $R$ of them. The $R+1$ intervals $(X_i^\eta,X_i^{802}]$ are disjoint. Choose one that contains none, and put $Z=X_i$, $C=D^R$. For $Z\le x\le Z^2$, every exceptional index that occurs in the desired sum is at most $Z^\eta$. All other terms cost $O_{(E,p)}(W_*)$ in total, by (5); $W_*\le x^{802D^R}$ is polynomial for this fixed input list.

For the small exceptional indices use the integral cell estimate in the preceding torsion appendix, Theorem (2), on each fixed $E$. In its notation the degree and discriminant are fixed, and it gives $\log(2+\log|K_{2h}(\mathcal O_E)|)\ll_E(h+1)^2\log(2h+2)$. Strict localization and integral comparison give $|Z_{p,h}(E)|\le |K_{2h}(\mathcal O_E)|$. The omitted terms therefore cost at most a fixed multiple of $\exp(O(Z^{2\eta}\log Z))$, which is $o(\exp(x^\varepsilon/2)/x^2)$. The polynomial term has the same property. The order of a restriction image is at most the order of its source. *Q.E.D.*

For one fixed field this also yields a sequence of windows covering every prime up through some cutoff tending to infinity, by applying (6) successively to the first $k$ odd primes and taking successive starting thresholds sufficiently large. This diagonal argument supplies no growth rate for the cutoff relative to $x$. The constants $R,C$, the field degrees and the discriminants in the small-weight estimate matter when a coefficient prime or field is allowed to move. Nor does a cofinal family of windows from (6) necessarily intersect a separately prescribed cofinal family.
