# G14 and J14 · How many character estimates suffice across the whole weight interval?

[The weight-one calculation](orbits37.md) treated one branch at an interior odd prime. We extend the reduction to **both signs and every weight**, and count all pointwise tests at the exceptional outside primes together. This leaves one separate estimate, [CountI](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L48-L59), over arbitrary finite sets of outside primes. The last section gives an equivalent integer condition for that estimate.

## Representatives for the original host

Fix the [original character and host](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L148-L192). Write $q$ for the initial modulus, $U_N$ for the units modulo $N$ and $H$ for the host subgroup. Keep $t\ge2$ and the full Big condition. For the exterior estimates keep the two auxiliary prime restrictions of [SumOut](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/LayerLe.lean#L33-L38). For CountIV retain the indicated layer assumption with the same budget. Write $o$ for the order of the initial character, $a$ for the page, $N$ for the host level and $1\le e<t$. Let $\ell$ be odd. Use the splitting coefficients chosen in [sumIn](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean#L99-L118) or [sumOut](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L59-L83). The following number bounds the required representatives for a given weight.
$$
 2o\,R_\ell(a),\qquad R_\ell(a)=\sum_{j=0}^{a}\frac{\varphi(2^j)}{\operatorname{ord}_{2^j}\ell}.
$$
Use order one modulo one. The same list for each sign serves for all its weights, but the lengths may depend on the weight.

Indeed the [character family](g36.md) is the image of the product of the initial cyclic group of order $o$, the even characters on the page of order $2^a$ as a group, and the two auxiliary groups of quadratic characters. This follows by dualizing the map into the product of the four quotients whose kernels define the intersection. A character on the image extends to the finite product, first in all complex roots of unity. The individual factors have orders dividing $\varphi(N)$, so all their values are available in the splitting ring. The product presentation need not be injective.

The even page group is cyclic by the structure of the units modulo $2^{a+2}$. Its order-$2^j$ elements have local orbits of size $\operatorname{ord}_{2^j}\ell$ under coefficient conjugation. Move this factor to a representative and let the initial power move with it. For each resulting initial power exactly two of the four auxiliary choices give the required sign because both auxiliary primes are three modulo four. This proves the bound, even when the initial and page factors overlap. The two auxiliary choices can be selected separately for each sign.

**What a representative preserves.** The [coefficient proof](orbits37.md) works for each $e$. It preserves the non-infinity test and the normalized length on the original local subgroups. All [case tests](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/DirichletPrimeToLPartMulLPowerPart.lean#L207-L225) are invariant. In fact conjugation acts by a coprime power, preserving orders, conductor exponents, triviality, signs and the orders after taking local components or deleting the $\ell$-part. These operations commute with powering. For an orbit of a character of order $\ell^v m$ with $(m,\ell)=1$, the multiplier in sums is $\varphi(\ell^v)\operatorname{ord}_m\ell$. Count the distinct orbits in the image, discarding repeated representatives. Multiplying by the number of presentations would overcount.

At [the inside split](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean#L157-L189) take representatives also for the exceptional set Oset. Its test is invariant, and the union over weights has at most $q$ characters by the original conductor bound. For each such representative [CountIV](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/LayerLe.lean#L16-L20) controls **all** its weights together. Transport the entire sum, restore each orbit size, and charge this set once. The remaining weight-one tests and the Case II tests at larger weights need at most $2o(t-1)R_\ell(a)$ instances in total. The loss term in [the actual sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/FinalLe.lean#L235-L255) still counts characters with multiplicity.

**Exact count after the page contains the initial dyadic modulus.** Suppose $a+2\ge v_2(q)$. Remove the even dyadic factor of the initial character, leaving its component away from two times a sign character on the dyadic units. Write $w$ for the order of the first component and $2^\epsilon$ for the sign character order. The remaining cyclic group of order $T=\operatorname{lcm}(w,2^\epsilon)$ meets the even page group trivially. Indeed a power supported at two must kill the odd-modulus component, and to be even it must also kill the sign. Thus the product with the page and the two auxiliary factors is now direct. For either sign the exact orbit count is
$$
 2\sum_{b\mid T}\varphi(b)\sum_{j=0}^a
 \frac{\varphi(2^j)}
 {\varphi(\ell^{v_\ell(b)})\operatorname{ord}_{\operatorname{lcm}(2^j,b/\ell^{v_\ell(b)})}\ell}.
$$
There are $\varphi(b)\varphi(2^j)$ choices of the first two factors with the specified orders, each admitting two auxiliary choices. Their combined order is the lcm, possibly with an extra factor of two when that lcm is odd. Such a factor does not affect either denominator at an odd prime. Divide by the orbit size to obtain the formula. The two signs have equal counts even though they need not have equal lengths. For $T=5$, $\ell=3$, $a=23$ the count is **426** per sign, out of $5\cdot2^{24}$ characters of that sign.

**Earlier pages as well.** Put $I=\gcd(2^a,o/T)$, $L=\operatorname{lcm}(o,2^a)$ and $2^h=\gcd(o,2^a)/I$. Use the displayed count with $(h,L)$ in place of $(a,T)$ on any page. Indeed in the group generated by the initial character, the subgroup supported at two and even has order $o/T$. Both it and the even page group lie inside the cyclic group of even dyadic characters at their common level. Their intersection has order $I$. The generated group before the auxiliaries therefore has order $o2^a/I$, exponent $L$ and at most two generators. The finite abelian group structure theorem gives cyclic factors of orders $2^h$ and $L$. This change of coordinates need not preserve a specified sign formula. The two auxiliary choices per sign make that irrelevant to this count.

## A uniform bound for the outside exceptions

Write $V=\max(v_2(\ell-1),v_2(\ell+1))\ge2$. At $1\le j\le V$ the order modulo $2^j$ is one or two. At $j>V$ it is $2^{j-V}$. To check this, an odd exponent does not give one at such $j$, $v_2(\ell^2-1)=V+1$, and every subsequent squaring adds exactly one to that valuation. Thus
$$
 R_\ell(a)\le 1+a2^{V-1}.
$$
In particular the inside cost is at most linear in $a$ per weight, uniformly for the [fixed finite interior set](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/StmtFields.lean#L57-L67).

For [the outside pointwise branch](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L73-L119), a prime $\ell=2d+1$ occurs exactly at multiples of $d$ among the eligible weights, subject to its inclusion in the chosen outside set. Put $n=t-1\ge1$, $H_n=\sum_{i\le n}1/i$ and $J=\lfloor\log_2(n+1)\rfloor$. Across **all** those weights and primes, the following many pointwise tests suffice.
$$
  2o n\big[H_n+3aJH_{n+1}\big].
$$
To prove this, enlarge the sum to every integer $1\le d\le n$ and use $\lfloor n/d\rfloor\le n/d$. The larger 2-part of $d$ and $d+1$ equals $2^{V-1}$. For $1\le m\le n+1$,
$$
 \sum_{k=1}^m \frac{2^{v_2(k)}}{k}
 =\sum_{b=0}^{\lfloor\log_2m\rfloor}\ \sum_{\substack{u\le m/2^b\\u\ {\rm odd}}}\frac1u
 \le (J+1)H_m .
$$
Sum only over the even member of each consecutive pair. Even indices have $b\ge1$ and each such index $k$ occurs with weight at most $1/k+1/(k-1)\le3/k$. Hence the contribution is at most $3JH_{n+1}$, as asserted.

There is also a sharper estimate of the **cost in the original sum**, independent of the orbit calculation. Set $M=Nt$ and $K=\max(C_Z,C_2,C_3)$. In [the final bookkeeping](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/SumOut.lean#L166-L198), with its original estimates, one can replace the bound obtained from $2t$ exceptions at each weight by
$$
 n M^{C_1} + \frac{[U_N:H]}2 M^{3K}\sum_{\substack{1\le d\le n\\ 2d+1\ {\rm in\ the\ outside\ set}}}\lfloor n/d\rfloor
 \ \le\ n M^{C_1}+\tfrac12[U_N:H] M^{3K} n H_n .
$$
Indeed each sign has precisely half the characters by the auxiliary involution. At each exceptional prime the pointwise bound already includes $\log\ell$. At all other outside primes use the single aggregate Case I estimate for that weight. The inequality bounds the weighted character sum and hence the plus sum by the original reduction. No unproved estimate has been inserted.

## Case I as one integer at fixed host

Fix $\Omega$ as in the original Case I estimate. For every outside odd $\ell$, the orders of the host characters divide $\operatorname{lcm}(o,2^a,2)$, prime to $\ell$ by the definition of the interior set. Even if the **chosen splitting ring** has ramification, the character itself can be realized in the integers of the unramified extension generated by its values. By [coefficient independence](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/CoefIndep.lean#L68-L77), each finite normalized length is therefore a nonnegative integer. The same reasoning applies when the available coefficients contain only some characters. Embedding the values into a common splitting ring preserves distinct characters. Consequently the all-character sum in splitting coefficients is the largest one.

Assume finiteness separately, as in CountI. For a fixed weight let $A_{\ell,e}$ be zero outside Case I and otherwise the sum of the normalized lengths of the indicated sign in splitting coefficients. Then the exact Case I inequality for every finite prime set is equivalent to the existence of a positive integer $D_e$ satisfying
$$
 A_{\ell,e}\le v_\ell(D_e),\qquad \log D_e\le M^{C_1}.
$$
Each nonzero term costs at least $\log 3$ in a finite partial sum. Hence there can be only finitely many. The least integer for divisibility is the product with these exact exponents. Conversely take logarithms and restrict the sum to any finite set. This keeps the original constants and quantifiers for each weight. Multiplication over weights gives one integer of log size at most $n M^{C_1}$ for their total. That larger budget alone would not imply the same individual budget at each weight.

**A link to G13.** In [PropGK](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/UnitaryThreeGroups/KatoUse.lean#L36-L42), fix the kernel of index $m$ and a prime with an eligible GD witness. The character has order $m$ prime to $\ell$ by [GD](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/Counts.lean#L9-L22). Its image supplies all $m$-th roots, so [every coprime power](lift37.md) is present. Every local orbit has exactly $d_\ell=\operatorname{ord}_m\ell$ members. Thus the sum in the conclusion, when finite, is $d_\ell Z_\ell$ for an integer $Z_\ell\ge0$ obtained by adding one normalized length per orbit. For the actual common witness $D=|NN|$ and $\ell\ne p$ this forces
$$
 Z_\ell\le \lfloor 2v_\ell(D)/d_\ell\rfloor .
$$
If $m>1$ and the sum is positive, then $2v_\ell(D)\log\ell\ge d_\ell\log\ell\ge\log(m+1)$. At most $\lfloor2\log D/\log(m+1)\rfloor$ distinct eligible primes away from $p$ can contribute, even if eligibility and positivity are tested at different closures and coefficient rings at each prime. The same integer precedes all those choices. The local valuation bound is exact for the stated inequality. To attain a positive sum it is insufficient merely to divide $D$ when $d_\ell>2$ and the prime occurs just once.

These reductions leave the existence of the G13 witness, the cohomological estimates on representatives, the uniform Case I budget and the dyadic term to be established in the independent reconstruction. [The arithmetic replay](weights38.py) tests the finite group and budget calculations.
