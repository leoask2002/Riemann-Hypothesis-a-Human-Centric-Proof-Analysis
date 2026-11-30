# Fermat’s Last Theorem through semistable modularity

**Target and cutoff.** Wiles’s Theorem 0.4 proves that every semistable elliptic curve over the rationals is modular. Theorem 0.5 deduces Fermat’s Last Theorem. Wiles announced a proof in June 1993 and subsequently found a gap in his Euler-system construction. His account dates the repair to September 1994. The Taylor–Wiles manuscript is dated 7 October 1994 and the two papers appeared together in 1995. We count material published before the repair. These ten units cover the main mathematical transitions of the corrected proof. Each pair identifies two earlier contributions and specifies what each contributes. [Wiles, introduction, Theorems 0.4–0.5 and account on pp. 449–454](https://www.wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf) · [Taylor and Wiles, dated manuscript, introduction and Theorem 1](https://virtualmath1.stanford.edu/~rltaylor/hecke.pdf)

**Proof spine.** For a hypothetical primitive solution with prime exponent at least five, form its semistable elliptic curve. Level lowering would send a modular representation of this curve to the zero space of weight-two cusp forms of level two. The remaining task is semistable modularity. Start with residual modularity at 3 or establish residual modularity at 5 by moving to another curve. Construct the map from a universal deformation ring to a Hecke algebra, prove the minimal case using auxiliary levels, then compare levels to reach the required lifts. This gives modularity of the original curve and hence the contradiction. The classical exponent-four and exponent-three cases and elementary exponent reduction complete the statement for all exponents. [Wiles, introduction and Chapters 1–5](https://annals.math.princeton.edu/1995/141-3/p01) · [Taylor and Wiles, minimal complete-intersection theorem](https://annals.math.princeton.edu/1995/141-3/p02)

### FL01 · Encode a Fermat solution in an elliptic curve

For a primitive solution to aᵖ + bᵖ = cᵖ, the model y² = x(x − aᵖ)(x + bᵖ), after customary normalization, carries arithmetic information about all three integers in its torsion and reduction. Wiles credits two different earlier uses of essentially this curve on p. 448. Its semistability makes the new modularity theorem applicable.

- [Explicit] Hellegouarch used elliptic curves attached to the Diophantine problem to investigate torsion and ramification. This is prior use of the arithmetic encoding itself. [Points d’ordre 2pʰ sur les courbes elliptiques (1975), pp. 253–263](https://doi.org/10.4064/aa-26-3-253-263)
- [Explicit] Frey used the exceptional reduction properties of a hypothetical Fermat curve to propose a conflict with modularity. This supplies the change from studying the curve to seeking a modular contradiction. [Links between stable elliptic curves and certain Diophantine equations (1986), pp. 1–40, scan](https://github.com/FrancescaRossi/frey/blob/master/Frey.pdf)

### FL02 · Lower the level until a modular form cannot exist

Under modularity, strip away the odd primes contributed by the putative Fermat solution from the level of its residual representation. The resulting weight-two cusp form would belong to S₂(Γ₀(2)) = 0. This entire conditional implication already existed when Wiles began.

- [Explicit] Serre formulated the level and weight expected for odd residual representations, and worked out the Fermat case. The predicted level gives a testable obstruction. [Sur les représentations modulaires de degré 2 (1987), §§4.1–4.2](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5835292064138487263_Serre_Repr.modulaires_Galois.pdf)
- [Explicit] Ribet proved the level-lowering result needed for this application and deduced the conditional Fermat implication. This supplies the theorem behind the prediction. [On modular representations arising from modular forms (1990), introduction and main theorem](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf)

### FL03 · Obtain residual modularity from solvable image at three

When the mod-three representation on E[3] is irreducible, the small image permits a weight-one argument followed by passage to a congruent modular representation. Wiles’s Theorem 5.1 and its application provide the starting point for lifting. The corresponding solvable-image shortcut is special to the choice of prime.

- [Explicit] Langlands used base change and descent for GL₂ to obtain automorphy for tetrahedral Artin representations. This supplies the earlier solvable-image case. [Base Change for GL(2) (1980), applications to Artin representations](https://publications.ias.edu/sites/default/files/base-change-for-gl2_rpl_2.pdf)
- [Explicit] Tunnell established the octahedral case, covering the additional projective image needed in the mod-three argument. [Artin’s conjecture for representations of octahedral type (1981), pp. 173–175](https://doi.org/10.1090/S0273-0979-1981-14936-3)

### FL04 · Represent permissible lifts by a universal ring

Fix a residual representation, determinant, ramification set and local conditions. A homomorphism from the corresponding universal ring R to an allowed coefficient ring now specifies a deformation up to the prescribed equivalence. Wiles uses different local conditions, including ordinary and finite-flat cases, to cover the semistable lifts (Chapter 1, §1).

- [Explicit] Mazur proved representability results for Galois deformations and treated ordinary deformation conditions. His universal ring turns a classification of lifts into a problem in commutative algebra. [Deforming Galois representations (1989), MSRI Publications 16](https://celebratio.org/Mazur_BC/article/1241/)
- [Explicit] Ramakrishna represented the deformation problem restricted to finite-flat group schemes and computed local structure under hypotheses used by Wiles. This covers another reduction type. Wiles records that he assigned this problem to Ramakrishna in 1989. [On a variation of Mazur’s deformation functor (1993), Theorems 1.1 and 4.2](https://numdam.org/item/CM_1993__87_3_269_0/)

### FL05 · Turn modular eigenvalues into a map from R to T

The Hecke algebra T records the operators acting on the relevant modular forms. Modular Galois representations have Frobenius traces equal to Hecke eigenvalues at good primes. Assembling these representations and checking the local conditions gives a surjection R → T. The difficult direction is proving that this map has zero kernel for the deformation problems at hand.

- [Explicit] Deligne attached ℓ-adic representations to higher-weight eigenforms, characterized at good primes by their Frobenius polynomials. This is the higher-weight part of the correspondence Wiles states in Theorem 0.1 alongside the weight-two Eichler–Shimura case. [Formes modulaires et représentations ℓ-adiques (1971), Bourbaki exposé 355, delivered 1969](https://www.numdam.org/item/SB_1968-1969__11__139_0/)
- [Explicit] Carayol studied the local behavior of representations attached to Hilbert modular forms at ramified places, relating their local parameters to the modular side. This supplies information needed beyond the good-prime trace identities. [Sur les représentations ℓ-adiques associées aux formes modulaires de Hilbert (1986), pp. 409–468](https://numdam.org/articles/10.24033/asens.1512/)

### FL06 · Measure deformations by a Selmer group

Infinitesimal deformations involve the adjoint action on infinitesimal matrices, subject to a local condition at every place. Wiles’s Proposition 1.2 identifies the dual of a cotangent module with a Selmer group. Theorem 2.17 translates the desired algebra comparison into a bound involving this group of global classes satisfying the local restrictions.

- [Explicit] Bloch and Kato constructed finite local cohomology conditions for motives. In Chapter 1 Wiles explicitly compares his conditions with theirs and uses their Proposition 3.8. [L-functions and Tamagawa numbers of motives (1990), §3](https://math.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf)
- [Explicit] Wiles cites Mazur and Tilouine’s Proposition 25 immediately before his Proposition 1.2. Their ordinary case, with restrictions on the residual characters, already gives the cohomological interpretation of the cotangent module. [Mazur–Tilouine, Représentations galoisiennes, différentielles de Kähler et « conjectures principales » (1990), Proposition 25](https://www.numdam.org/item/PMIHES_1990__71__65_0/)

### FL07 · Detect a complete intersection by a numerical comparison

At an augmentation T → O with kernel 𝔭, compare the length of 𝔭/𝔭² with the length of O/η, where η is the image of the annihilator of 𝔭. Under the hypotheses of Wiles’s appendix, equality characterizes a complete intersection in the Gorenstein case. The criterion lets arithmetic size bounds force a ring isomorphism. Wiles describes both sources of the idea on p. 451.

- [Explicit] Kunz used the distinction between almost complete intersections and Gorenstein rings to constrain local algebras. Wiles credits the paper with suggesting the congruence-side invariant used to test isomorphisms. [Almost complete intersections are not Gorenstein rings (1974), pp. 111–115](https://doi.org/10.1016/0021-8693(74)90025-8)
- [Explicit] Tilouine’s treatment of ordinary Hecke algebras used complete-intersection duality. Wiles identifies §6 as the place where he learned the equality in the complete-intersection direction, which he traces to Tate. His work uses the converse. [Théorie d’Iwasawa classique et de l’algèbre de Hecke ordinaire (1988), §6](https://www.numdam.org/item/CM_1988__65_3_265_0/)

### FL08 · Choose auxiliary levels and patch to prove the minimal case

For increasing n choose sets of primes q ≡ 1 mod pⁿ with suitable Frobenius conditions. The choices control a dual Selmer obstruction. At the resulting levels the diamond operators give extra group-algebra variables. Passing to compatible finite quotients and then taking a limit yields the minimal complete-intersection theorem. The auxiliary prime sets can change with n. The two older constructions below explain ingredients of the limit, and the exact varying-level patching argument is the new joint step.

- [Parallel] Iwasawa studied arithmetic modules across a fixed ℤℓ-extension using inverse limits and the completed group ring. Passing from finite levels to a module over a formal power-series ring is the precise parallel. His field tower supplies its own transition maps. [On ℤℓ-extensions of algebraic number fields (1973), pp. 246–326](https://annals.math.princeton.edu/1973/98-2/p04)
- [Explicit] Hida organized ordinary cusp-form congruences over a completed group algebra and studied the relation to finite-level Hecke modules. Wiles explicitly credits Hida’s ordinary theory as a power-series template and de Shalit’s subsequent input as the bridge to auxiliary primes. The second publication counted here is Hida’s. [Iwasawa modules attached to congruences of cusp forms (1986), pp. 231–273](https://www.numdam.org/item/?id=ASENS_1986_4_19_2_231_0)

### FL09 · Pass from minimal to larger ramification sets

An elliptic curve can impose more ramification than the residual representation requires. Wiles compares the change of the arithmetic bound and the modular congruence ideal when primes are admitted. This extends the lifting assertion from minimal deformation problems to the needed larger ones. His historical discussion on p. 450 credits both Hida and Ribet for the congruence theory used in developing the argument.

- [Explicit] Hida measured congruences between cusp forms through algebraic special values. The transferable result is that a modular congruence carries a quantitative arithmetic invariant. [Congruences of cusp forms and special values of their zeta functions (1981), pp. 225–261](https://geodesic.mathdoc.fr/item/IM_1981__63_142797/)
- [Explicit] Ribet developed congruence relations for modular forms across levels, detecting when systems of Hecke eigenvalues reappear in a different level. This gives the modular comparison in changing level. [Congruence relations between modular forms (1984), 1983 Warsaw congress, pp. 503–514](https://math.berkeley.edu/~ribet/Articles/icm.pdf)

### FL10 · Transfer modularity between two curves and two primes

In the remaining case Wiles chooses a curve E′ with E′[5] isomorphic to E[5] and E′[3] irreducible, with appropriate reduction. He proves E′ modular using 3. This makes the common mod-five representation modular, so lifting at 5 gives modularity of E. The genus-zero twist parametrizing the common five-torsion, rational specialization and checks of reduction are all essential (Chapter 5, proof of Theorem 5.2). The double application of lifting gives these older ingredients their new use.

- [Explicit] Mazur constructed twists of modular curves when studying rational isogenies of prime degree. Wiles identifies his reading of this construction in May 1993 as the trigger for the family preserving the five-torsion representation. [Rational isogenies of prime degree (1978), pp. 129–162](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf)
- [Explicit] Hilbert proved that irreducibility over a rational function field can persist under rational specialization. Wiles applies it to the degree-four cover encoding a rational three-isogeny, then uses a Frobenius condition and approximation to preserve local reduction. [Ueber die Irreducibilität ganzer rationaler Functionen (1892), pp. 104–129](https://doi.org/10.1515/CRLL.1892.110.104)
