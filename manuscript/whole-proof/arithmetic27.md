# G14 and J14 · One signed Bernoulli lattice for every prime

**What is obtained.** The bound called [StickBound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ZeroMemUnrHom.lean#L91-L95) follows for all the specified fields from the elementary calculation below and the classical inputs listed here. This discharges the prime-dividing-degree branch of the minus estimate. It also bounds the exponent of every minus group by **one integer for the field and weight**, with a single factor of two allowed at two. There is a further consequence for the full dyadic cost. None requires a procyclicity assumption. An exponent estimate alone does not control total lengths at large primes. Section 6 combines it with a later residual argument to reduce the joint window cost to $120(Nt)^3\log^2(Nt)$, conditional on the indicated later lemmas.

**Scope.** This is a mathematical derivation outside Lean. Use ordinary continuous cohomology, Kummer theory, the unit theorem, Minkowski's ideal bound, discriminants in towers, the Hilbert class field theorem with Artin reciprocity and Chebotarev, and the Dirichlet functional equation. We prove the required class group annihilation. No higher Stickelberger theorem, main conjecture, primewise projectors on a group of order divisible by the coefficient prime, or estimate on an unspecified regulator is assumed.

## 1. The exact input and the assertion

Let $E$ be any CM field embedded in $\mathbb Q(\mu_N)$, $G=\mathrm{Gal}(E/\mathbb Q)$, $n=|G|$, $c$ complex conjugation. Necessarily $N\ge3$. Write $\sigma_b$ for the image in $G$ of the power-$b$ automorphism. Take $h\ge1$, $k=h+1$, $\epsilon=(-1)^k$. For each prime $p$ let
$$
 A=\mathbb Q_p/\mathbb Z_p(-h),\quad
 H=\ker\left(H^1(G_{E,S},A)\longrightarrow\bigoplus_{v\mid p}H^1(E_v,A)\right),
 \qquad S_{p,h}=\ker(c-\epsilon\mid H).
$$
Here $S$ consists of the places above $p$. These are the [actual twist and local kernel](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GaloisCohomology/Statement.lean#L54-L78) and [minus eigenspace](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L64-L76). For a lift of $g\in G$, the [inverse conjugation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PartsConj.lean#L30-L40) and [twist scalar](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PartsConj.lean#L143-L157) give an [action](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PartsConj.lean#L224-L260) taking a cocycle $f$ to $u\mapsto\chi_p(g)^{-h} f(g^{-1}ug)$, where $\chi_p$ is the cyclotomic character of the lift. Inflation to the absolute group is injective since the coefficients already factor through the quotient. All arguments work for any of the allowed local choices.

Use the signed group ring and its rational element
$$
 \Lambda=\mathbb Z[G]/(c-\epsilon),\qquad
 \Theta=\sum_{b\in(\mathbb Z/N)^\times}
 \frac{N^{k-1}}{k} B_k(b/N)[\sigma_b]\quad\text{in }\mathbb Q\otimes\Lambda ,
$$
with least positive representatives and $B_1(X)=X-1/2$. There is one basis element per conjugation pair $g,cg$. Define
$$
 w=\prod_p |H^0(E,\mathbb Q_p/\mathbb Z_p(k))|.
$$
In §3 we show finiteness and construct a cyclic additive quotient of $\Lambda$ of order $w$ with kernel $I$. Then $J=\Theta I\subset\Lambda$ is an integral ideal of finite index. Write
$$
 D=[\Lambda:J]=w\,|\det(\Theta\mid\mathbb Q\otimes\Lambda)|,
 \qquad Q=\exp(\Lambda/J)\mid D .
$$
We will prove
$$
 2J S_{p,h}=0,\qquad 2Q S_{p,h}=0,\qquad
 \log(2D)\le 8nk\log(kN). \tag{1}
$$
At odd primes the factor two is a unit. The contribution of $w$ to the index occurs just once, even if $p\mid n$. The proof revisits [the finite annihilator](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ClKill.lean#L17-L55), [its restriction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ResKill.lean#L51-L66) and [the descent step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ZKill.lean#L10-L31). The released [killPow](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/KillPow.lean#L31-L65) absorbs a totient factor with an auxiliary integer depending on $p$. Here we retain the action of conjugation during descent and use the whole smoothing ideal.

## 2. Restriction, annihilation and descent

**Finite calculation.** Let $M=Np^m$, $L=\mathbb Q(\mu_M)$, and $a>1$ be odd and coprime to $Np$. For each unit $b$ modulo $M$ let $y$ represent $a^{-1}b$, $j_b=(ay-b)/M$ and $e_b=(a-1)/2-j_b$. Denote the power automorphisms on $L$ by $s_b$. We claim that
$$
 \sum_b e_b s_b^{-1}\quad\text{annihilates }\mathrm{Cl}(L). \tag{2}
$$
Every ideal class is represented by a prime $\mathfrak r$ above a rational prime $r\equiv1\pmod M$, avoiding the ramified primes. Indeed the Hilbert class field of $L$ is Galois over $\mathbb Q$ by uniqueness. Apply Chebotarev to a class field automorphism over $L$ and choose a prime having that particular Frobenius.

Pick the character $\chi$ of $\mathbb F_r^\times$ in $\mu_M$ which reduces modulo $\mathfrak r$ to $x\mapsto x^{-(r-1)/M}$. Put $T=\sum_{x=1}^{r-1}\chi(x)\zeta_r^x$ and extend $s_b$ by fixing $\zeta_r$. Above $\mathfrak r$, $\pi=\zeta_r-1$ is a uniformizer with $v_\pi(r)=r-1$. In $s_bT$ the coefficient of $\pi^i$ reduces to
$$
 \sum_{x=1}^{r-1}x^{-d_b}\binom{x}{i},\qquad d_b=b(r-1)/M .
$$
This vanishes for $i<d_b$ and equals $-1/d_b!$ for $i=d_b$, by summing powers in $\mathbb F_r$. The vanishing coefficients have valuation at least $r-1>d_b$. Thus $v_\pi(s_bT)=d_b$. Also $T\overline T=r$, by changing $x$ to $ty$ in the double sum and using the nontrivial character sum. Only primes above $r$ can occur.

The quotient $(s_{a^{-1}}T)^a/T$ lies in $L$ since changing $\zeta_r$ to $\zeta_r^u$ multiplies numerator and denominator by $\chi(u)^{-1}$. Its valuation at $s_b^{-1}\mathfrak r$ is $(ad_y-d_b)/(r-1)=j_b$. This gives the assertion for the $j_b$. The sum of all conjugates of $\mathfrak r$ is principal in additive ideal notation, giving (2).

**Why the twist has exponent $k-1$.** Represent $x\in S_{p,h}$ by a continuous cocycle $f$. Its finite image is killed by a power of $p$. At each chosen decomposition group above $p$ choose a cobounding coefficient. For all sufficiently large $m$, $p^m$ kills the image and those finitely many coefficients. Restriction to the absolute group of $L$ is then an additive homomorphism. It is unramified away from $p$ by inflation and zero above $p$ by the chosen coboundaries. At conjugate places the conjugation formula adds a coboundary with coefficient from the image of $f$, which also vanishes on this subgroup. Consequently the homomorphism factors through $\mathrm{Cl}(L)$ by Artin reciprocity.

Write $F_\infty=\mathbb Q(\mu_N,\mu_{p^\infty})$. On the absolute group of $F_\infty$ the restricted class is an actual homomorphism independent of its representative. For $u$ there, the image of $s_b^{-1}u s_b$ by the class field quotient at $L$ is $s_b^{-1}$ acting on the image of $u$, using any lift of $s_b$. The lift acts on the coefficient by $b^{-h}$ at the chosen precision. Thus (2) says
$$
 \left(\sum_b b^{k-1}e_b[\sigma_b]\right)x
 \quad\text{restricts to zero over }F_\infty. \tag{3}
$$

**A small restriction kernel.** An inflated class with zero restriction comes from $H^1(\mathrm{Gal}(F_\infty/E),A)$ by inflation–restriction. Choose actual complex conjugation as an absolute lift of $c$. Its action on that quotient group is trivial by abelianity over $\mathbb Q$. Its action on the coefficient is $(-1)^h$, so it acts on this kernel by $(-1)^h$. But (3) lies in the $(-1)^{h+1}$ eigenspace since all $\sigma_b$ commute with $c$. Thus twice (3) vanishes in absolute cohomology over $E$, and therefore in the original group by injectivity of inflation. This argument includes $p=2$ and does not divide by two.

**Remove the varying level.** Set $f_k(M,b)=M^{k-1}B_k(b/M)/k$. For fixed $p,k,a$,
$$
 f_k(M,b)-a^k f_k(M,y)\equiv b^{k-1}e_b
 \pmod{p^{v_p(M)-v_p(2k(k+1)!)}}. \tag{4}
$$
Here the modulus denotes a fractional ideal in $\mathbb Q_p$. Indeed the leading difference $(b^k-(ay)^k)/(Mk)$ gives $-j_b b^{k-1}$, and the next term $-(b^{k-1}-a(ay)^{k-1})/2$ gives $(a-1)b^{k-1}/2$, up to the stated error. The remaining terms carry $M$. The Bernoulli recurrence gives $(i+1)!B_i\in\mathbb Z$ by induction. This uniform precision is unaffected by summing any finite number of terms.

Project onto $G$. The sum of the left side of (4) against $[\sigma_b]$ is exactly
$$
 (1-a^k[\sigma_a])\,U_p\,\Theta,\qquad
 U_p=\begin{cases}
 1 & p\mid N,\\
 1-p^{k-1}[\sigma_p] & p\nmid N .
 \end{cases}
$$
The Bernoulli multiplication formula sums over each fibre before excluding multiples of $p$. When $p\nmid N$, these excluded terms come from modulus $M/p$ with factor $p^{k-1}[\sigma_p]$. Since $k\ge2$, $U_p$ is a unit in $\Lambda_p=\mathbb Z_p\otimes\Lambda$. Letting $m$ increase proves that $(1-a^k[\sigma_a])\Theta$ is integral at $p$ and annihilates $2x$. Indeed the approximants are integral and $x$ is killed by a fixed power of $p$, so the actions eventually agree exactly.

## 3. The index and the loss from smoothing

Let $I_p$ be the ideal of $\Lambda_p$ generated by all $1-a^k[\sigma_a]$ above. Put
$$
 d_p=\min_{a>1,\ (a,2Np)=1,\ \sigma_a=1} v_p(1-a^k).
$$
The cyclotomic image of the absolute group of $E$ in $\mathbb Z_p^\times$ is the closure of those $a$. This follows at every finite level by lifting units modulo $\operatorname{lcm}(N,p^m)$ and imposing oddness. Hence $|H^0(E,\mathbb Q_p/\mathbb Z_p(k))|=p^{d_p}$.

For odd $p\nmid N$, choose $a\equiv1\bmod 2N$ primitive modulo $p^2$. Then $d_p=0$ unless $p-1\mid k$, in which case $d_p\le1+v_p(k)$. For odd $p\mid N$ take $a=1+2N$ to get $d_p\le v_p(N)+v_p(k)$. For two take $a=1+4N$, giving $d_2\le2+v_2(N)+v_2(k)$. These upper bounds follow by lifting powers of a principal unit. In particular
$$
 w=\prod_p p^{d_p}\mid 4Nk(k+1)! .
$$

The map $[\sigma_a]\mapsto a^{-k}\bmod p^{d_p}$ gives a ring map onto $\mathbb Z_p/p^{d_p}$. The value is independent of the lift by the kernel condition, and $c$ maps to $(-1)^k$ by the lift $-1$. It vanishes on $I_p$. Conversely $p^{d_p}\in I_p$, and each group element becomes a scalar in the quotient because it has such a lift prime to $2Np$. Thus this map has kernel exactly $I_p$, also when $d_p=0$. Taking all these evaluations on $\Lambda$ defines $I$ by their joint kernel. Scalars give simultaneous surjectivity by the Chinese remainder theorem. This proves $[\Lambda:I]=w$ and $\mathbb Z_p\otimes I=I_p$. By (4), $J=\Theta I$ is integral at all primes, hence over $\mathbb Z$, and $2J$ acts by zero as claimed.

To see nonsingularity work over $\mathbb C$ only. Each character $\psi$ of $G$ with $\psi(c)=\epsilon$ evaluates $\Theta$ to $-L_N(1-k,\psi)$ by the Hurwitz zeta evaluation at negative integers. The primitive value is nonzero by its functional equation, matching parity and absolute convergence of the Euler product at $k>1$. Removed factors $1-\psi^*(q)q^{k-1}$ at primes of $N$ outside the primitive conductor are nonzero. Therefore $D$ has the claimed determinant formula. There is no diagonalization over $\mathbb Z_p$ here. The exponent $Q$ is the largest Smith factor of the lattice inclusion $J\subset\Lambda$, so $Q\cdot1\in J$.

The Bernoulli Fourier expansion gives $|B_k(x)|\le 4k!$ for $0\le x\le1$, $k\ge2$. Hence each complex eigenvalue has modulus at most $4(k-1)!N^k$. With $n/2$ eigenvalues this gives
$$
 2D\le 8Nk(k+1)!\,[4(k-1)!N^k]^{n/2}\le (kN)^{8nk}.
$$
Here $k+1\le kN$ and $n\ge2$. This proves (1).

## 4. From an exponent to the original length

Put $E'=E(\mu_p)$ and $d=[E':\mathbb Q]\le n(p-1)$. Every $p$-torsion class of $H$ lifts to $H^1(G_{E,S},A[p])$ by the coefficient sequence. Restriction of the latter to $E'$ is injective by prime-to-$p$ degree, and there the coefficients identify with $\mu_p$. Kummer classes unramified outside $p$ have valuations divisible by $p$ there. Their dimension is at most $2d+\log h_{E'}/\log p$, using the $S$-units and $p$-torsion of the $S$-class group. This also bounds $\dim H[p]$. Minkowski gives an ideal of norm at most $2^d\sqrt{|\Delta_{E'}|}$ in every class. Summing inverse squared norms gives $h_{E'}\le8^d|\Delta_{E'}|$ since $\zeta_{E'}(2)\le\zeta(2)^d<2^d$. The cyclotomic overfield of modulus $Np$ has root discriminant at most $Np$ by the cyclotomic discriminant formula. The tower discriminant identity gives $|\Delta_{E'}|\le(Np)^d$. Thus
$$
 g_p=n(p-1)(3+\log(8N)/\log p)\ge \dim_{\mathbb F_p}H[p].
$$
Filtering by $p$-power kernels, each successive quotient of $S_{p,h}$ embeds into $H[p]$ by a power of $p$. Consequently
$$
 \ell S_{p,h}\le g_p v_p(2Q),\qquad
 \ell S_{p,h}\log p\le 8g_p nk\log(kN). \tag{5}
$$
This proves finiteness. Since $3+\log(8N)/\log p\le 12\log(hpN)$ and $k\le hp$, the constant $96$ suffices in StickBound, also for two. This derivation replaces the three inputs of [stick_of](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ThmBcOfPsiBound.lean#L15-L36).

**Joint use.** At a fixed weight the product of the actual exponents over all primes divides $2Q$. For $t\ge2$ and a finite nonempty set $P$ of primes, use (1) and (5) before summing weights to obtain
$$
 \sum_{p\in P}\log p\sum_{1\le h<t}\ell S_{p,h}
 \le 8 n t^2\log(tN)\max_{p\in P}g_p .
$$
Take $N=\mathrm{condF}(E)$, as at [the finiteness call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ThmBcOfPsiBound.lean#L147-L175). For odd $p\mid n$ the original host degree lemma there gives $p\mid M.\mathrm{deg}$. The individual estimate suffices at [the sum call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ThmBcOfPsiBound.lean#L221-L235) with exactly the [released budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L69-L71), since $\sum_{h<t}(h+1)\le t^2$ for $h\ge1$. The joint estimate additionally permits paying for the largest generator bound once across the exceptional set. For the remaining odd primes [the other branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ThmBcOfPsiBound.lean#L291-L295) still needs the aggregate [PrimeBound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ZeroMemUnrHom.lean#L97-L111). Retain that input to get [ThmBcFree](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L59-L67), consumed in [HVCore](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/HVCore.lean#L18-L22) and [vwin_of_counts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/JointWinOfCounts.lean#L30-L33).

**Dyadic contribution.** For $p=2$ the map $c-(-1)^h$ embeds $H/H^+$ in $S_{2,h}$, where $H^+=\ker(c-(-1)^h)$. Thus in [the full dyadic test](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L107-L118) it suffices to prove the plus estimate with an additional allowance $8ng_2t^2\log(tN)/\log2$ for passage to the whole group. This is an additive bound. For example on $\mathbb Z/4$ with $c=1$ the two kernels intersect in a subgroup of order two. At the [actual scale](field-twenty-three.md), $n$ is bounded in terms of the fixed character and a power of $x$, $t=\lfloor x^{401}\rfloor$ and $\log(tN)\le2x^{\varepsilon/4}$. The allowance is polynomial in $x$, hence negligible against $\exp(x^{4\varepsilon/5})$. To retain that precise dyadic threshold one must reserve the allowance first. The tower estimate for the remaining sign is still required.

**What remains at large odd primes.** For the final window alone one can take all primes through $\exp(x^{\varepsilon/4})$ in the joint bound for a cost $o(\exp(x^{4\varepsilon/5}))$. Beyond that, only odd primes dividing the computable $Q$ at one of the weights need be tested for the minus contribution. Even a single such prime may be as large as the exponential of a polynomial in $x$ under (1), and $g_p$ still contains $p-1$. For an arbitrary direct sum of $r$ copies of a nonzero finite module, exponent stays fixed while length multiplies by $r$. This explains the limitation of the exponent test. The prime-to-degree character estimate and the independent plus, tower and Lemma K inputs have not been derived by this argument.

## 5. Exact finite checks

[The program](arithmetic27.py) verifies 138 split-prime Gauss expansions and 3,900 Bernoulli comparisons. Replacing $b^{k-1}$ by $b^k$ fails 1,844 of the congruences at the guaranteed precision. It forms 73 rational multiplication matrices using one representative per sign pair. For each field and weight it computes the valuation minima by testing lifts. For odd $p$ the test modulus has one extra $p$-digit beyond the level of $N$, or two digits when $p\nmid N$. At two it also includes modulus eight. These suffice since the principal-unit choices above attain the cutoff and smaller values are detected at that precision by the binomial expansion. For $p$ odd and $p\nmid N$, imposing oddness on representatives is possible without changing their residue in the test.

In a basis $1,b_2,\ldots,b_{n/2}$ of $\Lambda$, with scalar residues $r_i$ of $b_i$ modulo $w$, an integral basis of $I$ is $w\cdot1$ and $b_i-r_i\cdot1$. The program multiplies this basis by $\Theta$, checks integrality and index and computes the exponent from the least common denominator of the inverse. In 63 examples $Q<D$. For $E=\mathbb Q(\mu_7)$ and $k=2$, $(w,D,Q)=(168,48,12)$. At $k=3$ it gives $(14,128,32)$. Further examples combine the real cubic quotient at 7 with the quadratic characters at 11 and 19. They test the algebra in degree twelve, including a prime dividing the group order, without asserting the scale conditions of an actual host. These finite tests do not compute the Selmer groups or certify a historical source.

## 6. A later application with only residual detection

**Separate conditional result.** Keep the release fields, strict local conditions and weights. Use the indicated cyclotomic lemmas from the 25 November 2026 Sernau version, [written with Claude](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/README.md#L8-L17) after the 20 November release. The following calculation replaces the $u^{43}$ bound of [the previous transfer](odd-transfer.md) by $120u^3\log^2 u\le u^7$ with $u=Nt$, $t\ge2$. It uses only mod-$p$ cocycles on the side to be bounded. The auxiliary Kolyvagin system still needs higher precision. This is a mathematical deduction from the stated inputs, without a fresh Lean verification. It earns no historical witness credit.

**Reduction to characters.** Let $1\le h<t$, $y=N+t+3$ and $p>y$. Take $O$ the integers of a finite unramified extension of $\mathbb Q_p$ containing the roots of unity of order $\varphi(N)$, and $\kappa=O/p$. Such an extension exists since $p>\varphi(N)$. We may now use integral character projectors since $p\nmid n$. Write $S_\psi$ for a component of $O\otimes_{\mathbb Z_p} S_{p,h}$ with $\psi(c)=\epsilon$, and also read $\psi$ as a Dirichlet character modulo $N$ by $b\mapsto\psi(\sigma_b)$. Since $p>k+1$ and $p\nmid N$, §3 gives $I_p=\Lambda_p$. Consequently
$$
 d_\psi=v_p(\Theta_\psi)\ge0,\qquad p^{d_\psi}S_\psi=0,\qquad
 \sum_{\psi(c)=\epsilon}d_\psi=v_p(D)
$$
where $\Theta_\psi$ is the eigenvalue of $\Theta$, and $v_p(p)=1$. In particular these are nonnegative integers.

**Injecting the residual group.** We need only one direction of [the cocycle comparison](odd-transfer.md). Choose the later absolute conjugation $c_0$. In the inflated class of a minus element, $J_0 f(g)=f(c_0 g c_0)$ is the negative of $f$ modulo coboundaries, by the twist and sign. Every coboundary is fixed by $J_0$. Thus $(f-J_0 f)/2$ is the unique odd representative and is pointwise killed by $p$ if the class is. The resulting injection of $S_{p,h}[p]$ into $H^1(G_E,\mathbb F_p(-h))$ respects $G$. Indeed the lift-induced representative of an odd cocycle need not itself be odd. Its difference from its odd projection is a divisible-coefficient coboundary killed by $p$. Here $A^{G_E}=0$ because $p\nmid N$ and $0<h<p-1$, so the cobounding coefficient is already killed by $p$.

Extend to $\kappa$ and restrict to the $\psi$ eigenspace. Twisting by $\psi^{-1}$ makes the classes invariant for $G$, with coefficients $\kappa(-h)\psi^{-1}$. Inflation–restriction for $G_E\subset G_{\mathbb Q}$ extends them uniquely in cohomology since $p\nmid n$. The value of this twisted character at $c_0$ is $-1$, so each class has a unique cocycle representative zero at $c_0$ by the unit $-2$. Its restriction to $G_E$ is odd by the cocycle identity, hence equals the original odd representative. That representative is zero on inertia away from $p$ and on the local cyclotomic kernel above $p$, by the strict kernel in divisible coefficients and its invariance under change of place. On intersecting these sets with $G_{\mathbb Q(\mu_N)}\subseteq G_E$ one obtains the required [local conditions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SelmerModules.lean#L174-L177). This gives a $\kappa$-linear injection
$$
 S_\psi[p]\hookrightarrow \mathrm{component}(p,h,\psi,1)
$$
for the later [definition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GaloisRep/Main/SelmerModules.lean#L243-L257). Here kernel formation commutes with flat extension to $O$, and cohomology with finite field extension follows by choosing a basis.

**Where the later argument is used.** Set $m=d_\psi+1$. In place of the common integer $X$ in [the detector proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds.lean#L1104-L1164), we use the following implication for this $m$. If every list of $m$ Galois elements misses a nonzero cocycle in the residual component, then, with $M=Np^m$,
$$
 F=\sum_{b\in(\mathbb Z/M)^\times}
 \left(\left\lfloor ab/M\right\rfloor-
       \left\lfloor a(1-b/M)\right\rfloor\right)b^h\psi(b)
 \equiv0\pmod{p^m O}. \tag{6}
$$
Choose $a>1$ odd, $a\equiv1\bmod N$, primitive modulo $p$ by the Chinese remainder theorem. The conditions are $m>0$, $p>N+h+3$, $h>0$, odd $\chi_p^h\psi$, and $2,\varphi(Np),a,a^h-1,a^{h+1}-1$ units at $p$. All hold. Here is the dependency check for (6).

1. The [choice of auxiliary primes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds.lean#L1114-L1141) works with the above $a$ and arbitrary positive $m$. It selects $\gamma$ with $(\chi_p^{h+1}\psi)(\gamma)=a^{h+1}$, a detecting set of split primes and one additional split prime with the required tightness property.
2. Use the later [derivative cocycles](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/DerivativeCocycles.lean#L960-L986) modulo $p^m$. The [descent lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds.lean#L1029-L1051) at $i=0$ and the empty set gives vanishing on inertia at the additional prime. The [evaluation implication](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds.lean#L1142-L1157) now gives (6), cancelling $a^{h+1}-1$. This portion uses $m$ in the lengths of lists and coefficient precision. The assumption about divisibility of a common $X$ enters only at lines 1158–1164, which are omitted.

**Replacing the last step.** Put $b'$ equal to the positive residue of $ab$ modulo $M$. Then $ab/M$ is nonintegral, so the floor difference in (6) is $-2e_{b'}$ in §2. Also $(b')^h\psi(b')\equiv a^h b^h\psi(b)\bmod p^m O$. Apply (4) with full precision since $p>k+1$. The result is
$$
 -a^h F/2\equiv(1-a^k)(1-p^h\psi(p))\Theta_\psi\pmod{p^m O}.
$$
The right side has valuation $d_\psi=m-1$, contradicting (6). Thus evaluation at some $m$ elements injects the residual component into $\kappa^m$. Combining this with the exponent bound and filtering each component by powers of $p$ gives
$$
 \ell_{\mathbb Z_p} S_{p,h}
   =\sum_\psi\ell_O S_\psi
   \le\sum_\psi d_\psi(d_\psi+1).
$$
The equality uses unramified extension, since each original simple factor becomes one copy of $\kappa$.

**Cost at the consumer.** For each $h$ write $A_h=8nk\log u$. By (1), $\sum_{p>y,\psi}d_\psi\log p\le A_h$, and each $d_\psi\le A_h/\log y$. The joint cost at $p>y$ is therefore at most
$$
 \sum_{1\le h<t}(A_h+A_h^2/\log y)
 \le8nt^2\log u+32n^2t^3\log^2 u
 \le40u^3\log^2 u.
$$
Here $\sum_{k=2}^t k^2\le t^3$ and $\log y\ge2$. At $p\le y$ use §4 and $g_p\le5ny\log u$, since $6+\log N/\log 2\le5\log u$ for $u\ge6$. This costs at most $40 n^2 y t^2\log^2 u\le80u^3\log^2 u$ since $y\le2u$. Together, even allowing two for the minus part, the cost is $\le120u^3\log^2 u\le u^7$ by $\log^2 u\le u$ and $u^3\ge216$.

In particular [VVminusLe](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/LengthEqAddEigen.lean#L113-L128) fits at $u^7$. At [the final window combination](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/AdmissibleOfPageN.lean#L102-L133) take $C'=\max(C,7)+1$ before choosing the threshold, with $K=0$ as in [the previous transfer](odd-transfer.md). Keep the other two estimates and use $u^7+u^C\le u^{C'}$. This substitutes at the consumer only. This argument alone does not settle the smaller PrimeBound, the independent plus and full dyadic bounds or the historical uses of G14 and J14.

**Finite check.** The program compares the floor expression with the projected smoothed Bernoulli expression coefficient by coefficient before passing to characters. It passes 510 comparisons at precisions one through three. Omitting the Euler factor breaks 98. For $N=5$, $h=7$, $p=19$ and the quadratic character modulo five, $\Theta_\psi=-722=-2\cdot19^2$. The floor expression vanishes through depth two and first becomes visible at depth three. These tests check the final congruence only. They do not test the derivative cocycle construction or assert the dimension of the corresponding Selmer group.
