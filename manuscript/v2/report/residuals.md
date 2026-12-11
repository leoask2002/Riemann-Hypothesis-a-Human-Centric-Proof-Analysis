# What the twelve outstanding entries actually require

The entries below are the complement of 60 locally derived operations and 28 locally derived connections. Six operations consist of five open mathematical tasks and one correction to the role of G07. All six connections here are open. Several address the same missing input. The classification in the third column asks only whether the earlier example performs the same kind of operation or preserves its reasoning on other objects. Follow the ID in the [operation map](../route/README.md) for exact release locations.

| ID | Earlier application and location | Transfer | Evidence still required on the original inputs |
|---|---|---|---|
| **G07** · Detect a class locally | Wiles takes a nonzero cohomology class, chooses a residual matrix detecting it and realizes the test by Frobenius. Repeating makes localization injective. [Wiles (1995), proof of Thm 3.1, pp. 522–524](https://annals.math.princeton.edu/1995/141-3/p01) | Same operation | The project wrapper consumes a supplied Galois estimate. It does not construct the required row. |
| **G08** · Control a strict kernel by duality | Wiles turns localization into a Selmer bound via Poitou–Tate. Validire identifies the relevant twisted wild kernel in a fixed field. [Validire (2009), §2 and Thm 3.1, pp. 445–446](https://www.numdam.org/article/JTNB_2009__21_2_439_0.pdf#page=8) | Same operation | Uniformly bound the surviving sign as the field pair, coefficient prime, depth and weight change. |
| **G13** · Use one integer at all primes | For any odd good prime r, the positive determinant of (r+1)I−Tᵣ bounds every primary part of rational torsion by divisibility. [Lui (2019), eq. and Algorithm 4.3.1](https://kevinlui.org/resources/thesis.pdf#page=40) | Same operation | Prove the analogous valuation bound for the actual strict length and admitted distinct witnesses at each prescribed separating element. |
| **G14** · Charge exceptions and the complement | On one discriminant interval, Ellenberg, Pierce and Wood split fields by the supply of small split primes. A worst-case charge covers exceptions and an improved bound covers the rest. [Ellenberg–Pierce–Wood (2016), §2.1, pp. 5–6](https://arxiv.org/pdf/1606.06103#page=5) | Same reasoning | Replace fixed torsion order and varying fields by the entire required sum over coefficient primes, characters, depths and weights. |
| **G17** · Choose a common arithmetic host | Poonen requires a single hypersurface to be smooth, to contain specified points and to meet the given variety smoothly. [Poonen (2002), Thms 1.3 and 3.3](https://math.mit.edu/~poonen/papers/bertini.pdf#page=10) | Same reasoning | At each required x the same eligible data must carry the arithmetic and geometric estimates. The eligible index may depend on x. |
| **G31** · Trade repeated multiplicity for cost | In CRT decoding every extra local order increases the guaranteed prime power while adding constraints to the very lattice used to bound size. The degree and multiplicities are chosen together. [Guruswami–Sahai–Sudan (2000), §3.2, Thm 3 and Fig. 1](https://people.csail.mit.edu/madhu/papers/2000/gss-conf.pdf#page=5) | Same reasoning | For the differentiated theta chain prove the gain, period comparison and signed cost on the same changing spaces. A power of one ideal does not do that. |
| **J09** · Carry the correct character to the conclusion | Ribet constructs an unramified extension from a modular congruence. For each eligible even k with p dividing Bₖ, the class-group conclusion is in the χ^(1−k) component. [Ribet (1976), §1, pp. 151–152](https://math.berkeley.edu/~ribet/Articles/invent_34.pdf#page=3) | Same reasoning | Nonvanishing in a specified component does not supply a uniform quantitative obstruction estimate for every required character. |
| **J12** · Set a threshold before choosing the data | Poonen proves restriction onto any finite subscheme of length b is surjective for degree d ≥ b−1. A bound b ≤ B gives one threshold B−1 for all such tests. [Poonen (2002), Lemma 2.1](https://math.mit.edu/~poonen/papers/bertini.pdf#page=3) | Same operation | Supply the analogous bounds before the field pair and coefficient primes are chosen. Constants depending on a fixed ambient variety may grow. |
| **J14** · Combine all costs on one scale | Ellenberg, Pierce and Wood add the bounds for both classes of fields on the same dyadic interval. A count of the exceptions becomes useful only after multiplication by a size bound. [Ellenberg–Pierce–Wood (2016), §2.1 and Lemma 3.1](https://arxiv.org/pdf/1606.06103#page=5) | Same reasoning | Bound the weighted sum over the full prime and weight ranges at the same scales. Rarity alone leaves depth uncontrolled. |
| **J16** · Prove simultaneous existence at late indices | Poonen proves positive limiting density in degree for combined local requirements. Removing a zero-density reducible locus still leaves a choice in every sufficiently large degree in the stated setting. [Poonen (2002), Thm 1.3, Prop. 2.7 and Thm 3.3](https://math.mit.edu/~poonen/papers/bertini.pdf#page=7) | Same reasoning | Establish both project thresholds and a nonempty intersection at a common index, with the whole interval covered. |
| **J18** · Get independent vectors on the actual grid | Zhang and Cheng compute the covolume of an integral kernel from its maximal minors and bound independent solutions in that same kernel. [Zhang–Cheng (2017), Thms 2.4, 2.6 and 2.7](https://arxiv.org/pdf/1707.05941#page=3) | Same operation | Identify the arithmetic grid with the period grid and compare its covolume and norms quantitatively. Weak separation is insufficient. |
| **J20** · Pass from local orders to a signed slope | Chen inserts local evaluation orders at several primes into the signed slope inequality for one global evaluation map. A contradiction to injectivity yields a containing hypersurface. [Chen (2012), Thm 3.1 and Prop. 3.4](https://webusers.imj-prg.fr/~huayi.chen/Recherche/effunifII.pdf#page=9) | Same operation | Keep identical periods, frames, metrics and word-dependent normalizations through the actual composite and its global height bound. |

## Quantifier check

Fix a primitive ψ, a sufficiently small positive ε and a frame factor $c\ge1$. The cited arithmetic construction uses an integer J fixed before the choice of arbitrarily late windows. In schematic form its requirement is

$$
\exists J\ \forall y\ \exists Z\ge y\ \forall x\in[Z,Z^{3/2}]\ \exists i\quad A(x,i)\land B(x,i).
$$

Here i includes the compatible scale and prime data. The two predicates summarize the admitted arithmetic and geometric hypotheses, not just membership of a prime in a congruence class. See [the precise data and dyadic tests](../notes/common-field-pages.md). Separate witnesses for A and B at the same x can be disjoint. Conversely the two-point example with costs (0,2) and (2,0) admits a good choice at each point but no fixed choice throughout. That example rules out an unjustified strengthening of the source requirement. It is not a counterexample to the required pointwise choice.

## Sufficient selection lemma

At each required x give the finite candidate set a probability measure. Suppose a geometric subset G has mass at least $a>0$. Write the normalized arithmetic cost as a sum of nonnegative weights times integer depths $D_i$. Any candidate-dependent upper weights $W_i$ suffice if

$$
\sum_i\sum_{k\ge1}\mathbb E[\mathbf1_G W_i\mathbf1_{D_i\ge k}]<a.
$$

The sum is the expectation of the weighted depth on G, with zero contribution outside. Expand each depth as a sum of indicators and use nonnegativity. If every geometric candidate cost at least one the expectation would be at least a. Thus a joint choice exists. The lemma must hold at every required point with the correct earlier choices fixed. A rare set of mass $1/N$ costing $N^2$ contributes mean N. Rarity cannot replace a bound on the depth. This lemma is our sufficient condition, not a claim that its hypotheses have been proved.

## The two strongest restricted comparisons

For the inherited conductor-301 cubic orientations over $\mathbb Q(\sqrt{-11})$, use the hypotheses and convention of [the auxiliary-prime proposition](../notes/trace-integer-primes.md) and [the amplification theorem and Corollaries 8–9](../notes/trace-integer-amplification.md). Take $0<\varepsilon<1/52$, $A\ge1$, and exclude primes 2, 3, 7, 11, 13 and 43.

- Fix a finite set of eligible coefficient primes in advance. On arbitrarily late windows, the argument covers every separating mark at even weights up to $Y^{401A}$ with $\ell-1\nmid 2h$. The selected windows depend on the list.
- Fix $0<\delta<1/2$. For all sufficiently large Y the stated pairs cover every ordinary Case I coefficient prime at eligible even weights up to $(\log\log Y)^{1/2-\delta}$, still with $\ell-1\nmid 2h$.

The first statement allows a long range for a preassigned list. The second covers all ordinary primes in a shorter range. Their union does not yield the full product of both ranges. The notes identify the additional twists, inherited families, fixed-field hypotheses and cases of failure. They are mathematical arguments submitted for review. The finite replay tests identities used in them.

## Three ways to settle a row

A historical theorem can supply the exact input after all its hypotheses are checked. A new derivation from dated inputs can supply the extension and must be credited as a new assembly. A direct proof of the fixed-character bound can bypass the original construction for the endpoint claim. In the last case the bypassed original rows retain their own status.
