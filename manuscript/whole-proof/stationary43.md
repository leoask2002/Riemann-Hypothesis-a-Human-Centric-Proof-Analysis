# What equality of strict lengths forces

Apply [the three-page calculation](host43.md) on late host pages with fixed eligible primes and one positive weight. At two in the exceptional odd-weight case let $H_a$ be the strict group with divisible coefficients, and let $K_a$ be the kernel of restriction to the next page. It has order two. Its definition is unchanged if the next page is replaced by **any** later one. This follows by inclusion and equality of the computed orders. [Restriction to the full cyclotomic extension](dual43.md) is a different map.

For $b>a$ write $f:H_a\to H_b$. Then $f(H_a)\cap K_b=0$. Indeed a preimage of an element of this intersection restricts to zero at $b+1$, hence lies in $K_a$. Consequently $H_a/K_a\to H_b/K_b$ is injective and the missing length has an exact expression whenever $H_b$ is finite,
$$
 \ell(H_b)-\ell(H_a)=\ell\left(H_b/(f(H_a)+K_b)\right).
$$
For torsion of exponent dividing $2^j$, $j\ge1$, replace the image by $f(H_a[2^j])$ and the ambient group on the right by $H_b[2^j]$. Indeed $K_a$ and $K_b$ belong to both truncations at their respective pages. It would be unjustified to replace the truncated image by the torsion of the full image.

**Equality** of finite lengths therefore forces $H_b=f(H_a)\oplus K_b$. In particular a cyclic $H_b$ of order at least four forces a strict saving of at least one in length. The cyclic group of order two allows equality. If the same hypotheses hold at multiple weights and the upper groups are known, the quotient lengths, multiplied by $\log 2$, may be subtracted termwise from the upper dyadic charge. This requires actual information on the groups. It gives no unconditional further saving.

**Limit of this reasoning.** Take $H_a=\mathbb Z/4$, $H_b=(\mathbb Z/2)^2$, $f(x)=(x\bmod2,0)$ and restrict from $H_b$ by projecting onto its first coordinate. All three kernels have order two. The two groups have equal lengths but the first cannot embed into the second. Also $f(H_a[2])=0$ while $f(H_a)[2]$ has order two. This example concerns the group argument only. There is no assertion that an actual host realizes it.

[The finite check](stationary43.py) enumerates all homomorphisms between six small abelian groups and all choices of a two-element kernel upstairs disjoint from the image, conditional on an order-two kernel downstairs. It verifies the length comparison at each precision, the equality decomposition, and the cyclic restriction.
