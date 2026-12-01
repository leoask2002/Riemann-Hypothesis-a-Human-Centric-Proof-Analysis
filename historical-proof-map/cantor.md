# Cantor’s first proof of uncountability (1874)

**Theorem.** For every sequence of distinct real numbers and every nonempty open real interval, there is a point of the interval missing from the sequence. A sequence can contain every real algebraic number. Together the two facts give infinitely many transcendental numbers in every interval. The first assertion also rules out a bijection between the positive integers and any real interval of positive length. [Cantor, original paper (1874), pp. 258–262](https://jamesrmeyer.com/pdfs/cantor-1874-ueber-eine-eigenschaft-des-inbegriffes.pdf) · [English translation, §§1–2](https://uamte.math.byu.edu/~grant/courses/cantor1874.pdf)

**Proof spine.** CA01–CA03 enumerate the algebraic numbers. Independently, CA04–CA06 find a point missed by an arbitrary sequence. CA07 joins the branches. CA08 records Cantor’s final extension. The proof uses the order and completeness of the real line. The later proof by changing digits belongs to a different publication. The sources below all predate December 1873, when Cantor dated this paper. [Cantor, §§1–2 and concluding paragraph](https://uamte.math.byu.edu/~grant/courses/cantor1874.pdf)

### CA01 · Give each algebraic number a well-defined polynomial

Choose an irreducible integer polynomial with coprime coefficients and positive leading coefficient. Two such polynomials sharing a root coincide, since their greatest common divisor over the rationals has positive degree. Conjugate real roots can still share this polynomial.

- [Direct] Gauss’s integrality argument for polynomial factors underpins passage between rational factorization and primitive integer polynomials. [Gauss, Disquisitiones arithmeticae (1801), art. 42](https://edoc.hu-berlin.de/items/4a65bbe3-c434-4581-8d40-2c3b426d3cf2)
- [Parallel] Euclid identifies relatively prime representatives of a ratio by taking its least integer terms. The shared operation removes scalar redundancy, in his case for pairs of positive integers. [Euclid, Elements (c. 300 BCE), VII.20–22](https://mathcs.clarku.edu/~djoyce/java/elements/bookVII/propVII22.html)

### CA02 · Cut an infinite collection into finite layers

For degree n and coefficients a₀,…,aₙ, take the height H = n − 1 + Σ|aᵢ|. Fixing H bounds both n and all the coefficients. There are finitely many polynomial candidates and each has at most n real roots.

- [Direct] Farey fixes a maximum denominator and sorts the reduced fractions in the unit interval, obtaining a finite list on which to test a mediant relation. [Farey, On a Curious Property of Vulgar Fractions (1816), pp. 385–386](https://www.tandfonline.com/doi/abs/10.1080/14786441608628487)
- [Direct] Gauss bounds the coefficients of reduced definite binary quadratic forms of fixed determinant. The bounded integer search enumerates all reduced representatives for that determinant. [Gauss, Disquisitiones arithmeticae (1801), arts. 171–175](https://www.math.uni-bielefeld.de/~sieben/Disquisitiones.ocr.pdf)

### CA03 · Turn finite layers into one exhaustive sequence

Visit the nonempty heights in increasing order, listing their real roots in increasing numerical order within each height. Each number acquires a finite index because only finitely many entries precede its layer.

- [Direct] Stern generates successive finite rows of integers and proves that every ordered coprime pair occurs among the neighboring entries. This gives an exhaustive arrangement of rational data by stages. [Stern, Ueber eine zahlentheoretische Funktion (1858), §§5–8](https://gdz.sub.uni-goettingen.de/id/PPN243919689_0055?tify=%7B%22pages%22%3A%5B197%5D%7D)
- [Parallel] Galileo explicitly pairs each positive integer with its square and recovers the partner by the square root. This supplies the one-to-one indexing idea for a much simpler infinite class. [Galileo, Discorsi e dimostrazioni matematiche (1638), First Day, dialogue on squares](https://oll-resources.s3.us-east-2.amazonaws.com/oll3/store/titles/753/Galileo_0416_EBk_v6.0.pdf)

### CA04 · Choose the next interval using the proposed sequence

Take the first two listed points strictly inside the current interval, in order of appearance. Use the smaller and larger as the new endpoints. If fewer than two occur, any other interior point finishes the proof. Each successful step puts both endpoints of the new interval outside its interior.

- [Direct] Cauchy repeatedly subdivides a sign-changing interval and retains a smaller bracket to establish existence of a root. Function values select his endpoints. [Cauchy, Cours d’analyse (1821), Note III, pp. 460–462](https://www.e-rara.ch/zut/content/structure/8445462?lang=en)
- [Parallel] Sturm counts the roots between two endpoints by differences in sign variations. Its application to isolating roots permits discarding empty subintervals and retaining ones with a prescribed count. [Sturm, Mémoire sur la résolution des équations numériques (1835), introduction and first theorem](https://pnp.mathematik.uni-stuttgart.de/igt/eiserm/enseignement/Sturm-memoire-transcrit.pdf)

### CA05 · Obtain a real point from the nested intervals

If the construction runs forever, write A = sup aⱼ and B = inf bⱼ for the increasing left and decreasing right endpoints. Then A ≤ B. Every point of [A,B], even when A = B, lies strictly inside every earlier interval by strict nesting. Cantor needs no estimate forcing the interval lengths to zero.

- [Direct] Dedekind derives the existence of limits of bounded increasing quantities from cuts in the real numbers. Applying that result to each endpoint sequence supplies the completeness step. [Dedekind, Stetigkeit und irrationale Zahlen (1872), §VII](https://www.gutenberg.org/files/21016/21016-pdf.pdf)
- [Parallel] Cantor had constructed real numbers using fundamental sequences of rationals for his uniqueness argument for trigonometric series. This is a different implementation of the principle that limiting procedures define real numbers. [Cantor, Ueber die Ausdehnung eines Satzes aus der Theorie der trigonometrischen Reihen (1872), pp. 123–127](https://www.maths.tcd.ie/pub/HistMath/People/Cantor/Ausdehnung/)

### CA06 · Exclude each fixed index from the surviving set

All surviving interior points occur later in the list than the two points just selected, if they occur at all. Thus the k-th listed point lies outside the k-th open interval. Any point found in CA05 lies in that interval for every k and so differs from every listed entry.

- [Parallel] Euclid starts with any assigned finite collection of primes and produces a number with a prime factor outside the collection. Both proofs construct a witness against a proposed exhaustive collection. Euclid’s input is finite. [Euclid, Elements (c. 300 BCE), IX.20](https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html)
- [Parallel] Liouville builds a number with arbitrarily strong rational approximations. For each proposed finite algebraic degree, a sufficiently late approximation contradicts the lower bound for that degree. The shared quantifier pattern is a single witness defeating every fixed obstruction. [Liouville, Sur des classes très-étendues de quantités (1851), pp. 133–142](https://www.numdam.org/item/JMPA_1851_1_16__133_0.pdf)

### CA07 · Deduce transcendence inside every interval

Apply CA06 to the enumeration from CA03. Repeating the construction in disjoint subintervals yields infinitely many distinct transcendental witnesses. The freedom to start with any sequence is what also delivers uncountability.

- [Explicit] Cantor expressly credits Liouville with the transcendence result. Liouville’s approximation inequality and examples give another route to transcendental numbers. [Liouville, Sur des classes très-étendues de quantités (1851), pp. 133–142](https://www.numdam.org/item/JMPA_1851_1_16__133_0/)
- [Parallel] Hermite excludes every nonzero integer polynomial relation for the particular constant e by simultaneous approximation to exponentials. This is an earlier application of proving transcendence by excluding all such relations. [Hermite, Sur la fonction exponentielle (1873), four notes in Comptes rendus 77](https://www.e-rara.ch/zut/content/titleinfo/27940137)

### CA08 · Extend the exclusion to numbers represented by formulas

Cantor closes with rational functions with integer coefficients in a finite or countable family of linearly independent real numbers. Each expression uses finitely many indices and coefficients. Enumerate the expressions, omit undefined values and repetitions, and apply §2. The same finite-description argument also works without independence.

- [Explicit] Cantor identifies Minnigerode’s result for a finite family and a prescribed degree as a special case and identifies its Galois-theoretic proof. [Minnigerode, Bemerkung über irrationale Zahlen (1871), pp. 497–498](https://books.google.com/books?id=2TstAAAAIAAJ&pg=PA497)
- [Parallel] Wantzel translates ruler-and-compass constructions into successive quadratic equations and excludes some target lengths by algebraic degree. Both characterize what finite operations on given data can reach. The operations and obstruction differ. [Wantzel, Recherches sur les moyens de reconnaître si un problème de géométrie peut se résoudre avec la règle et le compas (1837), pp. 366–372](https://www.numdam.org/item/JMPA_1837_1_2__366_0.pdf)

**What remained new.** An enumeration supplies its own exclusion schedule. Strict nesting and completeness make all infinitely many exclusions hold at a single point. The two parallels for CA06 each prefigure only part of that move. Neither proves that an arbitrary proposed enumeration of an interval must miss a point. [Cantor, §2, pp. 260–261](https://uamte.math.byu.edu/~grant/courses/cantor1874.pdf)
