# Fixed characters at an arbitrary odd conductor

Let $\chi$ be a primitive Dirichlet character of fixed odd conductor $M$, let $p_K$ be the source's least prime $p\ge7$ congruent to $3\bmod4$ and coprime to $M$, and write $K=\mathbb Q(\sqrt{-p_K})$, $\delta=\delta_{-p_K}$. Consider the finite family

$$
\mathcal L=\{\chi^j\nu_2^u:0\le j<\operatorname{ord}\chi,\quad
           u\in\{0,1\}\},\qquad \nu_2=(2/\,\cdot\,).
$$

The source host subgroup lies in the kernel of $\chi$. Its projection to the indicated power of two lies in $\{1,-1\}$, so $\nu_2$ also kills it when that layer contains conductor eight. In each assertion use only characters admitted at that layer, with $\lambda(-1)=(-1)^h$. Write $\kappa$ for the $\ell$-adic cyclotomic character and set $\Psi=(\lambda\kappa^h)|_{G_K}$. The field cut out by a character means the fixed field of its kernel.
[Comparison field and exceptional primes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L59-L67);
[Host membership, parity and Case I](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L179-L209).

**Type-II comparison.** 
Fix $0<\varepsilon<1/52$, $A\ge1$, $P=Y^{\varepsilon/20}$, and $b_\ell=\lfloor P/\log\ell\rfloor$. At each sufficiently large $Y$ one pair satisfying $\mathrm{PairGood}(M,\varepsilon,Y,Y^A,q,d)$ supplies the following capacity simultaneously. For $\lambda\in\mathcal L$, $h\ge1$ and each eligible Case I prime $5\le\ell\le P$ with $\ell\nmid M p_K\operatorname{ord}(\lambda)$, $\ell-1\nmid 2h$, every separating $\sigma\in G_K$ admits a finite set of pairwise nonisomorphic type-II witnesses at the source level $N|\operatorname{disc}K|$ satisfying

$$
2\sum_R v_\ell\!\left(\operatorname{tr}R(\sigma)
       -1-\Psi(\sigma)-\Psi(\sigma)^{-1}\right)
       \ \ge\ (\ell+1)\frac{\ell^{b_\ell}-1}{\ell-1}.
$$

