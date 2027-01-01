# Nonzero terms on the original fields

**A positive Case II contribution.** At the primitive quadratic character of discriminant 4097, the plus contribution at 5 is nonzero at every positive weight divisible by four. This holds for every eligible large host, before imposing an additional window. The analogous imaginary examples concern the minus estimate. These are tests of proposed simplifications of the bounds.

## A witness that persists under extension

Take a fundamental discriminant $D$ from the table and the primitive quadratic character $\psi=\chi_D$ of conductor $|D|$. In the [original construction](g14-signed.md#actual-inputs-and-choices), choose $a\ge2$ and the prescribed primes $q\equiv3\bmod8$, $d\equiv7\bmod16$ above $\max(2t+1,|D|,p,7)$ and any other fixed size requirements. Such primes exist by Dirichlet’s theorem. Use $N=\operatorname{lcm}(2^{a+2},|D|)qd$. The field $E$ contains $K=\mathbb Q(\sqrt D)$ by the kernel condition, and its degree over $\mathbb Q$ is a power of two by the [index bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/HostIndex.lean#L67-L71). In each row $p\nmid N$.

| $D$ | $p$ | $\ell$ | $x$ | $u$ | Project sign | Position |
|---:|---:|---:|---:|---:|---|---|
| 257 | 3 | 2 | 17 | 16 | plus | interior |
| −139 | 3 | 5 | 19 | — | minus | interior |
| 4097 | 5 | 2 | 65 | 64 | plus | exterior |
| −127 | 5 | 2 | 1 | — | minus | exterior |

All four $D$ are squarefree and $1\bmod4$ (in particular $4097=17\cdot241$). In $K$, $\ell$ splits and $p$ is inert. The integral element $\alpha=(x+\sqrt D)/2$ has norm $\ell^p$. Its coefficient on $(1+\sqrt D)/2$ is one, so it cannot be divisible by $\ell$. Its ideal is the $p$-th power of one prime over $\ell$.

That prime is nonprincipal. A nonrational algebraic integer in the imaginary cases has norm at least $|D|/4>\ell$. In the real cases $\ell=2$ and $\epsilon=u+\sqrt D>1$ is a unit of norm $-1$. Given an element of absolute norm 2, multiply it by an integral power of this unit until the first absolute embedding lies between $\sqrt{2/\epsilon}$ and $\sqrt{2\epsilon}$. The second absolute embedding obeys the same bounds because the product is 2. Their signed values differ by at most $2\sqrt{2\epsilon}$, whose square is $8\epsilon<D$. The difference of the embeddings of a nonrational integer of $K$ is a nonzero integral multiple of $\sqrt D$. A rational integer cannot have absolute norm $\ell$ either. This proves exact order $p$ in the class group.

Since the class group is finite, it has a nonzero additive character to $\mathbb F_p$. **Choose any such character.** An individual element of order $p$ can itself lie in $p$ times the group. Pull the character back by the norm from $E$. It remains nonzero because norm after extension multiplies by $[E:K]$, a unit modulo $p$. It kills the primes over $p$ since each norms to a power of the principal prime $(p)$ in $K$.

## Which group and which sign?

For $1\le h<t$ with $p-1\mid h$, the coefficient $B_1=\mathbb F_p(-h)$ is trivial even over $\mathbb Q$. Class field theory gives a nonzero class in the [strict group](descent-twenty.md#the-field-and-the-module) $H_1$. It survives in $H[p]$. Indeed $p\nmid N$ implies that at every place over $p$ the local cyclotomic image is all of $\mathbb Z_p^\times$ by total ramification. Each local invariant group in $A$ therefore equals the global one. A global primitive with coboundary in $B_1$ can be replaced by a local primitive in $B_1$ because their difference is also globally invariant. This gives injectivity here without assuming that all finite-level strict maps are injective.

The action on the resulting line is $\chi_D$. The nontrivial automorphism of $K$ acts by inversion on ideals modulo principal ideals, and the norm is equivariant. The coefficient twist is trivial modulo $p$. Since $h$ is even, [conjugation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PartsSign.lean#L74-L90) gives plus for the real rows and minus for the imaginary rows. Thus the indicated signed sum, weighted by $\log p$, costs at least
$$
 \left\lfloor\frac{t-1}{p-1}\right\rfloor\log p
$$
whenever finite. The assertion gives no positive cost for $t<p$.

## Why the real row at 5 enters the exterior count

The [fixed set](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L57-L67) always contains 3. In both rows at 5 the character order is 2, $3,5,7\nmid D$, $p_K=7$, $h_*=1$ by the Minkowski bound $2\sqrt7/\pi<2$ for $\mathbb Q(\sqrt{-7})$, and $p_1=3$ since the odd part of the order is 1. Thus $5\notin B_\chi$.

For $D=4097$ take $\theta=\chi_D$ lifted to level $N$. It belongs to $X_h$ in the [exterior decomposition](g14-signed.md#exact-exterior-reduction). Use the single character over $\mathbb Z_5$ first. The subgroup fixing $E$ is open, normal, lies in its kernel and has index prime to 5. The line above gives a nonzero eigenspace, hence [eigV](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/EigV.lean#L9-L11) gives $V\ge1$. By [vLe](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CharacterLevelBounds/VLe.lean#L9-L11) with annihilating exponent 2 the equality clause applies, since $5\nmid2$. Therefore $V'=V\ge1$, i.e. [Vlen](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L114-L120) is nonzero. For a larger coefficient DVR use the same [eigenspace transport](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/RedPrime.lean#L39-L57). The copy of $\mathbb Z/5$ extends by flatness to $O/5O$ of length $e_O$. Thus the extended length is at least $e_O$. Only upon proving finiteness does this imply $Vn\ge1$. It avoids assuming splitting at every prime of $N$ in the initial ideal construction.

Now $4\mid h$, $2\le h$, $\theta\ne1$, and its order is even. Under the original size hypotheses the [case argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Cases.lean#L27-L42) identifies the corrected character with $\theta$. Thus this is [Case II](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L208-L215). For $D=-127$ the character instead belongs to $X_{h+1}$ at the same weight. Omitting all exterior Case II terms on grounds of vanishing would lose a real contribution. Its size is compatible with an upper estimate.

### Exact size at level one on the quadratic subfield

For $D=4097$ the 5-part of $\mathrm{Cl}(K)$ has order exactly 5. Minkowski’s bound $\sqrt{4097}/2<33$ gives generators above rational primes below 33. Inert primes contribute principal ideals. The polynomial $X^2-X-1024$ gives split primes $2,7,11,23,31$ in this range and 17 ramifies. The norms of $(x+y\sqrt{4097})/2$ for $(x,y)=(17,1),(51,1),(85,1),(136,2)$ are respectively
$
 -2^3\cdot7\cdot17,\quad -2\cdot11\cdot17,\quad 2\cdot17\cdot23,\quad17\cdot31 .
$
Each newly occurring split prime has exponent one, and its conjugate has inverse class. Hence a prime above 2 of order 5 and the prime above 17 of order dividing 2 generate. The unique prime over 5 is principal. The same strict calculation on $K$ gives dimension exactly one for $H(K)[5]$ at $4\mid h$. Indeed a representative killed by 5 in cohomology can be taken with values in $B_1$, and a primitive at the unique place above 5 has five times its value globally invariant. Subtract its global coboundary to make the representative zero locally without changing the coefficient bound. Class field theory now gives the upper bound as well. Real places contribute no odd-primary correction. This exact dimension concerns $K$ alone.

## Unbounded exterior primes as the character varies

Take any prime $p\equiv5\bmod21$. There are infinitely many. Write $1-2^{p+2}=Df^2$ with $f>0$, $D<0$ squarefree. Then $f$ is odd, $D\equiv1\bmod8$ and neither 3 nor 7 divides $D$. Indeed $p+2$ is odd and $p+2\equiv1\bmod3$, with 2 of order 3 modulo 7. In particular $|D|>8$. Fermat’s theorem gives $Df^2\equiv-7\bmod p$, so $p\nmid Df$ and quadratic reciprocity gives
$$
 (D/p)=(-7/p)=(p/7)=-1.
$$
Thus 2 splits and $p$ is inert. The element $(1+f\sqrt D)/2$ has trace 1 and norm $2^p$. Its ideal is a $p$-th power of a prime over 2, since the element and its conjugate sum to 1. The imaginary norm obstruction just proved excludes a generator for that prime. The same argument gives exterior $p$ with the minus lower bound for every large host. Here $p_K=7$, $h_*=1$ and $p_1=3$ as above.

This varies the character and requires $t\ge p$ for a positive cost. It leaves open existence of the full simultaneous window, estimates at fixed character, the tail $p>t$, and the plus-only exterior bound in [sumOut](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L167-L231). For a fixed row and $0<\epsilon<1/52$, $J\ge1$, the release's [pairEx](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/MeanSquareBounds/pairEx.lean#L112-L141) applied with $M=|D|$, $A=J$ supplies a [pair](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean#L18-L30) at $Y=X^{1/J}$ for sufficiently large $X$. By [bigpair](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/bigpair.lean#L6-L8) with exponent 401 and fixed threshold above $|D|,p,7$, the size assumptions hold for $t(x)=\lfloor x^{401}\rfloor$, $Y\le x\le X$. Increase $X$ so $Y\ge\max(4,p^{1/401})$, then $t(x)\ge p$ and the [page exponents](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/CMFieldExponentialBounds/AdmissibleOfPageN.lean#L24-L39) are at least two. The [joint window theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/WinPairs.lean#L5-L8) separately requires VWinAt.

The [integer checks](descent-twenty.py) cover the four rows. The infinite assertion uses the argument above.
