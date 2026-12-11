# One extra prime for every character of the actual host

Let $K=\mathbb Q(\sqrt{-p_K})$ be the source comparison field, $N$ the actual tame level, $p_K\nmid N$, and $t\ge2$ a weight cutoff. The character $\lambda$ may have any conductor dividing $N$, including powers of two and the moving quadratic factors. Take a finite set $S$ of primes $\ell\ge5$ prime to $Np_K$. We consider the source slots with $\ell\nmid\operatorname{ord}\lambda$, $1\le h<t$, $\lambda(-1)=(-1)^h$, and $\ell-1\nmid2h$, subject to the source's additional admission conditions. Write $V_{\ell,h,\lambda}$ for the normalized rational strict length. Give each $\ell\in S$ a positive integer $b_\ell$. There is a single new prime $r$ with

$$
\log r\ll\log(2Np_K)+\sum_{\ell\in S}b_\ell\log\ell                    \tag{1}
$$

such that, over the *same* $K$ at level $Nr$, every separating mark for every one of these slots has type-II trace capacity at least

$$
C_\ell=(\ell+1)(\ell^{b_\ell}-1)/(\ell-1).                            \tag{2}
$$

Capacity means the right side of the source inequality $V\le 2\sum_R v_\ell(\operatorname{tr}R-t_\sigma)$, with pairwise nonisomorphic witnesses. The length at $Nr$ equals its actual value at $N$. In particular this gives the entire inequality at the comparison level whenever the actual length is at most $C_\ell$.

*Proof.* Apply Linnik's least-prime theorem to $1\bmod m$, $m=\operatorname{lcm}(N,p_K,\prod_{\ell\in S}\ell^{b_\ell})$. We get $r\le C m^L$ for absolute constants. Since $m\ge p_K$, $r>m$. Thus $r$ is new, splits in $K$, and every character of conductor dividing $N$ has value one at $r$. For the seed let $\delta=\delta_{-p_K}$, use the primitive character inducing $\eta=\delta\lambda^2$, and put $f_0=p_K\operatorname{cond}(\lambda^2)$. It is odd as a character, even when its conductor is even. The seed's residue weight $k=1+(2h\bmod(\ell-1))$ lies in $[3,\ell-2]$. For each $1\le i\le b_\ell$, choose $\theta$ of conductor $r$ and order $\ell^i$. Removing the multiples of $r$ from the Bernoulli sum gives

$$
B_{k,\eta\theta}\equiv(1-\eta(r)r^{k-1})B_{k,\eta}\equiv0
       \pmod{\mathfrak m}.
$$

