# How geometry bounds the prime sum

The arithmetic construction has kept our primitive character ψ inside a fixed level Λ. To reach the analytic criterion we need an upper bound for its real, centered prime sum, GΛ(x), throughout arbitrarily late windows. Geometry measures the excess of a weighted count along a chain of theta lifts over its predicted main term. How can an estimate of a count say anything about primes? Follow the same quantity under two descriptions. The geometric description limits its size. A finite Fourier identity reads the retained characters out of the arithmetic description. [Equality of the two main terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L11) · [Combined estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L12)

## Make two periods comparable

A theta lift transfers automorphic forms between groups in a dual pair. Its kernel is built by summing a test function over rational points. Integrating the kernel in one group variable gives a period, still a function of the other variable. Chaining lifts can accumulate divisibility, but it also accumulates costs in rank, denominator and lattice volume. Before putting either gain or cost into an inequality, the proof has to identify which period the two models are evaluating. [Sum over rational points](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/Divisors/HilbertNinetyQuotientHomEqIff.lean#L107) · [Model period](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean#L288) · [Alpöge’s account of the chain](https://alpo.ge/remark.pdf)

```mermaid
flowchart TD
    B["Hand in a test vector on side B"] --> R["Choose a convergent representative on B"]
    R --> Q["Project that representative to the common quotient"]
    A["Take any admissible vector on A"] --> M["Test equality of the two images"]
    Q --> M
    M -->|Equal| I["The A period equals a fixed scalar times the B period"]
```

Read the first arrow on side B. The replacement differs from the original by a finite sum of group-action differences. Passing to coinvariants identifies such differences with zero. Once the groups, measures and matching data are fixed, one nonzero scalar is chosen **before** any incoming vector. Its two factors have different sources. In the comparison of test-function models the matched image pairs form the graph of an equivariant linear map. The two kernel comparisons rule out a nonzero pair on either coordinate axis. Irreducibility and the countable-dimensional scalar lemma then force that map to be multiplication by one nonzero scalar s. At the model level the global integral identity supplies another normalization c. For a compatible A-vector the change of realization gives $I_A(Φ)=(cs)I_B(Φ₀)$ as functions. This single normalization survives linear combinations of test vectors. The Siegel–Weil special-value identity and the continued Eisenstein family are specialist inputs to the model comparison. [Full quantifier order](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/ThetaIntegralsAgree.lean#L36) · [Stability, irreducibility and the nonzero scalar](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/EqSmulOfStableGraph.lean#L36) · [Measure and domain transport and final multiplication](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedSquareThetaIntegralsEq.lean#L35) · [Use together with the Eisenstein input](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean#L561)

**Change a condition.** If basis vectors in a common plane were scaled separately by 1 and 2, their sum would map to $(1,2)$ in that basis. It could not be compared with $(1,1)$ by a single scalar. The uniformity just proved permits comparing a whole collection of period evaluations.

## Choose one grid, one family, then a host at each scale

```mermaid
flowchart TD
    P["Matched periods and separating tests"] --> E["Grid evaluations above one threshold"]
    L["Fitted coefficient and row functionals"] --> F["Row functionals above another threshold"]
    E --> C["Use the larger threshold for both"]
    F --> C
    C --> D["On the resulting extension assemble the definite-side data"]
    V["Covolume bound on compatible selections"] --> D
    N["Linked-bundle existence and membership"] --> D
```

The maximum works because the two grid statements hold at **every** sufficiently large parameter. For example, thresholds 8 and 11 allow the parameter 11. If the first statement only promised one unspecified good parameter and the second promised another, taking a maximum would give no common grid. On the chosen extension a compatible lift of each selected row supplies both pointwise and volume control. Two deeper ingredients provide the latter: a Chow-form comparison bounds an arithmetic self-intersection in terms of height, and an injection bounds small lattice elements by small sections. Existence of linked bundles is a separate input because bounds on an empty collection supply no example. Here *row functional* means a test on geometric data. The Galois row used to supply local and arithmetic inputs is a different object. [Compatibility of the two grid thresholds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean#L57) · [Selecting compatible rows for the volume estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/LinkedBundlesL3OfOpen.lean#L33) · [The three outputs and the source of the third](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MemberBundlesLargeUnramifiedExponents.lean#L43) · [Covolume consumer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean#L16)

```mermaid
flowchart TD
    W["Arithmetic host supply for the fixed target"] --> F["Choose one family and its choice data"]
    G["For fixed positive epsilon get the required size threshold"] --> F
    F --> X["Take an eligible scale x beyond all three thresholds"]
    X --> I["Select the index i furnished by geometry"]
    I --> J["Apply the arithmetic bound at this same index"]
    J --> C["Compare at one host and its finite set"]
```

One local calculation shows how divisibility can accrue. With $w^2=p$, the prescribed Frobenius congruence and the support of the coefficient rows in one coordinate make two cross-products coincide modulo w. Their difference is therefore divisible by w. In the metric comparison, an integral injection of operator norm at most C can increase a rank-r volume by at most $C^r$. Taking logarithms and dividing by rank gives a slope cost of $\log C$. The chain needs both the local gains and the accumulated costs. [Local divisibility proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CoarseMultiplicity/KeyMinorDvd.lean#L132) · [Injective map and covolume comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LatticeSlopes/LatticeSlopesProofs/SlopeInequality.lean#L111)

For an admissible ε the closure estimates give a size requirement K. The existence theorem, using the required host supply, gives a family F and choice data meeting K. Rank, divisibility and slope estimates now apply to these same data. Divisibility has two jobs. It enters the final package directly and enters the slope comparison together with the rank and size facts. For a given x the geometric condition provides an i. The arithmetic condition applies at every eligible i, so in particular at this one. The proof identifies the geometric finite set T with the host’s native set by membership in both directions. F stays fixed across its late windows. The selected i can change as x changes. [Order of the choices and reuse of divisibility](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/DesWin.lean#L23) · [Equality of finite sets and subgroup containment](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelGmLeOnFamilyScales.lean#L13) · [One index supplies both arguments](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L20)

## What chain length buys

A useful scale estimate can be obtained by ignoring small powers of x for one calculation. For a chain of length m, one normalized term costs about x/m, while a different term grows like m. If $m=x^a$, the exponent one must pay for the larger term is $\max(1-a,a)$. Here are three trials in those exponent units.

| Exponent a of the chain length | Cost exponent from x/m | Cost exponent from m | Larger cost exponent |
| --- | --- | --- | --- |
| ⅓ | ⅔ | ⅓ | ⅔ |
| ½ | ½ | ½ | ½ |
| ⅔ | ⅓ | ⅔ | ⅔ |

![The leading chain costs cross at length exponent one half.](../figures/chain-balance.svg)

**Read the crossing.** The worse of the two powers is the higher line at a given a. Moving a away from ½ in either direction raises that worse power. The source’s positive ε losses and rank conditions enter in the ledger below.

Both slopes meet at ½. The actual rank condition allows m between $\sqrt{x\delta_1}$ and twice that value, with $\delta_1=x^{-\varepsilon/8}$. The small downward shift makes its scale $x^{1/2-\varepsilon/16}$. The full estimate pays for this and the other parameters explicitly. The table explains the leading power while the ledger below records what is actually proved. [Three rank constraints](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean#L28) · [Exact bracket before normalization](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L133)

## Average the excess and keep the survivors

The geometry gives an upper bound for each excess after reindexing both main terms by exact finite equivalences. This equality is essential. Subtracting two different main terms would introduce the unknown difference between them. For an unramified prime p outside the excluded set and different from the distinguished prime, the normalized Fourier sum over **all** additive characters, with weights $\overline{\eta(g)}$ times the primitive value at $p^j$, equals 2 if $j\operatorname{Frob}_p=g$ and 0 otherwise, for $j\ge1$. The normalizing denominator counts the geometric test classes. Separate formulas handle the ramified contributions. This identity connects the geometric count of a class to the arithmetic sum. [Equality of the two main terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L11) · [Unramified identity](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L42) · [A ramified term below the truncation bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean#L18)

```mermaid
flowchart TD
    A["Average over the translation subgroup"] --> R["Restrict each character to the subgroup"]
    R -->|Nontrivial| Z["Its average vanishes"]
    R -->|Trivial| S["It survives the average"]
    S --> K["Retained characters give the fixed level sum"]
    S --> U["Other survivors need the host estimate"]
```

For a concrete picture, take the ambient group $\mathbb Z/6$ and average over $\{0,2,4\}$. The rth character has value $e^{2\pi i rj/6}$ at j. For $r=1$ the three values are the three cube roots of unity and their sum is zero. For $r=3$ the values are $1,1,1$. This character alternates signs on the ambient group and still survives subgroup averaging. If a model keeps only the trivial character, $r=3$ exemplifies a surviving discarded term. In the proof the fixed level determines the retained set. The sum Σ of norms of the other survivors is at most $4o\,x^{1/2+\varepsilon}$, where o is fixed with the level. The arithmetic host supplies the bound on each term. [The subgroup sum after translation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L56) · [Discarded characters](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/SigALe.lean#L38)

**Change the subgroup.** For $\{0,3\}$ the test is $1+(-1)^r$. The surviving r are 0, 2 and 4. This time r = 3 disappears. The extra host estimate is needed precisely for survivors outside the retained set on the actual subgroup.

## Pay the losses and hand the bound to analysis

Let $n$ be the size of the host group, $u=|T|$, $v=|T_2|$, and let b be the positive weight scale. Dividing the geometric error bracket B by $Q=umb$ leaves four terms. Write $a_E$ for the size parameter and k for the auxiliary rank parameter **in this bracket**. On a sufficiently late window the size assumptions include $n/u\le2x^{\varepsilon/8}$, $x^{1/2-\varepsilon}\le m\le x^{1/2+\varepsilon/2}$, $v\le n$ and $\delta=v/n\ge x^{-\varepsilon}$. The geometric cost factor is $x^{C_*\varepsilon}$, with $C_*=e_D+e_L+3$. The source size conditions give the following ledger. [Unnormalized bracket](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L133) · [Arithmetic verification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507)

| Term in B/Q | Upper bound | Where the leading cost comes from |
| --- | --- | --- |
| $a_E/(mb)$ | $2x^{1/2+\varepsilon}$ | The size bound $a_E\le2xb$ leaves $2x/m$. |
| $a_E m/(bk)$ | $2$ | The rank condition $xm\le k$ absorbs the numerator. |
| $2(n/u)mx^\varepsilon$ | $4x^{1/2+13\varepsilon/8}$ | The losses in $n/u$, m and the weight sum to $1/8+1/2+1$. |
| $(v/u)(k/n^2)x^{2\varepsilon}$ | $2x^{1/2+9\varepsilon/8}$ | Use $v\le n$ and the saving $k/n^2\le x^{1/2-\varepsilon}$. |

The coefficients sum to 10. Put $G=G_\Lambda(x)-\Sigma$ and $\delta=v/n>0$. The averaged geometric inequality has the form

$$
Q\frac{\delta}{2}\bigl(G-4x^{1/2+\varepsilon}\bigr)\le x^{C_*\varepsilon}B+2Q/x.
$$

```mermaid
flowchart TD
    B["Four normalized errors total at most 10 times their largest scale"] --> D["Divide by the positive density"]
    D --> M["Restore the evaluation-point error"]
    M --> S["Absorb the coefficient 26 at sufficiently large x"]
    S --> R["Restore the discarded character sum"]
    R --> O["Upper bound at exponent one half plus nine epsilon"]
```

The density can be as small as $x^{-\varepsilon}$. Dividing costs one ε, changing $13/8$ to $21/8$. The factor 2 and the term $2/x\le1$ take the coefficient from 10 to 22. Restoring the evaluation-point error takes it to 26. Once $26\le x^{3\varepsilon/8}$ this proves $G\le x^{1/2+(C_*+3)\varepsilon}$. Finally restore Σ and take x large enough that $1+4o\le x^\varepsilon$. The result is

$$
G_\Lambda(x)\le x^{1/2+(e_D+e_L+7)\varepsilon}=x^{1/2+9\varepsilon},\qquad (e_D,e_L)=(2,0).
$$

The number 4 inside the averaged inequality comes from moving evaluation points; the $4o$ in the last step counts the possible surviving terms. They pay for different operations. [Averaging inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L283) · [Density and exponent arithmetic](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L551) · [Final absorption](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L61) · [The values of the exponents](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean#L50)

**Hand the result on.** For every requested late start the fixed family gives a whole good window. At each point past the common threshold the two input predicates meet at the same host, and the one-sided bound above holds there. Given a hypothetical zero with real part β above ½, choose $½<\theta<\min(\beta,1)$ and admissible $0<\varepsilon<(\theta-½)/9$ before requesting the family. On its sufficiently late windows $G_\Lambda(x)\le x^\theta$. The analytic criterion can now rule out the proposed zero. Once the right half-plane is established for primitive characters, the final deductions pass through conductor and reflection. [One index per scale and the maximum of thresholds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/WindowInequalityOfArtinInputs.lean#L17) · [Use for each character](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/ZeroFreeAllOfTopG.lean#L26)

**Reconstruct the junction.** Imagine that the geometric error is excellent at every even host index and the discarded-character estimate holds only at odd indices. Both statements can be true at every scale, while the displayed bound remains unproved. The actual theorem closes this gap by applying the arithmetic condition at the geometry-selected i. Returning to that choice in the third diagram reconstructs the part of the argument that a numerical exponent alone conceals.

**Follow the derivation further.** Open the common-family and error calculation for the four normalized terms and the final loss. Detailed derivation (workspace edition) Open the theta-period argument for the proof that one scalar works for all compatible vectors. Companion derivation (workspace edition)
