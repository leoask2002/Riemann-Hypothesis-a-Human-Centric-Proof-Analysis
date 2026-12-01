# Viazovska’s proof of sphere packing in eight dimensions (2016)

**Theorem.** The greatest density of a packing of congruent balls in eight-dimensional Euclidean space is π⁴/384. The E₈ lattice attains it. Normalize the lattice to covolume 1 and minimum distance √2. A packing ball then has radius 1/√2, giving volume (π⁴/24)(1/√2)⁸ = π⁴/384. The theorem bounds arbitrary packings. The uniqueness corollary concerns periodic packings, up to Euclidean isometry at fixed scale. The priority cutoff here is the first public preprint, 14 March 2016. Proposition numbers below refer to the journal version. [Viazovska, first public version (2016)](https://arxiv.org/abs/1603.04246v1) · [Viazovska, The sphere packing problem in dimension 8 (2017), Theorems 1–4](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n3-p07-nodoi.pdf)

**Proof spine.** EV01 gives sufficient inequalities for one radial function g and its Fourier transform. EV02 uses E₈ to predict where both must vanish. EV03 splits the construction into two Fourier eigenfunctions. EV04 and EV05 construct them independently. EV06 fixes their exceptional values and their relative scale. EV07 proves the inequalities at every required radius. EV08 turns the function back into a density theorem. [Viazovska, §§2, 4–5](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n3-p07-nodoi.pdf)

### EV01 · Reduce density to two sign inequalities

Seek a radial Schwartz function g with g(0) = ĝ(0) = 1, g(r) ≤ 0 for r ≥ √2, and ĝ(r) ≥ 0 everywhere. The Cohn–Elkies bound then applies. Poisson summation is the mechanism that compares the two signs across a periodic packing, and periodic packings approximate the optimum over all packings.

- [Explicit] Cohn and Elkies prove the Euclidean bound Viazovska states as Theorem 2 and use it to obtain numerical packing bounds, including one extremely close to E₈. [Cohn–Elkies, New upper bounds on sphere packings I (2003), Theorems 3.1–3.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n2-p09.pdf)
- [Direct] Delsarte, Goethals and Seidel bound the size of a spherical code by selecting a polynomial nonpositive on allowed inner products with nonnegative Gegenbauer coefficients. Its value at coincidence bounds the code size. [Delsarte–Goethals–Seidel, Spherical codes and designs (1977), Theorem 4.3](https://doi.org/10.1007/BF03187604)

### EV02 · Use equality to locate the required roots

Self-duality of E₈ identifies the sums of g and ĝ over the lattice. Their signs and common origin value force every other summand to vanish. At an interior zero of a differentiable function of fixed sign, its derivative vanishes too. Thus the nonzero shell radii √(2n) prescribe double zeros for n ≥ 2. At √2 the sign constraint for g starts, allowing a simple zero.

- [Explicit] Cohn–Elkies derive shell-root restrictions and force finitely many double roots in their auxiliary functions. Their Conjecture 8.1 predicts the complete root set of a sharp function. [Cohn–Elkies, New upper bounds on sphere packings I (2003), §§7–8](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n2-p09.pdf)
- [Direct] Cohn–Kumar construct auxiliary polynomials that agree with an energy and its derivative at the inner products of a sharp spherical configuration. This gives double contact at the allowed distances and equality in the energy bound. [Cohn–Kumar, Universally optimal distribution of points on spheres (2007), §§2.1, 5–6](https://www.ams.org/journals/jams/2007-20-01/S0894-0347-06-00546-7/S0894-0347-06-00546-7.pdf)

### EV03 · Split the transform into its two radial eigenspaces

Fourier transformation twice fixes radial Schwartz functions. Viazovska constructs a and b with â = a and b̂ = −b. Fourier transformation sends a complex Gaussian with parameter z in the upper half-plane to one with parameter −1/z and the corresponding power of z. The modular transformation thus acts on the integration variable in the formulas for a and b.

- [Direct] Cohn–Elkies use Fourier eigenfunctions built from Laguerre polynomials times Gaussians to search for extremal bounds. Their negative-eigenvalue construction for isodual lattices is explicit. [Cohn–Elkies, New upper bounds on sphere packings I (2003), §7, Proposition 7.1 and following construction](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n2-p09.pdf)
- [Parallel] Riemann applies the reciprocal-parameter transformation of the Gaussian theta sum inside an integral to derive the zeta functional equation. Viazovska transfers Gaussian inversion to individual radial functions using contour integrals. [Riemann, Über die Anzahl der Primzahlen (1859), theta-integral proof of the functional equation](https://web.williams.edu/Mathematics/sjmiller/public_html/1/addcomments/RiemannPaper_1859_EZeta.pdf)

### EV04 · Construct a Fourier eigenfunction of eigenvalue +1 from a quasimodular form

Viazovska builds φ₀ from E₂, E₄, E₆ and the modular discriminant. Its transformation under z ↦ −1/z has two explicit correction terms. Together with translations z ↦ z ± 1, those terms make the contour combination in (35) transform into itself. Decay at the cusps establishes the Schwartz estimates (Proposition 1).

- [Direct] Kaneko and Zagier use the controlled transformation law of the exceptional weight-two Eisenstein series and the graded ring of quasimodular forms to identify coefficients of a generalized Jacobi theta function. [Kaneko–Zagier, A generalized Jacobi theta function and quasimodular forms (1995), §1 and main theorem](https://people.mpim-bonn.mpg.de/zagier/files/progmath/129/165/fulltext.pdf)
- [Parallel] Ramanujan derives differential identities among his series P, Q and R (normalized E₂, E₄ and E₆) to obtain identities for arithmetic functions. Viazovska likewise rewrites combinations involving E₂ through modular derivatives in (30)–(31). [Ramanujan, On certain arithmetical functions (1916), pp. 159–184](https://ramanujan.sirinudi.org/Volumes/published/ram18.html)

### EV05 · Construct a Fourier eigenfunction of eigenvalue −1 at level two

The second input h is a weight −2 quotient of theta constants for Γ₀(2). Its translates under the inversion S and translation T produce three related functions. Their transformation identities give the minus sign when the Gaussian contours transform. Cusp estimates again give rapid decay (equations (42)–(52), Proposition 5).

- [Explicit] Mumford counts the zeros of theta functions on an elliptic curve. Viazovska invokes this result for nonvanishing of the denominator theta constant in the upper half-plane, restricting the poles of h to cusps. [Mumford, Tata Lectures on Theta I (1983), ch. I, Lemma 4.1](https://www.dam.brown.edu/people/mumford/alg_geom/papers/Tata1.pdf)
- [Parallel] Conway–Sloane transform the theta series of an odd unimodular lattice into the series of its shadow and expand both via theta constants to bound the minimum norm. Modular changes of variable relate auxiliary series with geometric constraints in both constructions. [Conway–Sloane, A note on optimal unimodular lattices (1998), eqs. (1)–(3)](https://neilsloane.com/doc/Me232.pdf)

### EV06 · Enforce the shell zeros and match the exceptional data

Beyond √2 the translated integrals yield a common factor sin²(πr²/2). Subtracting the growing terms of the integrands gives explicit polar terms and extends the formulas to 0 and √2. Propositions 4 and 8 determine g = (πi/8640)a + (i/(240π))b. In particular g(0) = ĝ(0) = 1, g′(√2) = −√2/60 and ĝ′(√2) = 0. These are interpolation conditions for this particular auxiliary function.

- [Direct] Carneiro–Vaaler use a sine squared factor multiplied by sums of simple and double poles to interpolate values and derivatives at integers in an extremal majorant. Viazovska’s nodes are equally spaced in squared radius. [Carneiro–Vaaler, Some extremal functions in Fourier analysis II (2010), eqs. (1.4)–(1.5)](https://arxiv.org/pdf/0809.4050)
- [Direct] Cohn–Elkies combine Fourier eigenfunctions and impose derivative and root conditions to obtain sign-controlled numerical packing bounds. Their finite construction prescribes a double root in the transform at the first contact radius. [Cohn–Elkies, New upper bounds on sphere packings I (2003), §7, construction following Proposition 7.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n2-p09.pdf)

### EV07 · Certify the signs on continuous ranges

After removing the nonnegative sine squared factor, g and ĝ have Laplace kernels A and B, respectively. The required signs follow from A(t) < 0 and B(t) > 0. Viazovska expands in e^(−π/t) for small t and e^(−πt) for large t, bounds the tails using modular Fourier coefficients and uses interval arithmetic for the inequalities. Figures 1–2 illustrate the estimates. The proof uses the bounds in (63)–(70).

- [Explicit] Bruinier gives a convergent expansion for Fourier coefficients of modular Poincaré series. Viazovska invokes Proposition 1.12 in deriving the effective coefficient bound (65) used for her tails. [Bruinier, Borcherds Products on O(2,l) and Chern Classes of Heegner Divisors (2002), Proposition 1.12](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/c-master.pdf)
- [Direct] Hales uses rigorous interval arithmetic to prove families of nonlinear inequalities over continuous domains in three-dimensional sphere packing. This establishes a precedent for the certification procedure on a different set of inequalities. [Hales, A proof of the Kepler conjecture (2005), §12, Remark 12.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n3-p01.pdf)

### EV08 · Attain the bound and identify the periodic equality case

Substitute the verified g into the packing bound. The result equals the density of the exhibited E₈ packing. Strict signs away from its shells restrict center differences in any extremal periodic packing. Cohn–Elkies’s equality argument then identifies the periodic configuration.

- [Explicit] Cohn–Elkies show conditionally that the sharp auxiliary function with precisely the conjectured roots implies periodic uniqueness in dimension eight. Viazovska proves their missing function exists. [Cohn–Elkies, New upper bounds on sphere packings I (2003), §8 following Conjecture 8.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n2-p09.pdf)
- [Parallel] Cohn–Kumar use quantitative near-equality constraints on vector lengths and lattice rigidity to identify the extremizer among lattices in dimensions eight and twenty-four. Their scope assumes a lattice competitor. [Cohn–Kumar, Optimality and uniqueness of the Leech lattice among lattices (2009), main results and proof outline](https://annals.math.princeton.edu/2009/170-3/p01)

**What remained new.** The earlier inequalities and equality conditions posed an explicit existence problem. Viazovska found two modular inputs whose transforms, zeros, normalization and global signs all work simultaneously. No earlier source cited here contains that auxiliary function. The general reconstruction of radial Schwartz functions from samples of a function, its transform and their derivatives was a later theorem. The 2016 result fixes the data for one packing certificate. [Viazovska, Theorem 4](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n3-p07-nodoi.pdf) · [Cohn–Kumar–Miller–Radchenko–Viazovska, Universal optimality of the E₈ and Leech lattices and interpolation formulas (2019 preprint)](https://arxiv.org/abs/1902.05438)
