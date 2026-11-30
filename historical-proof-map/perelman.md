# Perelman and the Poincaré conjecture

Every closed simply connected three-manifold is homeomorphic to the three-sphere. The proof studied here follows the finite-extinction route. Start Ricci flow from a smooth metric, control its high-curvature regions, cut along suitable necks when necessary, and recover the topology from the pieces that disappear. Perelman's third paper explains why this route suffices for Poincaré without classifying the entire long-time behavior of all flows. The cutoff for predecessors is November 2002, the earliest of the three preprints. [Entropy and noncollapsing (2002)](https://arxiv.org/html/math/0211159) · [Ricci flow with surgery (March 2003)](https://arxiv.org/pdf/math/0303109) · [Finite extinction (July 2003), Thm. 1.1 and Remark 1.4](https://arxiv.org/pdf/math/0307245)

### PE01 · Evolve a metric so curvature reveals topology

The equation ∂g/∂t = −2 Ric deforms a chosen metric intrinsically. The first paper's introduction sets out the program: understand the evolution and read the manifold's topology from its geometric models. Singularities are the obstacle in arbitrary initial metrics.

- [Explicit] Hamilton proved that a closed three-manifold starting with positive Ricci curvature evolves under normalized Ricci flow to a constant positive curvature metric. [Hamilton, Three-manifolds with positive Ricci curvature (1982), Thm. 1.1](https://math.cs.kitami-it.ac.jp/~kouno/paper/Hamilton1982.pdf)
- [Explicit] Hamilton used the curvature-operator evolution and a tensor maximum principle to obtain round geometry in four dimensions under a positivity condition. Perelman cites both papers in his opening account of the flow. [Hamilton, Four-manifolds with positive curvature operator (1986), opening theorem](https://doi.org/10.4310/jdg/1214440433)

### PE02 · Use a scale-sensitive monotone quantity

In paper I, §§3–8, entropy and reduced volume give two ways to compare the geometry at successive scales. Their monotonicity supplies bounds that remain meaningful after rescaling.

- [Explicit] Huisken integrated a backward Gaussian along a hypersurface evolving by mean curvature and used monotonicity to study singularities. Perelman explicitly compares reduced volume to this formula in §6.4, including the difference in monotonicity direction. [Huisken, Asymptotic behavior for singularities of the mean curvature flow (1990), §3](https://doi.org/10.4310/jdg/1214444099)
- [Direct] Hamilton integrated geometric energy densities against backward heat weights to obtain monotonicity formulas for parabolic flows, including harmonic map and Yang–Mills flow. He supplies another concrete use of the weighted-integral method. [Hamilton, Monotonicity formulas for parabolic flows on manifolds (1993), pp. 127–137](https://doi.org/10.4310/CAG.1993.v1.n1.a7)

### PE03 · Compare curvature or heat at different points and times

Paper I, §§6–9 integrates spacetime inequalities and derives a differential inequality for its conjugate heat equation. The signs and curvature terms change when the metric evolves.

- [Explicit] Li and Yau bounded a differential expression in log u for positive heat solutions, then integrated along spacetime paths to obtain a Harnack inequality. Perelman names this approach in the introduction to §9. [Li and Yau, On the parabolic kernel of the Schrödinger operator (1986)](https://doi.org/10.1007/BF02399203)
- [Explicit] Hamilton derived a differential Harnack inequality for Ricci flow with nonnegative curvature operator. Its trace controls positive-curvature ancient solutions in paper I, §11. [Hamilton, The Harnack estimate for the Ricci flow (1993), main theorem](https://doi.org/10.4310/jdg/1214453430)

### PE04 · Rescale a developing singularity and take a geometric limit

Paper I, introduction and §§11–12, studies curvature in successively smaller neighborhoods by magnifying the metric and rescaling time. Curvature and injectivity control let a pointed subsequence converge to an ancient model.

- [Explicit] Hamilton proved pointed smooth subsequential compactness for suitable Ricci flows under curvature and base-point injectivity hypotheses. Perelman identifies the missing lower bound when applying it at a general singularity. [Hamilton, A Compactness Property for Solutions of the Ricci Flow (1995), compactness theorem](https://www.jstor.org/stable/2375080)
- [Direct] Huisken used parabolic rescaling of mean-curvature singularities to extract self-similar limiting profiles under his hypotheses. The common operation is to classify a limiting evolution after magnification. [Huisken, Asymptotic behavior for singularities (1990), §§2–4](https://doi.org/10.4310/jdg/1214444099)

### PE05 · Supply noncollapsing when no injectivity bound is given

Paper I, Thm. 4.1 and §8, obtains κ-noncollapsing on the relevant finite scales for Ricci flows on closed manifolds. In the curvature-bounded balls covered by the theorem, volume is bounded below by κrⁿ. This supplies information needed to apply compactness. The two earlier works below clarify precisely where the deduction became new.

- [Parallel] Cheeger's finiteness theorem obtains geometric control in classes with curvature, diameter, and volume assumptions. It demonstrates the role of positive volume in preventing degeneration. The Ricci-flow conclusion derives local volume control from the evolution. [Cheeger, Finiteness Theorems for Riemannian Manifolds (1970), pp. 61–74](https://doi.org/10.2307/2373498)
- [Parallel] Hamilton's Ricci-flow compactness theorem assumes injectivity control at the base point. This is the hypothesis Perelman's argument enables after suitable scaling. Neither earlier paper establishes his general finite-time noncollapsing theorem. [Hamilton, A Compactness Property (1995)](https://www.jstor.org/stable/2375080)

### PE06 · Force a high-curvature limit to have nonnegative curvature

At large scalar curvature the negative part of the curvature tensor becomes relatively small in dimension three. Paper I uses this pinching in passing to its blow-up models. Here the original author explicitly identifies two earlier treatments of the same mathematical ingredient.

- [Explicit] Ivey derived the pinching estimate for the three-dimensional curvature eigenvalues. It restricts what can occur after magnification at high scalar curvature. [Ivey, Ricci solitons on compact three-manifolds (1993), pinching estimate](https://iveyt.people.charleston.edu/papers/Riccicpt3.pdf)
- [Explicit] Hamilton proved the three-dimensional curvature pinching statement in his singularity analysis. Perelman attributes the estimate to both authors in his introduction. [Hamilton, The formation of singularities in the Ricci flow (1995), curvature pinching in dimension three](https://intlpress.com/site/pub/files/_fulltext/journals/sdg/1993/0002/0001/SDG-1993-0002-0001-a002.pdf)

### PE07 · Identify necks, place caps, and restart

Paper II, §§1–5, controls the neighborhoods of high-curvature points using ancient noncollapsed models. Section 2 constructs the standard cap evolution, and §4 cuts sufficiently round necks and restarts the flow with caps. Each surgery removes a definite volume at its cutoff scale. Together with a lower scale bound on each bounded time interval, this prevents surgery times from accumulating there. Section 5 restores noncollapsing and the canonical-neighborhood estimates for the restarted flow. Section 6.1 records the resulting existence statement.

- [Explicit] Hamilton described Ricci flow surgery along cylindrical necks with caps in four dimensions under positive isotropic curvature. Perelman directly identifies the earlier procedure and pinpoints a justification his own treatment needs. [Hamilton, Four-manifolds with positive isotropic curvature (1997), §§4–5](https://www.intlpress.com/site/pub/files/_fulltext/journals/cag/1997/0005/0001/CAG-1997-0005-0001-a001.pdf)
- [Parallel] Milnor removed a standard embedded product neighborhood and glued back its complementary product to change topology in a controlled way. It is an earlier instance of cutting and replacing a standard local model. Curvature control through the restart is specific to geometric flow. [Milnor, A procedure for killing homotopy groups of differentiable manifolds (1961), surgery construction](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnorsurg.pdf)

### PE08 · Force extinction with a shrinking filling-area bound

In paper III, §1, Perelman invokes Serre to obtain a nontrivial relative homotopy class in the space of contractible loops of a non-aspherical manifold. He takes the supremum of the least filling-disk areas in each representing family and then the infimum over families. Lemma 1.2 bounds the upper rate of change of this width A by −2π − Rmin A/2, where Rmin is the minimum scalar curvature. Gauss–Bonnet supplies the constant term. Section 3 regularizes curve shortening for families containing nonimmersed curves. Almost distance-nonincreasing maps through surgery preserve the comparison for the relevant class (§1.3 and Remark 1.4). The scalar-curvature lower bound and an integrating factor would force A below zero if the flow persisted.

- [Explicit] Hamilton estimated least-area disks under Ricci flow. Perelman points to §11 of this paper for the area argument. [Hamilton, Non-singular solutions of the Ricci flow on three-manifolds (1999), §11](https://intlpress.com/site/pub/files/_fulltext/journals/cag/1999/0007/0004/CAG-1999-0007-0004-a002.pdf)
- [Explicit] Altschuler and Grayson used an extra ambient dimension to regularize curve shortening through singularities. Perelman credits this construction and adapts it to the loop families defining his area bound. These are two complementary inputs to extinction. [Altschuler and Grayson, Shortening space curves and flow through singularities (1992), pp. 283–298](https://research.ibm.com/publications/shortening-space-curves-and-flow-through-singularities)

### PE09 · Recover the original manifold from sphere cuts

Paper II records what a surgery or discarded component does to topology. For the finite-extinction route, the allowed factors are spherical space forms and S² × S¹ in the closed orientable case. The fundamental group of a connected sum is the free product of the factors' groups. Simple connectivity excludes S² × S¹ and forces each spherical quotient to have trivial deck group. A connected sum of copies of S³ is S³.

- [Explicit] Kneser established finiteness for essential sphere splittings of a closed three-manifold. Paper III, Remark 1.4, explains exactly when this theorem can be used, and gives an alternative for homotopy spheres. [Kneser, Geschlossene Flächen in dreidimensionalen Mannigfaltigkeiten (1929), pp. 248–260](https://gdz.sub.uni-goettingen.de/download/pdf/PPN37721857X_0038/LOG_0032.pdf)
- [Direct] Milnor proved uniqueness of the prime factors in the connected-sum decomposition of an oriented closed three-manifold. This makes the recovery of topology from sphere cuts precise in the same category. [Milnor, A Unique Decomposition Theorem for 3-Manifolds (1962), main theorem](https://doi.org/10.2307/2372800)

### What the comparison explains

The twice-credited Hamilton–Ivey pinching estimate is an actual inherited theorem. The two comparisons for noncollapsing have a different logical position. Earlier compactness theory tells the reader what lower bound would suffice. Perelman proves it is available. Classifying those two earlier papers as antecedents for the noncollapsing *proof itself* would reverse the dependency. The same distinction applies to having a surgical operation and proving that it can be iterated with uniform estimates.