The primitive constant-term calculation for $E_k(1,\eta\theta)$, exact-character lifting on the modular curve of level $f_0r$, and ordinary weight raising give the cuspidal characteristic-zero form of weight $2h+1$. These arguments require $f_0r$ to be prime to $\ell$; prime powers in $f_0$ are allowed since the cusp-width quotient divides $f_0r$. Center the dual representation by $\lambda\kappa_\ell^h$ and keep the middle line trivial over $K$. At ramified seed primes the primitive central character and the system have the same conductor exponent. Its two inertial characters, after any further scalar twist of the corner by a power of a primitive $\ell^{b_\ell}$-character at $r$, factor through $\mu_{Nrp_K}$. The ordinary flag and quadratic restriction hypotheses follow from the type-II construction in the preceding chapter. In particular no step requires that the conductor of $\lambda$ be fixed across different host levels.
[Xylouris, least prime in a progression](https://arxiv.org/abs/0906.2749);
[Billerey--Menares, Eisenstein constant terms](https://arxiv.org/pdf/1604.01173#page=6);
Exact-character lifting, admission and the orbit norm, with the full source.

At $r$, changing the order of the seed and twisting the corner realizes every unordered distinct pair in $\mathbb Z/\ell^{b_\ell}$ as its inertia exponents. Coefficient conjugation over the unramified value field of $\lambda$ acts by multiplication by units. At reduced level $\ell^j$ there are $\ell^{j-1}(\ell+1)$ primitive ordered pairs modulo units. The diagonal contributes one class; the swap fixes precisely the diagonal and the antidiagonal. Thus unordered distinct pairs give $\ell^{j-1}(\ell+1)/2$ classes. Each class has the target residual trace on $G_K$ and supplies a full conjugacy orbit; its nonzero trace-difference norm at a separating mark contributes at least one valuation unit. Doubling and summing $1\le j\le b_\ell$ gives (2). Finally, inflating $\lambda$ from $N$ to $Nr$ preserves the rational character. At $r\ne\ell$ the added local condition on the unramified class is automatic: $r^{-h}\lambda(r)^{-1}-1\ne0$ acts surjectively on the divisible coefficient line. This proves the length assertion. *Q.E.D.*
[Original prime-to-order length comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/VLe.lean#L9-L12).

**Price and logical scope.** 
Write $U=\log(2Ntp_K)$. Taking every eligible $\ell\le U$, for any fixed $B>0$ one can cover *all* slots with $V_{\ell,h,\lambda}\le U^B$ on a single comparison level polynomial in $Ntp_K$. Take $b_\ell=\max(1,\lceil B\log U/\log\ell\rceil)$. Then $\sum b_\ell\log\ell\le \sum_{\ell\le U}\log\ell+B\pi(U)\log U\ll_B U$ by the elementary Chebyshev bounds. The fixed-field trace-product theorem gives a polynomially bounded *logarithm* of a nonzero trace integer at this level. At a good Frobenius away from $\ell$ this integer can pay precisely these original lengths. The argument uses two good probes to avoid a probe equal to $\ell$. Using one prime $r_\ell$ per coefficient prime instead covers every $\ell\le (Ntp_K)^A$ and every $V_{\ell,h,\lambda}\le (Ntp_K)^B$ with a polynomial collection of polynomial comparison levels. Here $\log r_\ell\ll_{A,B} U$, and the product of the corresponding trace integers still has polynomial logarithm. Such a truncated scalar sum also has an elementary cardinality bound. The additional content is the construction of actual trace witnesses for each original numerical term.

For arbitrary finite data one can choose $b_\ell$ using the maximum actual length at $\ell$. This is a finite existence result. For a bound independent of the unknown individual lengths let $L_\lambda$ be the field cut out by $\lambda$, replace it by $F_\lambda=L_\lambda(i)$, and put $s=[F_\lambda:\mathbb Q]$. Restriction and the integral comparison give $V\le\log_\ell|K_{2h}(\mathcal O_{F_\lambda})|$. The previously proved integral cell bound, together with $\log|\operatorname{disc}F_\lambda|\le s\log(4N)$, gives

$$
\log(2+V)\ll s(h+1)^2\log(2Ns(h+1)).
$$

Consequently per prime (1) gives an explicit bound on $\log r_\ell$ polynomial in $N,t$ and $\log\ell$, even for those unrestricted lengths. This bounds the logarithm of the new prime; the trace count itself contains a positive power of the new prime. Restoring the required scalar budget still calls for quantitative length or support control outside the proved ranges.

The new systems genuinely use $r$. Their two corner inertia characters there are distinct. At the original level all admitted systems must be unramified at $r$, and multiplying the corner by another scalar preserves its nontrivial ratio of inertial characters. Thus this construction by itself cannot prove the every-mark assertion at level $N$. The comparison field, the source field for the cohomology, the auxiliary analytic pair and the length have all been kept fixed. Only the level of the witnesses changed. For an entire scale interval with fixed $q,d$, take $N_*$ to be the least common multiple of its occurring levels. Their varying parts are powers of two, so $N_*$ is their largest level, and the same $r$ works for each original level in the interval. The case of auxiliary $\ell$-power diamond characters has a historical parallel in Taylor--Wiles patching; its hypotheses there include an irreducible residual representation. The congruence and weight arguments above supply the new inference for a reducible residual trace.
[Taylor--Wiles (1995), auxiliary levels and their diamond groups](https://virtualmath1.stanford.edu/~rltaylor/hecke.pdf).
