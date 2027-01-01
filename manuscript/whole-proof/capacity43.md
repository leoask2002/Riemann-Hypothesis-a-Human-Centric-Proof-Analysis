# G31 and J20 · How many target directions can the column masses occupy?

[The pinned frame hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementFrameF.lean#L64-L99) give a dimension restriction in addition to [the simultaneous mass test](margins42.md). We can impose it without knowing the maps. It is exact for the complex matrix problem when each source is a line. It strictly improves the mean estimate in an integral Gaussian example. This is a deduction for review. It leaves the period construction, the shared arithmetic height conditions and the historical question about repeated lifts open.

## Removing unavailable directions

Keep the [original matrices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L168-L225), the labels of [Review 42](margins42.md) with the same height subtraction, and a common flag at the chosen place. There are $N$ source columns and $P$ target rows, including the $P-Q$ extra rows with label infinity. In adapted orthonormal bases a weighted column of label $x_j$ can have entries only in rows with $y_k\ge x_j$, by the [coordinate argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L62-L105) and [slope inclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean#L278-L306). Let $X(t),Y(t)$ count source and target labels **at most** $t$, without normalization. Include the empty prefix. Set
$$
 D=\max_t(Y(t)-X(t)), \qquad R=P-D.
$$
Include all finite labels as cuts. Extra infinite rows can also create a deficit if there are fewer columns than rows, so **include $+\infty$ as a final cut**. The joint matrix $F$ has rank at most $R$. Indeed the first $Y(t)$ rows have support on at most $X(t)$ columns. Conversely, match the smallest $R$ source labels in order to the largest $R$ targets. For every cut the number of retained targets up to it is at most $X(t)$, so the matching is allowed. This is a rank statement, with no assertion that a matching meets both error budgets.

**Reduction.** Delete the first $D$ target labels. The remaining labels are called $y'$. The frame inequalities for $F$ imply the same inequalities for a matrix with these reduced rows, keeping $P$ in the denominators. Indeed take a basis of the range adapted to its intersections with the descending target flag of rows above each threshold. Choose it orthonormal by extending from the smallest space. Assign its $r$ members in flag order to the largest $r$ of the original $P$ labels, the deepest members at the highest values. For every cut there are at most $P-Y(t)$ basis vectors in the corresponding upper tail. Thus a column supported above the cut stays above it. The range isometry preserves every column inner product and the nonzero spectrum of $FF^*$. Pad by $R-r$ zero rows. This operation concerns the complex matrices after use of the integral hypotheses. It need not preserve any prescribed row map over the number field.

## The test and the case of lines

If $R=0$, positive total energy is impossible. Otherwise pool the count increments $(n_i,p_i)$ for $x,y'$ in increasing label order by merging consecutive segments until the slopes $p_i/n_i$ strictly decrease. Use the upper concave hull, just as in [the earlier proof](margins42.md). Every prefix has at least as many columns as retained rows. The first pooled slope is therefore at most one, and $0\le p_i\le n_i$ throughout. Put $a_i=n_i/N$, **$b_i=p_i/P$**. In particular the latter sum to $R/P$. With $A=1/(1-e)$ and $B=1+\eta$, test
$$
 \left(\theta A+(1-\theta)B\right)
 \sum_{i:p_i>0}\frac{a_i b_i}{\theta b_i+(1-\theta)a_i}\ge1
 \qquad(0<\theta<1).
$$
This is necessary by applying the mass proof to the reduced matrix. Equivalently normalize the reduced row fractions by $R$ and use budget $BR/P$. Taking the limit at zero includes the rank constraint $BR\ge P$.

**Sufficiency for the complex relaxation with one column per source.** Here the weights are absorbed into the matrix. Only the label support and the two original quadratic inequalities are required. Consider masses $m_i\ge0$ summing to one on the positive blocks, zero elsewhere. The block costs are
$$
 N\sum_{p_i>0} m_i^2/n_i,\qquad P\sum_{p_i>0} m_i^2/p_i .
$$
The minimum of their weighted sum is the reciprocal of the sum in the test by Cauchy–Schwarz, attained with masses proportional to its summands. The componentwise upward closure of these two costs is closed and convex by compactness and convexity. Strict separation, including endpoint weights by continuity, gives **one** choice of masses meeting both budgets if the test passes.

In each positive block construct a $p\times n$ matrix with orthonormal rows, squared column norms $t=p/n$, and zeros below the required label cutoff. After any $k$ columns its partial frame operator will have $\lfloor kt\rfloor$ unit eigenvalues, one possible fractional eigenvalue $z=\{kt\}$, and otherwise zeros. Keep saturated directions fixed. If $z+t\le1$, add a column along the fractional direction, or a fresh coordinate if $z=0$. If $z+t>1$, use this direction and a fresh coordinate, with squared components
$$
 u=t-v,\qquad v=(z+t-1)/z .
$$
There is room since the final trace is $p$. The two-dimensional update of $\operatorname{diag}(z,0)$ has trace $z+t$ and determinant $zv=z+t-1$. Both components are nonnegative because $(1-z)(1-t)\ge0$. The eigenvalues are $1,z+t-1$. In the final basis list saturated directions in order of saturation. The first $\lfloor kt\rfloor$ rows vanish on every column after $k$. At a label cut with $k$ columns in the block the chord inequality puts at most $\lfloor kt\rfloor$ rows below or at that cut. This is exactly the support restriction. Ties have no internal cutoff.

Scale the block by $\sqrt{T m_i/p_i}$ with $T=(1-e)N$ and restore the zero rows. For lines the squared source error is the sum of squared deviations of the squared column norms from one. It is at most $T^2 A/N-2T+N=eN$. The row Gram squared trace is at most $BT^2/P$. This proves sufficiency in the stated relaxation.

**Why block size matters.** With only one source of dimension $N$, the two Gram matrices have identical nonzero spectra. The exact condition is instead $R\ge(1-e)N$ and $BR\ge P$, by the rank bound and Cauchy–Schwarz. Equal singular values on the allowed matching prove sufficiency, with $T=R$. Two equal-label lines into one row can have both errors zero. A single rank-two block cannot, because its kernel contributes at least one to the squared source error. Intermediate block sizes retain the necessary test above. No assumption of diagonal source Gram blocks is made for the original words.

## Strict improvement and two sharp error thresholds

Use $Z=\log4$, $N=P=Q=3$, floor zero and $x/Z=(0,1,1)$. Try $y/Z=(0,0,1)$. With $e=0$ and $\eta=1/2$, the original mass test admits column masses $(1/3,1/3,1/3)$ and row masses $(1/6,1/6,2/3)$. The separate rank test also passes, since $R=2$. After deletion only one low row remains. At most $1/3$ of the mass can enter it. Thus $B$ must be at least $3((1/3)^2+(2/3)^2)=5/3$, exceeding $3/2$.

With $B=3/2$ equality in the rank bound forces the two reduced row masses to be equal. The first column must carry at least half, so $A\ge3(1/4+2/16)=9/8$, or $e\ge1/9$. For $e=0$, rounding down at $0,Z$ shows that the target mean is at least **$2Z/3$**, versus $Z/3$ from the earlier mass test with a separate rank bound. Three zero labels would annihilate both high columns.

These bounds are attained under the frame hypotheses. Use the [Gaussian convention](margins42.md) over $\mathbb Q(i)$ with three standard integral source lines, target lattice $\mathbb Z[i]^3$, identity auxiliary coordinates, heights $0,-Z,-Z$, $s=2Z/3$, $u=Z/3$, $HH=s$, $\delta=0$. Diagonal target frames have label $2\log d$ at entry $d$ by the integral minor argument there. All maps below send the generator to the indicated coordinate vector and have the stated heights.

| Target frame | Images by axis number | Weights | Actual $e$ | Actual $\eta$ |
|---|---|---|---:|---:|
| $(1,2,2)$ | $1,2,3$ | $1,1,1$ | $0$ | $0$ |
| $(1,1,2)$ | $1,3,3$ | $1,1,1$ | $0$ | $2/3$ |
| $(1,1,2)$ | $1,3,3$ | $4/3,2/3,2/3$ | $1/9$ | $1/2$ |

## Earlier uses, and a numerical failure in one source

[King and Schnoor](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/178462/source0.tex#L466-L475) use successive partial spectra. In [their five-vector Naimark example](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/178462/source0.tex#L708-L728) the cleared spectra on the left are exactly those of the construction above with $n=5,p=3$, multiplied by five. They use these spectra to compute the complementary sequence. They credit earlier frame work. This is an application of the spectral calculation only.

A separate [display of the vectors](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/178462/source0.tex#L514-L540) in version 1 fails its stated unit norm condition. The last two columns have squared norm $61/36$. Keeping the signs and replacing their second-row magnitudes $\sqrt{5}/\sqrt{6}$ by $\sqrt{5}/6$ is **our repair**. It gives unit columns, frame operator $(5/3)I$, and the stated prefix spectra. The [checks](capacity43.py) independently compute the characteristic data of the repaired Gram matrix and its complement. The printed matrix is retained as a failed test.

[Mare](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182674/source0.tex#L205-L215) passes between prescribed squared column lengths and projection diagonals. [The four-coordinate application](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/182674/source0.tex#L531-L548) isolates a forced unit coordinate and derives a constant-diagonal rank-one block. Neither paper supplies the nested slope supports or the two arithmetic error budgets.

[Yang](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/194227/source0.tex#L679-L690) uses a tensor realization to [identify a nonzero global lift by local data](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/194227/source0.tex#L902-L924), assuming the relevant compatibility and factorization. [Aubert](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197233/source0.tex#L879-L893) uses first occurrence in a Witt tower to [identify the support in a specialized family](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/3b9207c03d9dc146f393f68bcb683bbc4583979a/editable-corpus/sources/197233/source0.tex#L895-L900). Changing the member of a tower or factoring one lift does not iterate the [weighted operator on successive spaces](geometry-twenty-three.md). Neither is a whole G31 precedent. The [comparison rows](capacity43-uses.csv) preserve both failures.
