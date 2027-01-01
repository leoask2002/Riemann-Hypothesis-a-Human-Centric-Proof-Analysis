# Case I · Counting the omitted directions with $S$-units

**Every character of $A$ occurs in the generator space.** At the [example in the probe calculation](prime43.md) at least **4,216** dimensions can be omitted. The ordinary units alone guarantee 4,204. These are lower bounds on the number of generator dimensions omitted, with no corresponding claim on prime norms or on the number of primes actually needed.

Use the [host, largeness and Case I assumptions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L148-L208), the [distinguished prime and exclusions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L50-L67) and the [original weight and prime filter](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L167-L177). Retain the notation of [the point comparison](prime43.md). In particular $\ell\ge5$, $P=p_K(\chi)$, $K=\mathbb Q(\sqrt{-P})$, $m=\operatorname{lcm}(N,\ell)$, $F_0=\mathbb Q(\mu_{mP})$ and $P\nmid m$. Let $F$ be the fixed field of the $\ell$-Sylow subgroup of $\operatorname{Gal}(F_0/K)$, so $A=\operatorname{Gal}(F/K)$ has order prime to $\ell$. Let $V$ be the Frattini quotient of $\operatorname{Gal}(F_2/F)$ for the same two elementary layers over $F_0$. Write $d$ for its dimension and $d_*$ for the dimension retained by the set $\mathcal D$ of residual characters, including Frobenius conjugates.

## Which characters the quotient forces

Write $S$ for the places of $F$ over $\ell$, $g$ for the number of primes of $K$ over $\ell$, $D\le A$ for the decomposition subgroup at any of them and $\omega$ for the mod-$\ell$ cyclotomic character. The field $F$ contains $\mu_\ell$ and is abelian over $\mathbb Q$, so $D$ is the same for each place. Write $D^\perp$ for the characters of $A$ trivial on $D$, with values in $k=\overline{\mathbb F}_\ell$.

The Kummer dual of $\mathcal O_F[1/\ell]^\times$ modulo $\ell$th powers is an $A$-equivariant quotient of $V$. Indeed those units inject modulo powers into $F^\times/F^{\times\ell}$ by valuations outside $S$. Their $\ell$th roots generate an elementary abelian extension, unramified outside $S$ by the polynomial discriminants there. Base change to $F_0$ preserves these properties, so the extension already lies in the first elementary layer over $F_0$. Restrict from $\operatorname{Gal}(F_2/F)$ and factor through $V$. No disjointness of the extension and $F_0$ over $F$ is required.

After extension to $k$ the quotient has character multiplicities described by the formal sum
$$
 \mathrm{reg}_A-\omega + \mathbf 1 + g\sum_{\xi\in D^\perp}\omega\xi. \tag{1}
$$
To see this, Dirichlet's logarithm map gives the ordinary free units character $\mathrm{reg}_A-\mathbf1$ because the infinite places form a free transitive $A$-set over the imaginary quadratic field. The valuations of $S$-units at $S$ have kernel the ordinary units and image of finite index in $\mathbb Z^S$ by finiteness of the class group. Thus the rational free character gains $g$ copies of the permutation representation on $A/D$. Reduce the free lattice by character idempotents over a splitting unramified extension of $\mathbb Z_\ell$. Their denominators are units, so the ranks persist. This avoids assuming that the valuations are surjective modulo $\ell$. Torsion contributes $\omega$ before dualizing. Kummer duality sends $\xi$ to $\omega\xi^{-1}$, giving (1).

The summand for $\xi=\mathbf1$ supplies the previously missing $\omega$. Directly, $\ell$ itself gives an invariant radical independent of ordinary units since its valuations above $\ell$ divide $[F:\mathbb Q]=2|A|$ and are prime to $\ell$. As $k[A]$ is semisimple, (1) gives the bound
$$
 d-d_*\ \ge\ |A|-|\mathcal D|-1+
 g\,|\{\xi\in D^\perp:\omega\xi\notin\mathcal D\}|. \tag{2}
$$
Indeed $\mathbf1\in\mathcal D$ and $\omega\notin\mathcal D$ by the parity test below. In particular $d-d_*\ge |A|-|\mathcal D|$.

## A uniform improvement from inertia

Negate $\mu_m$ while fixing $\mu_P$, and let $r$ be this element in $A$. It has order two. All of $\mathcal D$ are trivial on it by [parity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L104-L104), whereas $\omega(r)=-1$. The inertia subgroup $I\le A$ at $\ell$ has order $\ell-1$. Indeed $\ell\nmid\chi.N$ and if it divides $N$ it occurs only to exponent one as an auxiliary prime. The cyclotomic inertia factor therefore survives the Sylow quotient intact. The element $r$ is outside $I$ because it negates $\mu_{16}$, on which $I$ acts trivially. All nonidentity members of $\mathcal D$ are nontrivial on $I$ since the local finite component squares to one and $\ell-1\nmid 2e$ at every selected weight. Thus of the $|A|/2$ characters trivial on $r$, precisely $|A|/(2(\ell-1))$ are also trivial on $I$, and at most one of these is retained. Consequently
$$
 d_*\le d-\frac{|A|}{2}-\frac{|A|}{2(\ell-1)}+1 .
$$
The second fraction is at least eight, since the factor from $\mu_{16}$ and the quadratic character of at least one auxiliary prime away from $\ell$ survive separately from inertia. Formula (2) can improve this further.

## Exact finite example

For the trivial character of modulus one, page two, auxiliary primes $11,23$, $t=2$ and $\ell=5$, the [pair](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/PrimeSetBoundDataOfPrimitiveChar.lean#L26-L26) and host checks are as in [the main example](prime43.md). Here $P=7$ and $5$ is inert in $K$ since $-7$ is nonsquare modulo five. Thus $g=1$. In order of moduli $16,11,23,7,5$, the factors in $A$ are
$$
 (C_2\times C_4),\quad C_2,\quad C_{22},\quad C_3,\quad C_4 .
$$
The 5-part at 11 was removed. The factor at 7 consists of squares fixing $K$. Hence $|A|=4224$. Besides inertia of order four, decomposition is generated modulo inertia by 25 on the first four moduli. Its orders there are $2,1,11,3$ respectively. Thus $|D|=264$ and $|D^\perp|=16$.

At the sole weight one, $\mathcal D$ has the identity, eight characters on each of the inertia exponents $1,3$, and two squares at exponent $2$. For $\omega\xi$ with $\xi\in D^\perp$ only exponent one is possible. Of the odd host characters, both quadratic coordinates are trivial at 25 and either one must be odd. On the even dyadic factor $C_4$ exactly two characters kill $25\equiv9\bmod16$. This gives four eligible choices. Formula (2) gives $4224-19-1+(16-4)=4216$. The [exact check](units43.py) enumerates all characters, finding 24 retained and 4,216 omitted dimensions in this quotient of dimension 4,240. It makes no assumption on the size of the remaining kernel of $V$. Neither this check nor the deduction supplies the threshold primes in [CountI](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L53-L58) or a historical application of the entire argument.