This is sufficient for the source's full marked inequality wherever the normalized length is at most this bound. The result below identifies ranges where that length condition follows. In particular the character may be trivial, quadratic or imprimitive at $M$.
[Precise separating test and factor of two](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean#L49-L59).

For the analytic pair use Proposition 5 with the fixed odd factor $\operatorname{lcm}(M,p_K)$ in place of $3311$. The selected $q$ is $3\bmod8$, $1\bmod\operatorname{lcm}(M,p_K)$, and $1\bmod\ell^{b_\ell}$ for every prime $5\le\ell\le P$. At stage one the log modulus is still $O_M(P^2)$, the deleted fixed primes contribute $O_M(\log Z)$ to the prime sum, and the primitive seed conductors divide $8M$. The density removal has $Q=8M\exp(Y^{\varepsilon/5})$; the second selection of $d\equiv7\bmod16$, $q\mid d+1$, uses the original progression. Both primes eventually exceed $M p_K$, so $p_K\nmid N$. These changes preserve the pair bounds, including their quantifiers over the characters of $M$. The congruences give $\delta(q)=\lambda^2(q)=1$, even when $\nu_2(q)=-1$.
[The arbitrary-$M$ target](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean#L18-L30);
[Thorner--Zaman, Theorem 1.4](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf#page=6).

**Exact character at a possibly nonsquarefree level.** 
Regard $\lambda^2$ as a primitive character of its own conductor. The character $\eta=\delta\lambda^2$ is odd and primitive of odd conductor $f_0=p_K\operatorname{cond}(\lambda^2)$, because $\operatorname{cond}(\lambda^2)\mid M$. For $1\le i\le b_\ell$, take $\theta_i\bmod q$ of exact order $\ell^i$, put $\eta'=\eta\theta_i$, $f=f_0q$ and $k=1+(2h\bmod(\ell-1))$. Thus $\eta'$ is primitive of conductor $f$, and $k$ is odd with $3\le k\le\ell-2$. In the Eisenstein series $E_k(1,\eta')$ the primitive Bernoulli sum reduces to $(1-\eta(q)q^{k-1})B_{k,\eta}$, which vanishes modulo the coefficient maximal ideal. Indeed the Bernoulli denominators through $k$ are $\ell$-units, and excluding the multiples of $q$ gives this Euler factor even for prime powers in $f_0$. The primitive cusp formula gives zero at cusps with denominator not divisible by $f$ and a unit multiple of the constant at infinity at the remaining cusps. Hence the reduction is cuspidal, with first coefficient one and $T_\ell$-eigenvalue one.
[Billerey--Menares, Proposition 4](https://arxiv.org/pdf/1604.01173#page=6).

To lift the exact character, consider the full $\ell$-Sylow $S$ of the diamonds on $X_1(f)$ over a coefficient DVR at $\ell$. Interior point stabilizers have order prime to $\ell$. At a cusp of denominator $v$ the ratio of the translation widths of $\Gamma_1(f)$ and $\Gamma_0(f)$ is

$$
\frac{f/(f,v)}{f/(f,v^2)}=\frac{(f,v^2)}{(f,v)}\mid f .
$$

Indeed conjugating a translation of width $n$ gives the conditions $f\mid vn$ and $f\mid v^2 n$, respectively, since the numerator of the cusp is coprime to $v$. Projectivization only affects the factor two. The same cusp labels and width computation apply on the geometric special fiber since $f$ is invertible there. Thus $S$ acts freely and $X_1(f)\to X_1(f)/S$ is a finite \'etale torsor. The argument works also when $\ell\mid\varphi(f_0)$. On the quotient, descend the Hodge line $\mathcal H$ and impose the $S$-character by a torsion line $\mathcal T$. With reduced cusp divisor $C$, the dual of $H^1(\mathcal H^k(-C)\otimes\mathcal T)$ on the special fiber is $H^0(\mathcal H^{2-k}\otimes\mathcal T^{-1})=0$, by Kodaira--Spencer and negative degree. Thus base change lifts the cusp section. Averaging over complementary prime-to-$\ell$ diamonds imposes the rest of the character. Raising to weight $2h+1$ by multiplication by the required power of $E_{\ell-1}\equiv1$, and applying Deligne--Serre to the fixed-character cusp space, gives a normalized ordinary eigenform $F_i$. The residual eigenvalues, including the unit at $\ell$, are preserved by the Hecke formulas. Since its character $\eta'$ has conductor $f$, its newlevel is exactly $f$.
[Katz, modular curves and modular forms, §1 and Appendix A1](https://doi.org/10.1007/978-3-540-37802-0_3);
[Deligne--Serre, Lemma 6.11](https://publications.ias.edu/sites/default/files/Number24.pdf).

**Local parameters and the fixed middle line.** 
At every $r\mid f$, the Weil--Deligne conductor of $F_i$ equals the conductor exponent of the central character. This equality forces a principal series even for $r^2\mid f$. Indeed for every ramification subgroup $J$ the codimension of $V^J$ is at least that of $(\det V)^J$. The Artin conductor is the tame codimension plus a nonnegatively weighted sum of the higher codimensions. The monodromy correction $\dim V^I-\dim(\ker N_{\rm WD})^I$ is also nonnegative. Since $\det V$ is ramified, equality forces $\dim V^I=1$. Finite Weil--Deligne inertia then has its invariant line and its unique complementary isotypic line. Both are Weil-stable because inertia is normal, and its nilpotent commuting operator $N_{\rm WD}$ vanishes on each line. The inertial characters are $1,\eta'|_{I_r}$. In unitary normalization the two smooth characters each have modulus one: unitarity preserves their multiset under conjugate inversion, and their distinct restrictions to inertia force each to be fixed. Away from $f$, the normalized unramified parameters have modulus one by purity.
[Carayol, local compatibility, pp. 409--414](https://www.numdam.org/item/ASENS_1986_4_19_3_409_0/).

Let $r_i$ be the arithmetic representation of $F_i$ and put $W_i=\lambda\kappa^h r_i^\vee$. Its determinant is $\delta\theta_i^{-1}$; its residual semisimplification on $G_K$ consists of $\bar\Psi,\bar\Psi^{-1}$. For the residual assertion use $\bar r_i^{\,ss}=1\oplus\bar\eta\,\bar\kappa^{2h}$ and $\delta|_{G_K}=1$. For a scalar power $\xi$ of an order-$\ell^{b_\ell}$ character at $q$, the corner $\xi W_i$ comes from the primitive twist of $F_i$ by $(\xi\lambda)^{-1}$ in the geometric convention, after removing $\kappa^h$. Its determinant is the finite cyclotomic character $\xi^2\delta\theta_i^{-1}$. It is irreducible over $\mathbb Q$; the inertial characters away from $\ell$ are locally those of $\xi\lambda,\xi\lambda(\eta')^{-1}$, both factoring through $\mu_{Np_K}$. The coefficient-place ordinary flag has upper and lower inertial weights $h,-h$; the differences $0,\pm2h$ exclude a single cyclotomic shift even after restricting and raising to equal positive powers. For each imaginary quadratic restriction that remains irreducible, cyclic base change is cuspidal and its local characters pull back by the norm. Their common unitary absolute value gives the common smooth window centered at $-1/2$ in the rank-two attachment convention; strong multiplicity one handles any other tested cuspidal attachment. This verifies the conditions on the corner and leaves the literal middle line trivial.
[Type-II representation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/AutomorphyDescent/AutNewformW.lean#L14-L20);
[Quadratic restrictions actually tested](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/AutomorphyLifting/AAcrossOf.lean#L17-L20);
[Langlands, *Base Change for GL(2)*, §2](https://publications.ias.edu/sites/default/files/base-change-for-gl2_rpl_2.pdf#page=16).

At $q$ the character $\lambda$ is unramified and $q$ splits in $K$. The corner inertia exponents over all orders and scalars therefore realize exactly the unordered distinct pairs modulo $\ell^{b_\ell}$ used in (10a), up to a simultaneous unit power. The field of $\ell$-adic values of $\lambda$ is unramified, so coefficient conjugation fixing it imposes any unit power on these $\ell$-power roots. The count and valuation norm of (10a) now apply without alteration. In particular each disjoint orbit contributes at least one valuation unit at the given separating mark.

**Where the capacity pays the entire length.** 
For an eligible pair $(\lambda,\ell)$ let $F_\lambda=\mathbb Q(\ker\lambda)(i)$. This abelian totally imaginary field trivializes $\lambda$; its degree divides $2\operatorname{ord}(\lambda)$. Both this degree and $[F_\lambda(\mu_\ell):\mathbb Q]$ are units at $\ell$. Restriction--corestriction, the prime-to-$\ell$ order comparison $V'=V$, and the fixed-field strict-group comparison used in Corollaries 8--9 therefore apply. The normalized length is bounded by $\log_\ell |K_{2h}(\mathcal O_{F_\lambda})|$; in particular its support is among the prime divisors of that finite order. Length normalization is preserved by passage from the unramified value field to the chosen coefficient DVR. One may instead use the common field $\mathbb Q(\ker\chi)\mathbb Q(\zeta_8)$ whenever $\ell\nmid\operatorname{ord}\chi$. The source's Case I excludes the prime divisors of $\operatorname{ord}\chi$ through $B_\chi$; the individual fields show exactly what the length argument uses.
[Strict length comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/VLe.lean#L9-L12);
[Validire, §3, strict group in the cyclotomic tower](https://www.numdam.org/article/JTNB_2009__21_2_439_0.pdf#page=8);
Fixed-field integral bound and exceptional-weight estimates.

For every fixed finite list of primes there are arbitrarily large $Y$ with the full comparison on a single selected pair, for all eligible slots at these primes, every admitted $\lambda$ and every $1\le h\le Y^{401A}$. In fact the union of the exceptional weights of Theorem 6 for all $(\lambda,\ell)$ has size bounded by the sum of the split Iwasawa ranks over those finitely many pairs. Apply the disjoint-interval choice in Corollary 8 to that sum. At the resulting scale each remaining exceptional weight lies below $Y^{\varepsilon/100}$; its fixed-field bound is within $\ell^{b_\ell}$, and the nonexceptional lengths are $O(1+\log Y)$.

At *every* sufficiently large $Y$, the full comparison holds simultaneously in each of these two ranges, subject to the same ordinary, parity and admission conditions:

$$
\begin{array}{ll}
 1\le h\le(\log\log Y)^{1/2-\eta},\quad 0<\eta<1/2,
    &\text{every eligible prime }\ell,\\[2pt]
 1\le h\le c\sqrt{P/\log(2P)},
    &\text{every eligible prime }\ell\le P .
\end{array}
$$

Indeed the finite list of fields $F_\lambda$ gives a common constant $C$ in
$\log(2+\log|K_{2h}(\mathcal O_{F_\lambda})|)\le C(h+1)^2\log(2h+2)$.
In the first range the group orders are eventually less than $P$, and all larger primes have zero length. In the second take $c>0$ small enough that the log orders are at most $\exp(P/2)$. At each $\ell\le P$ we have $\ell^{b_\ell}\ge\exp(P)/P$, which pays the normalized lengths in both ranges. These conclusions concern the fixed family $\mathcal L$. Character orbits with genuinely moving conductors, the other prime cases and the full large-prime, large-weight range require additional estimates.

**Which even conductors admit the same construction?** 
For an arbitrary fixed conductor $M$, put $m_0=\operatorname{lcm}(8,M,p_K)$. There is a finite sufficient test for any selected subset of the inherited family. Take a unit $a\bmod m_0$ such that

$$
a\equiv3\bmod8,\qquad \delta(a)\lambda^2(a)=1
$$

for every selected $\lambda=\chi^j\nu_2^u$. Evaluate $\lambda^2$ at its conductor dividing $M$. All three preceding length conclusions and the type-II capacity then hold simultaneously for that subset. In the choice of $q$, use the class $a\bmod m_0$ and adjoin to its modulus only the powers $\ell^{b_\ell}$ with $\ell\nmid m_0$. These are all the powers needed for the eligible primes, and the Chinese remainder theorem applies. The two-stage analytic estimates allow fixed arbitrary $M$. The fixed modulus contributes $O_M(1)$ to its logarithm. The seed conductor $p_K\operatorname{cond}(\lambda^2)q$ can now be even, but is still prime to $\ell$; the cusp-width and Artin-conductor proofs above apply also at 2. When $q$ is inert in $K$, its quadratic completion is unramified. Its absolute inertia group identifies with the inertia group of the rational completion, so all the same inertia patterns distinguish the conjugacy orbits. Equivalently the finite-field norm is onto. The field-degree, parity and cofinal arguments are identical.

For example, if the component of $\chi$ at the power of two in $M$ has order dividing two, choose $a\equiv1$ at the odd part of $M$, $a\equiv1\bmod p_K$, and any unit $a\equiv3\bmod8$ at 2. Then every $\lambda^2(a)=1$, so all the powers and indicated fixed twists are covered. Even when this fails for the full family it works for the trivial character and the fixed character $\nu_2$, whenever admitted. The criterion comes from the Euler factor. For example, for a primitive even character of order four modulo 16, the two possible units $3,11\bmod16$ give the value $-1$ for its square: modulo sign they are odd powers of $5$. Choosing $\delta(a)=-1$ therefore handles its odd powers on an inert progression. Its even powers use the split progression. These are two different choices of $q$. For a primitive even character of order eight modulo 32, every $a\equiv3\bmod8$ is again an odd power of $5$ modulo sign, and its square-character value now has exact order four. Neither sign of $\delta(a)$ cancels it. The displayed criterion then fails for that character, leaving its marked inequality open.
