# A single good prime tests the change of quantifiers

This is a deduction made in the audit. It tests [Corollary cor:main](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/195240/source0.tex#L291-L304) in the archived version of Alessandrì and Coppola, arXiv:2602.21047v3. It leaves the [norm identity](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/195240/source0.tex#L281-L289) and the one-place implication intact. In the [split-prime argument](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/195240/source0.tex#L312-L317) the place above the coefficient prime may depend on the reduction. The distinction matters even under the geometric hypotheses of the corollary.

**Claim.** For every integer $n\ge1$ there is a number field $K_n$ and a genus-three Jacobian $J$ of the stated type over $K_n$, with good reduction everywhere over 29, such that

$$
v_{29}\left(\gcd_{\mathfrak p\in\Sigma}\#J(k_{\mathfrak p})\right)=2n,\qquad
J'(K_n)[29]=0\quad\text{for every }J'\text{ isogenous over }K_n\text{ to }J .
$$

Here $\Sigma$ is exactly the set in the source. Thus even the prime supports can differ. We prove this using only a Frobenius at 71, its conjugates and good reduction. The [inertia argument](dual48.md) provides a separate check with different inputs.

## An action defined over a fixed field

Let $C:y^2=x^7-1$ denote the smooth projective curve over the rationals and $J$ its Jacobian. It has genus three and good reduction at 29 and 71. Indeed the polynomial is separable in both characteristics, the degree is odd and the double cover is tamely branched at infinity. Put $E=\mathbb Q(\zeta_7)$ and use $\alpha:(x,y)\mapsto(\zeta_7x,y)$ over E, acting by pushforward on divisor classes. Its quotient is the $y$-line. The sum of its seven powers factors as norm to the quotient followed by pullback, hence is zero on $J$. This embeds $E$ in the rational endomorphisms since $\Phi_7$ is irreducible. In particular its real cubic subfield $F$ satisfies the [definition of GL₂-type](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/195240/source0.tex#L177-L188) after any base change containing E.

The rational first homology is six dimensional and hence has rank one over E. Comparison with the Tate module and the six distinct roots of $\Phi_7$ modulo 29 split $T_{29}J$ into six free lines over $\mathbb Z_{29}$. Equivalently, use the integral idempotents from the powers of $\alpha$ with denominator 7. Index the lines by $1,\ldots,6$ using the seventh root $z\equiv7\bmod29$. The Galois group over E preserves each line. Automorphisms over the rationals permute the indices through all multiplications by units modulo 7. The three primes of $F$ above 29 group the lines into pairs $\{i,-i\}$.

## Computing one element of the image

Choose a prime of E above 71 at which $\zeta_7$ becomes 20. It has residue degree one. Let $\pi$ be an arithmetic Frobenius on the Tate module there, with eigenvalues $u_i$. Under good reduction it acts by raising point coordinates to the 71st power. For $s=0,\ldots,6$ the trace of $\alpha^s\pi$ is $72$ minus the fixed-point count. This is the curve trace formula, with degree 71 and simple fixed points because the differential of Frobenius vanishes. The action on the Tate module of the Jacobian has the same trace as pullback on first étale cohomology of the curve, by duality of the induced linear maps.

For a nonzero $x$ fixed in this twisted sense, $t=x^7$ belongs to $\mathbb F_{71}^\times$ and $t^{10}=20^{-s}$. Conversely all seven roots of any such $t$ work over the algebraic closure. Count $y$ in the ground field. The point at infinity contributes one, and $x=0$ contributes zero since $-1$ is a nonsquare.

| s | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed points | 64 | 85 | 99 | 43 | 57 | 57 | 99 |
| Trace | 8 | −13 | −27 | 29 | 15 | 15 | −27 |

Write the trace as $\sum_i z^{is}u_i$. With $z=645\bmod841$ apply the inverse Fourier matrix with entries $z^{-is}/7$. This gives

$$
(u_i)\equiv(445,4,478,206,228,329),\qquad
(u_i^{14})\equiv(463,30,376,376,59,289)\pmod{841}.
$$

[Direct enumeration](split48.py) also gives 64, 4,924 and 358,912 points on the untwisted curve over the first three extensions of the ground field, counting degree one. By the Newton identities and reciprocal symmetry the characteristic polynomial is
$$
X^6-8X^5-27X^4+720X^3-1917X^2-40328X+357911 .
$$
The computed linear factors give precisely this polynomial modulo 841. The paired products are 71 modulo 841. This second test checks polynomial consistency. Modulo 29 the factors have roots 14, 10 twice, 4, 3 and −4. The only roots with 14th power 1 are the simple roots 4 and −4, which lift uniquely to 4 and 228 modulo 841. They pair with each other since their product is 71 modulo 29. This independently suffices to recover the positive pair and both exact valuations. The repeated root alone does not uniquely specify its individual lifts. The twisted counts locate the entries on the six lines.

## Constructing the fields and proving the exact lower and upper bounds

Set $f_n=14\cdot29^{n-1}$ and $L_n=E(J[29^n])$. Modulo 29, $\pi^{14}$ acts by $(-,+,-,-,+,-)$. Raising to the power $29^{n-1}$ lifts these signs modulo $29^n$. Indeed if $a=\epsilon+29^j b$ with $\epsilon=\pm1$ and $j\ge1$, binomial expansion gives $a^{29}\equiv\epsilon+29^{j+1} b\bmod29^{j+2}$. For the two positive entries this proves exactly $v_{29}(u_i^{f_n}-1)=n$, since their first corrections are 1 and 2.

Let $H$ be the four sign patterns on the three pairs with an even number of negative pairs, acting modulo $29^n$. The extension $L_n$ is Galois over the rationals because $J$ is defined over the rationals and E is Galois. Conjugating $\pi^{f_n}$ rotates the singled-out positive pair through all three choices. These are the three nonidentity elements of H, so $H\subseteq\mathrm{Gal}(L_n/E)$. Define $K_n=L_n^H$. The image over $K_n$ on $J[29^n]$ is precisely H.

The Weil pairing pairs opposite lines, since $\alpha$ preserves the canonical polarization. Every element of H therefore has multiplier 1. In particular $K_n$ contains the $29^n$-th roots of unity, and all primes above 29 have absolute ramification index at least 28, excluding them from $\Sigma$. Over the other good primes, reduction identifies the prime-to-residue-characteristic torsion with that of the special fiber. Every member of H acts trivially on at least one pair. Each reduction thus has at least two independent fixed $29^n$-torsion generators.

For equality, 71 is unramified in $L_n$ by good reduction and unramifiedness in E. The residue degree in $K_n/E$ at our prime is the least $d>0$ with $\pi^d\in H$ on $J[29^n]$. Membership forces $71^d=1\bmod29^n$ by the Weil pairing. The order of 71 modulo 29 is 14 and $71^{14}=1+3\cdot29\bmod841$, so that order modulo $29^n$ is $f_n$. We already exhibited membership for $f_n$. This prime belongs to $\Sigma$. The order of the special fiber is $\prod_i(1-u_i^{f_n})$, with exactly two factors of valuation n and four units. This proves equality.

## Why changing the isogeny cannot restore a common point

Choose four elements of the Galois group over $K_n$ lifting H. Let D be the **sum** of their actions on $T_{29}J$. On each line there are two signs of each kind. Consequently $D\equiv0\bmod29$ and $\det(4I-D)$ is a 29-adic unit. A $K_n$-isogeny identifies the rational Tate modules and conjugates D, preserving this determinant on any isogenous variety. A rational point of order 29 would reduce the same operator $4I-D$ to a singular matrix on its 29-torsion, a contradiction. This works for isogenies of degree divisible by 29 as well.

The prime-to-29 conclusion for the supremum follows since torsion orders are positive integers bounded by reduction at the common prime over 71, so the supremum is a maximum. At the three rotated primes the fixed pairs differ. A minimum over reduction primes of a sum of nonnegative valuations cannot generally be replaced by the sum of their separate minima. The [inert specialization](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/195240/source0.tex#L319-L325) does not have this obstruction. The calculation concerns this archived comparison only. It gives no negative conclusion about the five Lean paths and makes no claim to priority.
