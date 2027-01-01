# G14 and J14 · Charging the individual cyclic lengths in descent

**Result and dependencies.** Keep [the signed lattice calculation](arithmetic27.md), including its notation. In this separate argument use the later [construction of derivative cocycles](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/DerivativeCocycles.lean#L960-L986), including its proof of the inertia formula and the [stated system relations](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/DerivativeCocycles.lean#L601-L613). We additionally use finite local Tate duality, the global sum of local invariants, Chebotarev and Hermite–Minkowski finiteness. The proof below replaces [the later descent using residual elements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/ReciprocityComponentBounds.lean#L1029-L1093). It is conditional on the cited inputs, without a new Lean check. The [later edition](odd-transfer.md) is after the original release and gives no historical credit.

Take $p$ odd, $p\nmid n$. For a sign-compatible character $\psi$ of $G$ put
$$
 \lambda=\chi_p^{-h}\psi^{-1},\qquad \eta=\chi_p^{h+1}\psi,\qquad
 \lambda\eta=\chi_p.
$$
Both are characters of the absolute group of $\mathbb Q$. Let $O=\mathbb Z_p[\psi(G)]$, an unramified discrete valuation ring, and $X=e_\psi(O\otimes S_{p,h})$. This is finite by §4 of the signed calculation. Its length is unchanged on further unramified scalar extension to a splitting ring. Bars denote reduction modulo $p$. We prove, including primes dividing $N$,
$$
 \bar\eta\ne1 \implies
 \ell_O X\le v_p(\Theta_\psi),
 \qquad
 \bar\eta=1 \implies X=0. \tag{7}
$$
Here the test on $\bar\eta$ is global. Thus the quadratic loss $d_\psi(d_\psi+1)$ in §6 disappears at large primes. The argument requires higher precision on both sides of reciprocity.

## 1. The classes and their local conditions

Work with $A_O=(\mathrm{Frac}(O)/O)(\lambda)$. Twist the action in the release as in §6 of the signed calculation. Over $E$, $\lambda$ restricts to $\chi_p^{-h}$. Twisting by $\psi^{-1}$ turns the $\psi$ component into invariants for the quotient group $G$. Inflation–restriction over $E/\mathbb Q$ identifies $X$ with a subgroup of $H^1(\mathbb Q,A_O)$, since the quotient has order prime to $p$. These classes are zero at $p$ by restriction to $E_v$ and corestriction, and trivial on inertia over $E$ away from $p$. They are also trivial in cohomology on inertia over $\mathbb Q$ away from $p$, by the same prime-to-$p$ restriction argument.

Since $\lambda$ is odd, $H^0(\mathbb Q,A_O)=0$. Each class of order dividing $p^s$ has a unique lift to $H^1(\mathbb Q,(O/p^s)(\lambda))$. Here $b\bmod p^s$ is identified with $b/p^s\bmod O$. Normalize the cocycle by setting its value at absolute complex conjugation $c_0$ to zero, using $-2$ a unit. Let $d$ be the length of $H^0(\mathbb Q_p,A_O)$. It is finite because $h>0$ and $\chi_p$ is infinite on the kernel of the finite character $\psi$ at $p$. At $p$ the finite lift need not be locally trivial. However, under the inclusion
$$
 (O/p^s)(\lambda)\longrightarrow(O/p^{s+d})(\lambda),
 \quad x\longmapsto p^d x,
$$
its local class becomes zero. Indeed if it is the coboundary of $v\in A_O$, then $p^s v$ is invariant locally and $p^{s+d}v=0$. The same argument works after reducing the cocycle to any precision $b\le s$, using the local cobounding coefficient $p^{s-b}v$.

Let $f$ be the conductor of $\psi$ as a Dirichlet character. At $q\nmid fp$, inertia acts trivially, so vanishing there survives finite lifting. At $q\mid f$, $q\ne p$, some inertia element acts by a scalar whose difference from $1$ is a unit, since $\psi$ has order prime to $p$. The lift is trivial in inertia cohomology by the coefficient sequence and vanishing of inertia invariants. Hence the entire local class is zero by inflation–restriction. Using modulus $f$ in the derivative construction below avoids imposing conditions on the dual cocycles at spurious ramified primes.

If $\bar\eta=1$, then $\bar\lambda=\bar\chi_p$. Here $d=0$ since $\bar\chi_p$ is nontrivial on inertia at $p$. The residual classes of $X[p]$ are Kummer classes of $\mathbb Q$ over the residue field, unramified off $p$ and zero locally at $p$. The valuations off $p$ are divisible by $p$, leaving only the class of $p$ after scalar extension since $-1$ is a $p$th power. The local valuation kills that possibility. Thus $X[p]=0$ and $X=0$.

## 2. Split primes with prescribed evaluations

Assume $\bar\eta\ne1$. In particular $\Theta_\psi$ is integral by §3 of the signed calculation, since one can choose a lift $a$ prime to $2Np$ with $a^k\psi(a)-1$ a unit. Thus the zero group already satisfies (7). Take $\ell_O X=m>0$. Choose a cyclic decomposition with generators of orders $p^{s_1},\ldots,p^{s_r}$, $s_1\ge\cdots\ge s_r>0$ and $\sum s_i=m$. Denote the corresponding normalized cocycles by $z_i$ of character $\lambda$ at precision $s_i$. Choose odd $a>1$ prime to $fp$ with $a^k\psi(a)-1$ a unit, and a lift $\gamma$ with $\eta(\gamma)=a^k\psi(a)$. This is possible by the cyclotomic description of the residual character, lifting units modulo every $\mathrm{lcm}(f,p^j)$ and using compactness. Here $\psi$ is read modulo $f$.
Put $R=m+d$.

For any multiple $D'$ of $fp^R$, let $H'$ be the absolute group of $\mathbb Q(\mu_{D'})$. All the finite coefficient actions used below are trivial on $H'$.

**Surjectivity.** On $H'$ the joint homomorphism $z=(z_i)$ has image the entire $\bigoplus_i O/p^{s_i}$. Indeed the image is an additive subgroup stable under multiplication by $\lambda(g)$ for all $g\in G_{\mathbb Q}$, by conjugation. It is therefore stable under $O$ since it is stable under $\mathbb Z_p$ and the $\psi$ values generate $O$. A proper image has a nonzero $O$-linear functional to $O/p^m$ vanishing on it, by passing to a simple quotient and embedding in $O/p^m$. The resulting combination of the $z_i$ factors through an abelian group. Its value at $c_0$ is zero, and conjugation by $c_0$ acts by $-1$, so it is zero everywhere. But a functional sends the $i$th unit vector to $p^{m-s_i}b_i$ with some $b_i\not\equiv0\bmod p^{s_i}$. In divisible cohomology this would give a zero combination of the chosen cyclic generators with those coefficients, a contradiction.

For a nonzero cocycle $y$ of character $\eta$ at precision $m$ with $y(\gamma)=0$, its restriction to $H'$ is nonzero. Otherwise it factors through an abelian quotient, and commuting with $\gamma$ forces it to vanish by the unit condition. One can prescribe $z$ to be the $j$th unit vector while keeping $y$ nonzero. Indeed on $H'$ the two homomorphisms have opposite conjugation parity. For $g\in H'$, multiplying $g$ by the inverse of $c_0gc_0$ doubles its $z$ value and kills its $y$ value. Multiplying without the inverse doubles its $y$ value and kills its $z$ value. Combine two such elements using surjectivity and invertibility of two.

**Choosing the primes in the required order.** There are only finitely many such $y$ vanishing on inertia over $\mathbb Q(\mu_f)$ away from $p$. Their combined cocycle and character maps take values in a fixed finite semidirect product and cut out extensions unramified outside $fp$ of bounded degree. Apply Hermite–Minkowski with the bounded local discriminant exponents for fixed degree. For each such $y$ and each $2\le j\le r$ choose a different prime $q\equiv1\bmod afp^R$ with a Frobenius giving the prescribed $z$ vector and $y\ne0$, by Chebotarev with $D'=afp^R$. Frobenius representatives can be chosen by choosing the place above $q$. Write $P$ for this finite set, and label each prime by its $j$. Choose one further prime $\alpha\equiv1\bmod fp^R\prod_{q\in P}q$ outside $P$, with label one and the first unit vector, by surjectivity for this new modulus. No $y$ is needed in this last choice. All these primes split at the required precision. A change of place preserves the zeros and the unit at the selected coordinate by conjugation.

## 3. How the lengths enter the descent

Use the cited later derivative system at level $fp^R$ with smoothing integer $a$, auxiliary prime $\alpha$, set $P$, and $\gamma$ as above. Write $\widetilde\kappa_T$ for its cocycles of character $\eta$ with values in $O/p^R$, for $T\subseteq P$, and $\kappa_T$ for their reduction modulo $p^m$. Both systems vanish at $\gamma$ and on inertia over $\mathbb Q(\mu_f)$ away from $p,\alpha,T$. A selected set of length $t$ consists of $\alpha$ and exactly one prime for each label $2,\ldots,t$, with $T$ its part in $P$.

**Ramification estimate.** If $p^B\kappa_T=0$ pointwise for $0<B\le m$, its inertia values at a selected prime of label $j$ are killed by $p^{\max(0,B-s_j)}$. To see this, identify $p^{m-B}O/p^m$ with $O/p^B$. Reduce the resulting cocycle and $z_j$ to precision $b=\min(B,s_j)$ and take the global cup product using $\eta\lambda=\chi_p$.

* At $p$ the divided derivative class lifts through precision $b+d$. Indeed $p^B\kappa_T=0$ implies every value of $\widetilde\kappa_T$ is divisible by $p^{m-B}$ at precision $m+d$. Divide by that factor to obtain a cocycle at precision $B+d$ and reduce to $b+d$. This lifts exactly the class used at precision $b$. Under the coefficient inclusion by $p^d$, its cup product with $z_j\bmod p^b$ maps to the product of this lift and $p^d(z_j\bmod p^b)$. The latter factor is locally zero in cohomology by §1. The induced map on $H^2(\mathbb Q_p,(O/p^b)(1))$ is injective, since on $\mu_{p^b}$ it is the inclusion of the $p^b$-torsion of the local Brauer group in the $p^{b+d}$-torsion by Kummer theory, extended over a free $\mathbb Z_p$ basis of $O$. Hence the original local product is zero.
* At primes dividing $f$ other than $p$ the $z_j$ class is zero. At all remaining unselected finite primes both classes are unramified, giving zero local invariant. The real place gives zero at odd $p$. At every other selected prime the unramified $z_j$ has zero Frobenius value and hence is locally zero. Reciprocity forces the invariant at label $j$ to be zero.

At this prime both characters act trivially at precision $b$, and the unramified $z_j$ has unit Frobenius value. Pairing with that class detects the inertia coordinate. Indeed over $\mathbb Z/p^b$ local duality pairs the unramified generator perfectly with the quotient by unramified classes, using the cyclic tame $p$-inertia quotient of order $p^b$ at this precision since the prime is $1\bmod p^b$. Scalar extension to $O/p^b$ preserves this statement and a unit multiple is still a generator. Thus the divided cocycle is zero on inertia modulo $p^b$, proving the claimed estimate after undoing the division.

Put $B_i=\sum_{j\le i}s_j$. We claim that $p^{B_i}\kappa_T=0$ for every selected set of length $t\le i$.

At $i=r$ the assertion is immediate. Suppose it holds at $i\ge2$ and $t\le i-1$. Then $y=p^{B_{i-1}}\kappa_T$ vanishes on inertia at all selected primes by the ramification estimate, since $s_j\ge s_i$ there. Thus $y$ satisfies the conditions used in choosing $P$. If it is nonzero, take the prime $q$ selected for this $y$ with label $t+1$. This prime is new. The enlarged set has length $\le i$, so $\kappa_{T\cup\{q\}}$ is killed by $p^{B_i}$. Its inertia values at $q$ are killed by $p^{B_{i-1}}$ since $s_{t+1}\ge s_i$. The system relation identifies the Frobenius value of $\kappa_T$ at $q$ with one of these inertia values. This contradicts the choice of $q$. The induction follows.

At $i=1$, $\kappa_\varnothing$ modulo $p^m$ is killed by $p^{s_1}$, hence is unramified at $\alpha$. This is vanishing at precision $m$. We must still connect it to the character sum formed at precision $R$.

## 4. Why reduced vanishing suffices

Use the [specific cocycles constructed in the later proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/DerivativeCocycles.lean#L1005-L1032). The final existence statement alone would require full vanishing at precision $R$. Before vanishing is invoked, the [tame generator calculation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/DerivativeCocycles.lean#L734-L754) produces $\tau$ in inertia at $\alpha$ and the exponent
$$
 c\,s(x)-s(cx)\pmod{p^R},
 \qquad s(x)=\lfloor a\langle x\rangle\rfloor-\lfloor a\langle -x\rangle\rfloor
$$
where $\langle x\rangle$ is the representative modulo one in $[0,1)$ and $c$ represents the cyclotomic action of $\gamma$ modulo $M=fp^R$. In this paragraph $c$ is a unit residue, distinct in role from complex conjugation. Put $F_R=\sum_{b\in(\mathbb Z/M)^\times}s(b/M)b^h\psi(b)$. Apply [the empty derivative formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/DerivativeCocycles.lean#L237-L244) and reindex the second term by $b\mapsto cb$. This gives
$$
 c^h\psi(c)\widetilde\kappa_\varnothing(\tau)
 =(\eta(\gamma)-1)F_R\quad\text{in }O/p^R .
$$
The same [weighted identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Cyclotomic/Kolyvagin/DerivativeCocycles.lean#L365-L377) precedes use of the zero condition. Reducing the identity to precision $m$ and cancelling the unit gives $F_R\equiv0\bmod p^m$.

For the comparison with the Bernoulli expression, sharpen congruence (4) of the signed calculation at level $M=fp^R$ for odd $p$. Keep its notation $b,y,j_b,e_b$ with $ay=b+Mj_b$.

* In the leading term, errors after the linear term have factors $M^{j-1}\binom{k-1}{j-1}/j$ for $j\ge2$. They lie in $p^R\mathbb Z_p$ since $v_p(j)\le j-2$. The $B_1$ error contains $M/2$.
* The $B_2$ term has the factor $M(k-1)/12$ times $b^{k-2}-a^k y^{k-2}$. At three the latter difference is divisible by three since $a^2\equiv1\bmod3$. This recovers the possibly lost digit.
* Odd indices $j>1$ vanish. For even $j\ge4$ the coefficient includes $M^{j-1}\binom{k-1}{j-1}B_j/j$. Since $(j+1)!B_j$ is integral, its possible denominator costs at most $v_p((j+1)!)+v_p(j)\le j/2+(j/2-2)$. The factorial estimate follows by summing the geometric series for odd $p$ and using integrality. For $v=v_p(j)>0$ one has $j/2\ge3^v\ge v+2$.

Thus (4) holds modulo $p^R$, also for $f=1$ with the single Bernoulli value interpreted at one. Let $\Theta_{\psi,f}$ denote the character sum at its primitive modulus $f$. Changing variables by $b\mapsto ab\bmod M$ as in §6, keeping $\psi(a)$, now gives
$$
 -a^h\psi(a)F_R/2\equiv
 (1-a^k\psi(a))(1-p^h\psi(p))\Theta_{\psi,f}\pmod {p^R O}.
$$
Use $\psi(p)=0$ when $p\mid f$. Both multipliers on the right are units, proving $m\le v_p(\Theta_{\psi,f})$. Passage to modulus $N$ multiplies by Euler factors $1-q^h\psi(q)$ at $q\mid N$ absent from $f$, all integral. This proves (7).

## 5. Exact scope at the release consumer

At any odd prime $p\nmid n$, $\ell_{\mathbb Z_p}S_{p,h}\le v_p(D)$ for the signed lattice index $D$. Indeed the unramified splitting ring separates the characters and preserves length. On each character the index contribution is $v_p(\Theta_\psi)$ plus the valuation of the smoothing ideal. It is nonnegative by integrality of the product, even for a zero group with nonintegral eigenvalue. For characters satisfying $\bar\eta\ne1$ the smoothing ideal is the unit ideal in that component by the chosen $a$, taking a lift also prime to $N$. This accounts for all characters, including every prime with local invariants.

Over every finite set of eligible primes the sum weighted by $\log p$ for these components is at most $\log D$. This fits the exact [PrimeBound budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ZeroMemUnrHom.lean#L105-L111). Indeed for $b=\mathrm{bnd}(N,k)=16 N^{k+1} k!$ in [the release](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/GaloisLibrary/BernoulliNumbers/MapGenBChar.lean#L29-L31), §3 gives
$$
 D\le4Nk(k+1)!\,[4(k-1)!N^k]^{n/2}\le b^n.
$$
Each bracket and $4Nk(k+1)!$ is at most $b$ since $4N^k\ge k(k+1)$, and $1+n/2\le n$.

**Test of the local step.** Take $E=\mathbb Q(i)$, $N=4$, $h=4$, $p=5$ and the nontrivial character modulo four. Its parity is correct and $p\nmid n$. Locally $\psi$ is trivial, and $\lambda=\chi_5^{-4}\equiv1\bmod5$. Since $v_5(6^{-4}-1)=1$, the local invariants have length one. The coboundary in divisible coefficients of $1/25$ takes values in the $5$-torsion and is nonzero on a lift with cyclotomic value six. In the $5$-torsion it cannot be a coboundary, since the action there is trivial. It becomes a coboundary at depth two. This is a local counterexample to dropping the extra precision, without claiming any global class realizes it.

**Reproduction of the arithmetic checks.** Run [the precision checks](linear27.py) in the same directory as [the signed calculation](arithmetic27.py). They test 15,360 terms, including conductor one, and the local obstruction above. Another 162 tests check the weighted reindexing with nontrivial quadratic characters, including conductors divisible by the residue prime. They test neither duality nor the construction of the cocycles.

**Scope.** Under the derivative construction and the classical inputs above, this proves the aggregate PrimeBound on the original hypotheses. With §4 of the signed calculation it supplies the two quantitative branches entering [the minus estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/OddResidueBounds/ThmBcOfPsiBound.lean#L291-L295). It makes no claim of an exact order formula, a proof for the other sign, or a source predating the release. The finite precision descent and its use with the specific derivative construction remain to be formally checked.
