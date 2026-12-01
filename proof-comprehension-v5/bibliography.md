# Notation and references

## Notation used across chapters

| Symbol | Meaning and scope |
| --- | --- |
| $\psi,\chi$ | The primitive target is fixed as $\psi$ during the construction. A general character $\chi$ in Chapter 5 can have a larger modulus than its conductor. |
| $\Lambda,F,G_\Lambda=G_F$ | The cyclic level of the target, its retained analytic family and their common real-valued sum. A subscript labels the sum being bounded. |
| $\Lambda_{\mathrm{vM}}(n)$ | The von Mangoldt arithmetic weight of $n$, supported on prime powers. It is a function on integers. |
| $x,Y,T$ in (1.3) | The running prime-sum scale, the beginning of a chosen good window, and an arbitrary lower threshold for its beginning. In Chapter 3, $T$ instead denotes a selected set of classes. |
| $\beta,\theta,\varepsilon$ | The real part of a proposed zero, an exponent strictly below it, and the small loss parameter for the geometric construction. |
| $H,A_0$ | Chapter 2 uses $H$ for an arithmetic host. Chapter 3 averages over the translation subgroup $A_0$. In the finite-group lemma of Chapter 6, $H$ denotes an arbitrary subgroup. |
| $u,\sigma,k$ | Logarithmic scale, real coordinate of a transform center and order of differentiation in Chapter 4. In Chapter 2, $\kappa=c^{1/\nu}$ denotes the rescaling factor in $x=\kappa z$. Chapter 3 uses $k$ for the auxiliary rank. |
| $1-s,\psi^{-1}$ | The reflected argument and inverse primitive character in the functional equation. |

The theorem identifiers G1–G8, the A-series results and the appendix identifiers refer to results within this edition. The printed arguments use the named specialist results at their stated interfaces. Appendix F describes how to find their full formalizations offline.

## The release and its interpretation

- **Levent Alpöge.** Announcement of the proof with Claude, November 2026. The first page gives the author's account of the Stepanov analogy and the length of the chain; the propositions used in this exposition are pinned to revision 40e56ba of the formal release. [Announcement](https://alpo.ge/remark.pdf) · [Formal statements](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Statements.lean) · [Five exported proof terms](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Main.lean)
- **Lean FRO and Mathlib Initiative; Andrew Sutherland.** The joint assessment concerns the classical RH statement. The MIT record distinguishes compilation, axiom inspection, independent kernel checks and statement matching for the five targets. [Joint assessment, 21 November 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Independent verification record, 24 November 2026](https://math.mit.edu/~drew/grh/)
- **Robin Zhang; ordinary-zeta working paper hosted by Michael Rubinstein.** Zhang's note is useful for proposed historical attributions. The second paper treats ordinary $\zeta$ in detail and identifies the arithmetic inequalities imported into its prose derivation. Their status and scope matter when using them alongside a declaration from the release. [Zhang, preliminary historical note](https://www.ihes.fr/~rzhang/files/GRH%20note.pdf) · [Ordinary-zeta paper, version 2](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf)

## Selected mathematical sources

- **S. A. Stepanov.** “On the number of points of a hyperelliptic curve over a finite prime field” (1969). Read with Chapter 3 for the original setting of the multiplicity argument. [Original paper](https://www.mathnet.ru/eng/im2197)
- **Bruce Ferrero and Lawrence C. Washington.** Their theorem on the Iwasawa $\mu$-invariant for abelian fields supplies context for the tower bound in Appendix B.6. **Sug Woo Shin** gives the distinct Galois-representation comparison discussed in Chapter 2. [Ferrero and Washington (1979)](https://doi.org/10.2307/1971116) · [Shin, *Galois representations arising from some compact Shimura varieties* (2011)](https://annals.math.princeton.edu/2011/173-3/p09)
- **Wee Teck Gan, Yannan Qiu and Shuichiro Takeda.** Their regularized Siegel–Weil and Rallis formulas provide a reference for the role of normalization and terms of an Eisenstein family in a period comparison. The actual comparison for this release is linked at the point of use. [Original paper](https://arxiv.org/abs/1207.4709)
- **Jerzy Kaczorowski and János Pintz; Jan-Christoph Schlage-Puchta.** These papers make different oscillation conclusions from hypotheses on analytic functions or their zeros. The distinction between a positive excursion and a large absolute excursion is used in Chapters 1 and 4. [Kaczorowski–Pintz, Theorem 1 and Corollary 1](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1986.Kaczorowski_1.pdf) · [Schlage-Puchta, Theorem 3](https://arxiv.org/abs/1912.00853)
- **Kevin S. McCurley.** An application of the functional equation in explicit analysis of Dirichlet $L$-functions. Compare the completed character and its dual with Chapter 5. [McCurley, §2 (1984)](https://www.ams.org/mcom/1984-42-165/S0025-5718-1984-0726004-6/S0025-5718-1984-0726004-6.pdf)

## Exposition and evidence about readers

- **Paul R. Halmos.** *How to Write Mathematics*. The discussion of audience and organization informed the decision to state the common window before constructing it. [Essay, §§4–6](https://sites.math.washington.edu/~lind/Resources/Halmos.pdf)
- **Donald E. Knuth, Tracy L. Larrabee and Paul M. Roberts.** *Mathematical Writing* (1989). The opening notes underpin the distinction between the character, its modulus and the scale parameters. [Author's edition](https://cs.stanford.edu/~knuth/klr.html)
- **Leslie Lamport.** *How to Write a 21st Century Proof*. The layered presentation informs the division between the inference in a chapter and the assumptions and source of a deferred result. [Author's manuscript](https://lamport.org/pubs/proof.pdf)
- **Keith Weber, Juan Pablo Mejía-Ramos and colleagues.** Interviews on mathematical reading and a model of proof comprehension motivate the worked variations and the distinction between understanding one step and understanding the whole argument. [Reading practices study](https://sites.math.rutgers.edu/~jpmejia/files/Weber_Mejia_%282011ESM%29.pdf) · [Proof-comprehension assessment model](https://doi.org/10.1007/s10649-011-9349-7)

## The earlier literature map alongside this manuscript

The project also examined spectral trace proposals, proportions of zeros on the line and fixed zero-free half-planes. These approaches have different targets and contribute comparisons in the introduction and afterword. A proportion of zeros on the line can approach one while still allowing exceptions. A zero-free region with boundary to the right of one half also leaves an intervening strip. These distinctions explain why these projects appear in the literature companion and do not supply (1.3). The discovery chronology further records exploratory directions whose final use changed. Twenty alternative methods and their precedents (workspace edition) · Twenty steps in the discovery chronology (workspace edition)

The complete precedent map groups 255 ideas into nine families and gives two earlier uses of each. A chapter refers to an earlier use when it clarifies an inference or an editorial choice. The map retains the full comparisons, including the cluster representatives, visual designs and decisions from the learning studies. Search all 255 ideas and their sources (workspace edition) · Sixteen fitted theorem clusters (workspace edition) · Study-by-study concordance (workspace edition)
