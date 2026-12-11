# Exactly which inherited powers one original auxiliary prime can serve

Fix a primitive character $\chi$ of conductor $M=2^s m$, $m$ odd, and order $o$. Write $\chi=\chi_2\chi_m$ using the Chinese remainder theorem. Put $2^t=\operatorname{ord}(\chi_2(5))$ and $v=v_2(\operatorname{ord}\chi_m)$; the trivial character has order one. The cases $s\le2$ use $t=0$. Define

$$
S_0=\begin{cases}
  1,&t\le v,\\
  2^{\max(0,t-1)},&t>v .
 \end{cases}                                                          \tag{3}
$$

For an eligible first auxiliary prime $q\equiv3\bmod8$, the forced vanishing of the seed's Euler factor for $\chi^j$ asks that

$$
(\chi(q)^2)^j=\delta_{-p_K}(q).                \tag{4}
$$

Here one prescribes $\ell\mid q-1$ and $\ell$ is prime to the order of the target character. The same test holds for products of $\chi^j$ with the quadratic characters of $\sqrt2,\sqrt{-q},\sqrt{-d}$, evaluating their *primitive square* at $q$. Their admission and the weight parity are still imposed individually.

**Classification.**  One can select a single progression for $q$, compatible with the analytic prime pair, which covers exactly $o/S_0$ exponents modulo $o$ by (4). This is the maximum over all such choices of $q$ and both signs. On the optimal split progression the covered exponents are $0\bmod S_0$. If $S_0>1$, the optimal inert progression covers $S_0/2\bmod S_0$. The union of those two progressions covers all exponents that could pass (4) on *any* allowed progression. The two choices may require different analytic pairs. In particular the full family fits on one progression precisely when $t\le\max(v,1)$.

*Proof.* For $s\ge3$ the units modulo $2^s$ are $\{\pm1\}\times\langle5\rangle$; the order of $5$ is $2^{s-2}$ by $v_2(5^{2^j}-1)=j+2$. Every permitted residue $q\equiv3\bmod8$ has $-q=5^a\bmod 2^s$ for an odd $a$. Squaring cancels the sign-character factor. The odd component $\chi_m(q)$ independently ranges through the whole cyclic image of $\chi_m$. If $t\le v$, we can cancel the $5$-power contribution by prescribing a value in its 2-primary subgroup. If $t>v$, multiplying an element of order $2^t$ by one of strictly smaller 2-power order preserves that $2^t$ component. Squaring gives 2-primary order $S_0$; when $t=1$ it is one regardless of the sign. In both cases choose the odd-order part of $\chi_m(q)$ trivial. These choices minimize $\operatorname{ord}\chi(q)^2$ at $S_0$, which divides $o$. Independently impose the desired value of $\delta$ at the odd prime $p_K\nmid M$. The resulting unit class modulo $\operatorname{lcm}(8,M,p_K)$ can be used in first-stage prime selection together with all required powers of eligible coefficient primes coprime to that modulus.

For any fixed $q$, (4) picks out the kernel or a single coset of the homomorphism $j\mapsto(\chi(q)^2)^j$ on $\mathbb Z/o$. This proves the single-progression maximum. If $S_0>1$, the 2-primary component of $\chi(q)^2$ has order exactly $S_0$ for every allowed residue. A sign can match its $j$-th power only if $S_0/2\mid j$. The two optimal choices attain every such $j$; if $S_0=1$ the split choice attains all $j$. *Q.E.D.*
[Units modulo prime powers](https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf);
Two-stage selection with a prescribed unit class.

For example the primitive even order-eight character modulo 32 has $t=3,v=0$. One progression covers two of its eight powers, and two progressions together cover exactly four. Multiply instead by a primitive character of order eight modulo 17. Now $v=3$, and one progression covers all eight powers at the resulting conductor 544. Thus even conductors sharing the same component at two can behave differently. The classification concerns the forced Euler factor (4). Additional Bernoulli congruences, other modular systems and mark-dependent witnesses may succeed outside it.

There is a related limit as the real dyadic layer grows. On the even character group of modulus $2^k$, $k\ge3$, the evaluation map at any such $q$ is an isomorphism onto $\mu_{2^{k-2}}$, because $q$ is a generator modulo sign. For a fixed remaining character and a fixed sign, the equation for the square of its dyadic twist has either zero or exactly two solutions among those $2^{k-2}$ characters. The full growing family can therefore require a different construction even for prime pairs that serve all inherited powers of the original target. The enlarged-level argument of (1) avoids this constraint for a numerical comparison.
