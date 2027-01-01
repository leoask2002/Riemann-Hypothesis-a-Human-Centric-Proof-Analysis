# G14 and J14 · An exterior class-group test and the remaining weights

**Result.** One calculation at the bottom of a cyclotomic tower determines the first $1+v_p(h)$ layers of the original character group at **every** exterior prime and weight $h$. When that calculation has finite length $C$, a single determinant leaves at most $C$ exceptional weights per character and residue class below any cutoff. This uses no estimate on the rank of the full tower. In Case III with odd part of the character order equal to three, the branch $p-1\mid 2h,\ p-1\nmid h$ leaves at most one exceptional pair per prime for the common window under [Review 28's arithmetic assumptions](plus28.md). An explicit example gives an actual nonzero Case II group even though the real quadratic field has class number one.

These are mathematical deductions. They carry no historical grade. We use continuous Galois cohomology, local and global class field theory, the structure theorem over a discrete valuation ring, conductor–discriminant and Minkowski. The finite comparisons and determinant test below do not require the conjectural vanishing of an Iwasawa invariant.

## 1. The group on the original hypotheses

Use the [host, parity and size conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L179-L198), fixed primitive character $\chi$ of conductor $m$, page conductor $N$, and odd prime $p$ outside [the fixed set](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L57-L67). For the chosen [case](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L208-L215) let $\theta\in X_h$ and $h\ge1$. The [host index](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/HostIndex.lean#L67-L71) is prime to $p$, so the order of $\theta$ is prime to $p$. Write $\kappa=\omega\langle\kappa\rangle$ for the Teichmüller and principal parts of the cyclotomic character. Put
$$
 \lambda=\theta\omega^h,\quad L=\overline{\mathbb Q}^{\ker\lambda},
 \quad\Delta=\operatorname{Gal}(L/\mathbb Q),\quad \tau=\lambda^{-1}.
$$
The field $L$ is cyclic, totally real by parity, and of degree prime to $p$. Fix $\theta$ and a residue of $h$ modulo $p-1$ so that $\lambda$ is fixed.

Take the unramified integer ring $O$ generated over $\mathbb Z_p$ by the values of $\theta$, and write $\ell$ for its length function. Every allowed larger coefficient ring is finite free over $O$ and multiplies finite lengths by its ramification index. A basis gives the scalar-extension statement on cochains, on simultaneous local kernels and on the divisible coefficient. Thus the [normalized quantity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L116-L120) is the length over $O$ whenever finite. Until then retain the actual group $V_h$ over $O$, with the [inverse twist](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/ShaFamMono.lean#L15-L34) $\tau\langle\kappa\rangle^{-h}$ and the [local kernels](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/SelmerTransport/ConjStableShaFam.lean#L94-L96) for $pN$.

Let $\mathbb Q_\infty$ be the cyclotomic $\mathbb Z_p$-extension. Over $L_\infty=L\mathbb Q_\infty$ take the maximal abelian pro-$p$ extension unramified everywhere and split at all places above $p$, with Galois group $X$ over $L_\infty$. Write
$$
 Y=e_\tau(O\otimes X),\quad
 e_\tau=|\Delta|^{-1}\sum_{d\in\Delta}\tau(d)^{-1}d,
 \qquad T=\gamma-1,\quad t_h=(1+p)^h-1.
$$
Here $\gamma$ generates the $\Gamma=\operatorname{Gal}(L_\infty/L)$ factor of $\Delta\times\Gamma$ and $\langle\kappa\rangle(\gamma)=(1+p)^{-1}$. We claim
$$
 V_h\simeq\operatorname{Hom}_{O,\mathrm{cont}}\big(Y/(T-t_h)Y,\operatorname{Frac}(O)/O\big). \tag{1}
$$
Indeed the procyclic factor has cohomological dimension one and trivial first cohomology on the divisible line because $t_h\ne0$. The other factor has order prime to $p$. Inflation–restriction gives precisely equivariant homomorphisms over $L_\infty$. At $p$ the local image contains $\Gamma$ by total ramification and prime-to-$p$ degree. The same local vanishing gives equivalence to splitting at $p$. On inertia away from $p$ the finite quotient has order prime to $p$, so restriction detects zero. At a prime $b\ne p$ the remaining unramified local cohomology is zero. The inertia invariants are either zero or the whole divisible line, and in the latter case Frobenius minus one acts by a nonzero scalar since $b^h$ is not a root of unity. This accounts also for the full decomposition conditions at primes of $N$. Equivariance now gives exactly (1), including the inverse character.

## 2. The bottom quotient and the split-prime correction

Set $B=Y/TY$ and $S=\{v\mid p\}$ in $L$. Write $\mathrm{Cl}_S$ for the ordinary class group with those primes inverted. For a $\mathbb Z_p[\Delta]$-module $M$ let $M_\tau=e_\tau(O\otimes M)$. If $\lambda=1$, $L=\mathbb Q$ and $B=0$. For nontrivial $\lambda$ there is an exact sequence
$$
 (\mathbb Z_p\otimes\mathcal O_L[1/p]^\times)_\tau
 \xrightarrow{\mathcal L}
 (\mathbb Z_p^S)_\tau
 \longrightarrow B\longrightarrow
 (\mathrm{Cl}_S(L)[p^\infty])_\tau\longrightarrow0. \tag{2}
$$
Here $\mathcal L_v(u)=p^{-1}\log_p N_{L_v/\mathbb Q_p}(u)$ with $\log_p(p)=0$. Simultaneous reversal of the reciprocity convention does not change the image.

To see (2), let $M/L$ be the maximal abelian pro-$p$ extension unramified outside $S$ whose local extensions at $S$ lie in the local cyclotomic towers. It contains $L_\infty$. The extension defining $X$ is Galois over $L$ by maximality. Its group is a semidirect product of $X$ by $\Gamma$, since a lift of a generator of the procyclic quotient generates a copy of $\mathbb Z_p$. Its maximal abelian subextension equals $M$ by the local conditions in both directions. Hence $X/TX$ is the kernel of $\operatorname{Gal}(M/L)\to\Gamma$. The idèle class sequence for $M$ takes the local cyclotomic quotients at $S$, modulo simultaneous images of $S$-units, with cokernel the $p$-part of $\mathrm{Cl}_S$. Each local quotient is $\mathbb Z_p$ in the coordinates above, since $[L_v:\mathbb Q_p]$ is prime to $p$. Projection to a nontrivial $\tau$ kills the quotient $\Gamma$. For $L=\mathbb Q$ the one local factor maps isomorphically to $\Gamma$ and the class group vanishes.

* If $p$ does not split completely in $L$, its decomposition group is nontrivial and $\tau$ is faithful. The permutation term vanishes on projection. The classes of primes above $p$ are killed on projection for the same reason. Thus $B=(\mathrm{Cl}(L)[p^\infty])_\tau$.
* If $p$ splits completely, the local term is a free line over $O$. When $p\nmid|\mathrm{Cl}(L)|$, $B$ is its quotient by the projected logarithms of **all** $S$-units. In particular $B/pB=0$ precisely when some projected logarithm is nonzero modulo $p$. Before projection these coordinates are, up to a common unit, the Fermat quotients of the unit parts in the completions. Using just the ordinary class number can give an incorrect answer.

For $\nu=1+v_p(h)$ the lifting formula gives $t_h O=p^\nu O$. Thus (1) identifies the dual of $V_h[p^a]$ with $B/p^a B$ for $1\le a\le\nu$. Here dual means the continuous $O$-dual into $\operatorname{Frac}(O)/O$. In particular $V_h=0$ iff $B/pB=0$. If $p^{\nu-1}B=0$, then $V_h$ is finite with precisely the elementary divisors of $B$. Indeed a longer cyclic string would already give an element of order $p^\nu$, which the comparison excludes. This last test includes $\nu=1$ when $B=0$.

## 3. A bound at all but a controlled number of weights

Suppose $C=\ell B<\infty$. For any finite set of positive weights below $t$ with the fixed $\theta$ and residue of §1, at most $C$ weights can have infinite length or violate
$$
 \ell V_h\le C(1+\log_p t). \tag{3}
$$
More precisely, if all weights have $v_p(h)\ge b$ one may replace the exceptional count by $\lfloor C/(1+b)\rfloor$ while keeping (3). In particular if $1+v_p(h)>C$, the exact comparison of §2 already applies.

For the proof take $b=0$ in the general case, and otherwise take $b$ to be any common nonnegative integer lower bound on $v_p(h)$. Choose lifts to $Y$ of elementary divisor generators of $B$. They generate $Y$ over $\Lambda=O[[T]]$ by compact Nakayama. Explicitly their span is compact, and a nonzero quotient would have a nonzero finite stable quotient on which $T$ is surjective. This is impossible on reduction modulo $p$, where a finite $p$-group acts unipotently. Stable finite quotients exist by taking intersections of translates of open subgroups, which have finite orbit by continuity and compactness. For each generator $y_i$ with order $p^{c_i}$ modulo $TY$, express $p^{c_i}y_i$ as $T$ times a linear combination of these generators. The resulting square relation matrix has determinant $f(T)\in\Lambda$ with $f(0)=p^C$. Further relations are permitted. Whenever $f(t_h)\ne0$, specialization gives a finite cokernel surjecting onto $Y/(T-t_h)Y$, so $\ell V_h\le v_p(f(t_h))$.

Take any set $A$ of $k$ distinct such weights with $k(1+b)>C$. Interpolate $f$ at the $t_i$, $i\in A$, and evaluate at zero. The remainder has valuation at least $\sum_{i\in A}(1+v_p(i))>C$, since division by the monic product of the node factors has integral quotient for polynomial truncations. Pass to the limit with the fixed nodes. As $v_p(t_i-t_j)=1+v_p(i-j)$, at least one $i\in A$ satisfies
$$
 v_p(f(t_i))\le C+\sum_{j\in A\setminus\{i\}}\big(v_p(i-j)-v_p(j)\big)
 \le C+(k-1)\log_p t.
$$
Taking $k=\lfloor C/(1+b)\rfloor+1$ proves the assertion. One can select the exceptional list by taking the largest determinant valuations, allowing infinity. Selection can depend on the cutoff. There is no bound here for a listed weight. For instance the abstract cyclic module defined by $f(T)=T-p+p^D$ has $C=1$ and length $D$ at $h=1$ for any $D>1$. This tests the inference from the constant term alone.

## 4. How much of Case III still needs an estimate?

In [III](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L60-L69) put $s=\mathrm{ord}(\theta)>1$. By [the odd-order calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/HostOdd.lean#L70-L73), $s$ is odd, divides the odd part of $\mathrm{ord}(\chi)$, and $\theta$ factors through $m$. Its field $K_\theta$ is fixed for each of finitely many kernels. Parity forces $h$ even. The condition $p-1\mid2h$ and Big give $p\le2h+1<q,d$ and $p\nmid N$. There are two branches.

**Full residue, $p-1\mid h$.** Then $L=K_\theta$. Outside the finitely many primes dividing the fixed class numbers, the only terms requiring an estimate are those with $p$ completely split in $K_\theta$ and every projected $S$-unit logarithm in (2) zero modulo $p$. At a split prime where the image ideal is $p^C O$, (3) gives the additional test with that $C$. No uniform bound for these ideals is assumed.

**Half residue, $p-1\nmid h$.** Now $p\equiv1\bmod4$ since $h$ is even, and $\omega^h$ is the quadratic character of conductor $p$. Coprime orders give
$$
 L=K_\theta(\sqrt p),\qquad
 [L:\mathbb Q]=2s,\qquad |\Delta_L|=|\Delta_{K_\theta}|^2 p^s.
$$
Here $\Delta_L$ denotes the field discriminant. This follows from the compositum discriminant formula at coprime discriminants. The local term vanishes by ramification. Write $f=\mathrm{ord}_s(p)$. The $f$ unramified coefficient conjugates of the $\tau$ component of the class group, including the component itself, have the same length $C$, since the class module is defined over $\mathbb Z_p$ and $\mathrm{ord}_{2s}(p)=f$. Consequently $f C\le v_p|\mathrm{Cl}(L)|$. Minkowski gives representatives of norm $\le A_\chi p^{s/2}$. For degree $2s$ the number of ideals up to $B$ is at most $B(1+\log B)^{2s-1}$ by coefficient comparison with $\zeta(z)^{2s}$ and summing over the first $2s-1$ factors. Hence
$$
 f C\le \tfrac{s}{2}+o_\chi(1).
$$

For all sufficiently large $p$ this implies $fC\le\lfloor s/2\rfloor$ since $s$ is odd. Thus the term vanishes whenever $f>s/2$.

**One list for the whole branch.** Let $r$ be the odd part of $\mathrm{ord}(\chi)$ and $F$ the cyclic quotient field of degree $r$ in [the earlier reduction](g14-signed.md). Every field $L$ of the half branch lies in $F(\sqrt p)$. Extension embeds each $p$-class group into the latter since the norm composite is multiplication by a unit. The $\tau$ components map into distinct character components there, after extending all coefficients to one unramified ring. Thus **the sum of the $C$ over all nontrivial odd-order characters**, including conjugates, is at most $\lfloor r/2\rfloor$ for all sufficiently large $p$ by the same argument with $r$ replacing $s$. The bound is independent of the host page, auxiliary pair and cutoff. By (3) the sum of normalized lengths over the entire half branch at one such prime, outside at most $\lfloor r/2\rfloor$ listed character and weight pairs, is at most
$$
 (t-1)\lfloor r/2\rfloor(1+\log_p t).
$$
After multiplication by $\log p$ and summation over $p\le2t-1$, this costs $O_\chi(t^2\log(2t))$. One can absorb this into the [exterior bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/LayerLe.lean#L33-L38). At $r=3$ a prime in the half branch must satisfy $p\equiv1\bmod4$. The terms vanish for all sufficiently large $p\equiv5\bmod12$. For $p\equiv1\bmod12$ there is at most **one** listed pair and its weight is prime to $p$. Indeed if $C=1$ every weight divisible by $p$ has length exactly one by §2. One may choose a violating pair first if one exists.

**What the finite exceptions cost.** In the separate [pointwise assertion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L60-L69) retain the finitely many small primes wherever their bounds are unavailable. At [JointWin](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L88-L94) one may instead put all of them in the finite set $B'$ together with the original fixed primes, taking the base $\mathbb Q(\mu_{pm})$ at each. This is allowed by [the order of quantifiers](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L23-L49). Use §4 of [Review 28](plus28.md) with this enlarged set, **before** choosing $J$ and the single interval. Every III character at the additional primes factors through the base, so (7) of that review charges at most one layer budget per added prime plus a polynomial in $t$ for all of them. Enlarge the constant at [HVAt](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L75-L77) to absorb the finite sum of $\log p$ factors. The dyadic term and the original fixed-prime charges retain that very same interval. This proves a sufficient reduction for [the joint consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/AdmissibleOfPageN.lean#L101-L118). It need not control every interval allowed for the original smaller $B'$.

This leaves the full-residue logarithm failures and the listed half-residue pairs for III. Neither class numbers nor the interpolation test bound arbitrary depths on that remaining set. [The existing assembly](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L50-L80) still needs I and the exterior part of II, and the interior argument retains its own II and V inputs. Formula (1) also applies in I and exterior II, but the fields there need not have fixed degree. In I the coefficient primes have no common upper bound.

## 5. Two calculations on the actual cases

**A split prime with a nonzero answer.** Take the primitive quadratic character of conductor $341=11\cdot31$ as both $\chi$ and the source of $\theta$ by inflation, $p=13$ and $12\mid h$. The fixed auxiliary values are $p_K=7$, $h_*=1$ by Minkowski, and $p_1=3$, so $13$ is exterior. On every eligible host with $h<t$ this is II. Here $L=\mathbb Q(\sqrt{341})$ and $13$ splits. The Minkowski bound $\sqrt{341}/2<10$ involves only the inert primes $2,3,7$ and the split prime $5$, principal by the norm of $(19+\sqrt{341})/2$. Thus the class number is one.

Put
$$
 \epsilon=(277+15\sqrt{341})/2,\qquad \pi=(17+\sqrt{341})/2.
$$
These have norms $1,-13$. The first is a fundamental unit. For a unit $u>1$ with $u<\epsilon$, writing $u=(x+y\sqrt{341})/2$ gives $0<y<16$ since $u-u'<\epsilon+1$ for the conjugate $u'$. The only solution of $x^2-341y^2=\pm4$ for $1\le y\le15$ and $x>0$ gives $\epsilon$ itself. Hence $-1,\epsilon,\pi,\bar\pi$ generate the $S$-units. At the two roots $615,1582$ modulo $13^3$ of $X^2-341$, $\epsilon$ has twelfth powers $2029,170$, both $1\bmod13^2$ and neither $1\bmod13^3$. At the place where $\pi$ is a unit its twelfth power is $1860\bmod13^3$. At the other place use $\pi\bar\pi=-13$ and $\log_{13}(13)=0$. Therefore the image of the normalized logarithms in the anti-invariant line is **exactly** $13\mathbb Z_{13}$. The vectors have opposite coordinates by the norms and the unit already has valuation one after normalization.

Thus $B=\mathbb Z/13$ even though the ordinary class group vanishes. On the original $\mathbb Z_{13}$ coefficients the group $V_h[13]$ is cyclic of order $13$ for every $12\mid h$, and **the whole group is cyclic of order $13$ for every $156\mid h$**. Replacing the divisible local condition by zero in the finite coefficients would miss the contribution from allowable local boundaries. Over larger rings the normalized lengths are unchanged.

**Vanishing on both branches of III at one prime.** Take a primitive cubic character of conductor $9$ and $p=17$. The fixed auxiliaries are $7,1,13$, so $17$ is exterior. The two allowed nontrivial odd-order characters are the two faithful characters of $K=\mathbb Q(\mu_9)^+$. Its discriminant is $81$, and the Minkowski bound is $2$. The prime $2$ is inert, giving class number one. Since $17\equiv-1\bmod9$, it splits in $K$. For $16\mid h$, the unit $2\cos(2\pi/9)$ satisfies $X^3-3X+1=0$. The roots modulo $17^2$ are $75,82,132$, with sixteenth powers $1,103,188$. Its logarithm vector modulo $17$ after normalization is nonzero and sums to zero. The augmentation space over $\mathbb F_{17}$ is an irreducible two-dimensional cubic representation since $17\equiv2\bmod3$. Conjugates of this unit therefore span it, giving $B=0$ for both characters after projection.

For $h\equiv8\bmod16$, the field is $K(\sqrt{17})$. Its Minkowski bound is $6!\cdot81\cdot17^{3/2}/6^6<88$. There are just **25** integral ideals up to norm 87. For a rational prime $b$ the residue degree is the product of the degrees in the two fields since these are coprime. In the cubic it is one for $3$ and primes $\pm1\bmod9$, three otherwise. In the quadratic it is two for inert primes and one otherwise. The ramification indices are three at $3$, two at $17$ and one elsewhere. Multiplying the Euler factors gives nonzero counts at norms $1,8,9,17,19,53,64,72,81$ of $1,2,1,3,6,6,3,2,1$. A nonzero faithful component would require $17^2$ dividing the class number by conjugacy. This excludes it. Together the calculations give zero at every III weight at this prime on every eligible host.

[The finite checks](arithmetic29.py) reproduce the unit and ideal arithmetic, 85,875 interpolation tests and 2,700 finite truncations. Their synthetic relations test the determinant argument independently of the two number fields. They supply neither a Lean build nor a historical application.
