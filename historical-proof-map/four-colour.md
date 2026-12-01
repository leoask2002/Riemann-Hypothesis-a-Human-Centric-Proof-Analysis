# The original four-colour theorem

**Target and cutoff.** Every finite planar map admits a colouring of its regions with at most four colours, where regions sharing an edge receive different colours. Equivalently every finite loopless planar graph admits a proper four-colouring. Appel and Haken circulated their result in July 1976 and published the announcement that September. The detailed 1977 publication comprises Appel and Haken on discharging and Appel, Haken and Koch on reducibility. The nine units below use publications already available before the July announcement. Robertson, Sanders, Seymour and Thomas’s 1997 proof is a later redesign. [1976 announcement](https://doi.org/10.1090/S0002-9904-1976-14122-5) · [1977 Part I, §§1–3](https://doi.org/10.1215/ijm/1256049011) · [1977 Part II, Table U and reducibility](https://doi.org/10.1215/ijm/1256049012) · [1997 proof](https://doi.org/10.1006/jctb.1997.1750)

**Proof spine.** A smallest counterexample gives a triangulation with strong local restrictions. Euler’s formula supplies a positive total charge. Redistributing it according to local rules forces at least one configuration in the authors’ catalogue to occur. A separate boundary-colouring computation excludes each listed configuration from a smallest counterexample. The contradiction depends on the two arguments covering the very same catalogue. The original proof uses configurations of ring size at most 14. Part I describes a shift to hand enumeration for the final discharging work and machine computation for reducibility. [Appel and Haken, historical account and §§2–3](https://doi.org/10.1215/ijm/1256049011) · [Appel, Haken and Koch, Part II, pp. 491–567](https://doi.org/10.1215/ijm/1256049012)

### FC01 · Restrict a smallest counterexample

Add edges to triangulate a planar graph, or equivalently pass to the dual normal-map formulation. Choose a counterexample with as few vertices or regions as possible. Any valid procedure that colours a smaller object and restores the deleted part then excludes that local structure. Degree below five can be excluded. The culmination of Part I is a set of restrictions strong enough for the final case analysis.

- [Explicit] Kempe reduced to normal maps and used deletion and extension by induction. His valid low-degree cases already exclude two-, three- and four-sided regions from a smallest counterexample. [On the geographical problem of the four colours (1879), pp. 193–200](https://www.jstor.org/stable/2369235)
- [Explicit] Birkhoff used minimality to exclude configurations larger than a single face. His ring reductions show how boundary information can replace an entire region of the map. [The reducibility of maps (1913), pp. 115–128](https://doi.org/10.2307/2370276)

### FC02 · Convert Euler’s formula into a positive budget

For a triangulation of the sphere, 3F = 2E and V − E + F = 2 give Σᵥ(6 − deg(v)) = 12. Part I assigns 60(6 − deg(v)) to each vertex, for total 720. Positive residual charge somewhere is therefore compulsory. The factor 60 is convenient for the redistribution rules. Euler’s identity alone gives no particular reducible configuration.

- [Explicit] Kempe rewrote Euler’s formula in terms of face sizes to force a face with fewer than six neighbours. Appel and Haken explicitly use this version to initialize the charge. [On the geographical problem of the four colours (1879), low-degree count](https://www.jstor.org/stable/2369235)
- [Explicit] Lebesgue used degree and incidence counts derived from Euler’s formula to force local configurations of polygons. This shows how the same identity can control neighbourhoods richer than a single low-degree face. [Quelques conséquences simples de la formule d’Euler (1940), pp. 27–43](https://www.numdam.org/item/JMPA_1940_9_19_1-4_27_0/)

### FC03 · Replace one forced face by a list of forced neighbourhoods

An unavoidable family intersects every triangulation in the class under study. One can strengthen a crude family by replacing a member with a list of more specific local possibilities. The theorem requires an unavoidable family whose individual members can also be ruled out by colouring arguments.

- [Explicit] Wernicke proved that a normal planar map of minimum face size five contains a pentagon next to a pentagon or a hexagon. This is a forced list involving adjacency. [Über den kartographischen Vierfarbensatz (1904), pp. 413–426](https://geodesic.mathdoc.fr/item/MAN_1904__58_158130/)
- [Explicit] Franklin refined the alternatives to adjacent pentagons or a pentagon adjacent to at least two hexagons. His work also obtained a size bound for a possible counterexample. [The four color problem (1922), pp. 225–236](https://www.jstor.org/stable/2370527)

### FC04 · Redistribute charge by local rules

Each transfer subtracts a quantity from one vertex and gives it to another. The total stays fixed. Assume the listed configurations absent and use local cases to rule out every possible site of remaining positive charge. This contradicts FC02. Designing rules that force configurations amenable to the other half of the proof is the principal work in Part I.

- [Explicit] Heesch applied two stages of discharging to triangulations without vertices of degrees six or seven. His restricted proof forced one of twenty reducible configurations. Part I, pp. 432–433, explains the transfers. [Untersuchungen zum Vierfarbenproblem (1969), restricted triangulations](https://ci.nii.ac.jp/ncid/BA34821544)
- [Explicit] Haken modified Heesch’s discharging procedure to obtain a shorter proof for a restricted class of maps. Part I identifies this successful redesign as a step toward the general construction. [An existence theorem for planar maps (1973), pp. 180–184](https://doi.org/10.1016/0095-8956(73)90062-2)

### FC05 · Confine a colouring question to a boundary ring

Separate a local configuration from the rest of the map by its ring. Colourings of the exterior communicate with the interior through the boundary pattern. The cyclic order and the possible exterior two-colour connections constrain which interchanges are possible. Working with the interface makes finite enumeration feasible even when the exterior graph has no size bound.

- [Explicit] Birkhoff proved reducibility for short separating rings, including a five-ring with at least two regions on each side, and treated a special six-ring interior. The ring defines the common data for the two sides. [The reducibility of maps (1913), short-ring arguments](https://doi.org/10.2307/2370276)
- [Explicit] Bernhart analyzed the six-ring in minimal five-colour maps. This extends boundary-case analysis past the simplest rings and is the example cited in Part I, p. 431. [Six-rings in minimal five-color maps (1947), pp. 391–412](https://www.jstor.org/stable/2371861)

### FC06 · Recolour along a connected two-colour component

Interchanging two colours throughout a connected component of their induced subgraph preserves proper colouring. Which vertices on a boundary belong to the same component matters. Appel, Haken and Koch use these restrictions when testing whether an exterior colouring can be changed to fit a configuration.

- [Explicit] Kempe introduced the component interchange and used it successfully for a quadrilateral. His attempt to combine interchanges in the pentagon case contained an error. The valid elementary operation persisted. [On the geographical problem of the four colours (1879), quadrilateral and pentagon cases](https://www.jstor.org/stable/2369235)
- [Explicit] Heawood identified the interfering chain interchanges in Kempe’s argument and preserved the valid recolouring technique in proving five colours suffice. This gives both an application and a concrete restriction on composing operations. [Map-colour theorem (1890), pp. 332–338](https://books.google.com/books?id=OPjxAAAAMAAJ&pg=PA332)

### FC07 · Certify that a local configuration is reducible

Part II tests whether boundary states compatible with the exterior can be extended, after any necessary Kempe changes, through the configuration. D-reduction excludes a surviving obstruction by this procedure. C-reduction allows a verified smaller replacement that constrains the boundary states needing extension. A valid certificate excludes its configuration from every minimal counterexample containing it.

- [Explicit] Bernhart proved reducibility of a specific four-region edge configuration by examining its colouring possibilities. This is an earlier individual certificate with precisely the exclusion conclusion needed in the catalogue. [Another reducible edge configuration (1948), pp. 144–146](https://doi.org/10.2307/2371940)
- [Explicit] Heesch developed algorithmic reduction tests, including D- and C-reduction, for configurations described by their rings. Part I credits Heesch’s algorithms and explains the special cases his method could handle. [Untersuchungen zum Vierfarbenproblem (1969), reduction procedures](https://ci.nii.ac.jp/ncid/BA34821544)

### FC08 · Make exhaustive checks part of the proof

After a mathematical argument reduces the problem to finitely many local states, each accepted configuration requires an exhaustive check of the relevant states or a sound pruning of them. The 1977 proof puts the reducibility calculations on the computer and supplies the configuration list. The mathematical coverage of the list comes from Part I. This combination upgrades a finite computation to a statement about maps of arbitrary size.

- [Explicit] Heesch gave detailed algorithms for testing finite sets of boundary colourings. Appel and Haken, Part I, p. 431, identify his procedures as predecessors of the computerized reduction tests. The transfer here is the finite reduction algorithm. [Untersuchungen zum Vierfarbenproblem (1969), algorithms for reducibility](https://ci.nii.ac.jp/ncid/BA34821544)
- [Parallel] D. H. Lehmer, Emma Lehmer and Vandiver converted arithmetic criteria for Fermat’s Last Theorem into exhaustive computations for a bounded range of exponents. The shared inference requires a finite domain, a proved criterion and complete evaluation. Their conclusion retains the exponent bound. [An application of high-speed computing to Fermat’s Last Theorem (1954), pp. 25–33](https://doi.org/10.1073/pnas.40.1.25)

### FC09 · Match an unavoidable family to a family of exclusions

Suppose a smallest counterexample M exists. Part I supplies K in the catalogue occurring in M. Part II proves that every such K is reducible. The contradiction requires agreement on the actual configurations, their embeddings and their rings. The joint achievement was to construct a general catalogue satisfying both requirements and complete the checks for its members.

- [Explicit] Birkhoff proposed as one route to the theorem a collection of reducible configurations guaranteed to occur in every planar map. He proved individual reductions and stated the program. Appel and Haken recount it on p. 431. [The reducibility of maps (1913), program and examples](https://doi.org/10.2307/2370276)
- [Direct] Stromquist proved that every map with fewer than 52 vertices in his formulation contains a reducible configuration, hence is four-colourable. This is a completed instance of both halves for a class bounded in size. [The four-color theorem for small maps (1975), pp. 256–268](https://www.sciencedirect.com/science/article/pii/009589567590088X)
