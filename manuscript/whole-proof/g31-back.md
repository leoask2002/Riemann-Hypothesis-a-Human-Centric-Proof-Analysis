# G31 backwards · One subgroup test and one lattice index

**Result.** For the scalar estimate it suffices to control the cost at one arithmetically selected translate. At that point the frame calculation can use one rank-weighted mean of local excess lengths, together with verified inclusions. No list of intermediate Smith orders is required. Reapplying the sharper frame theorem to the original matrices removes the word-count charge, the variation allowance and one additional slope allowance from the published error expression. These are deductions at the supplied inputs. The uniform construction of those inputs remains open in the historical reconstruction.

## 1. Which translated estimate is sufficient?

Use the common data in [ch_core](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L343-L370), including the host, character and size hypotheses. Put $Q=|TT|mb$, $\delta_2=|T_2|/|H|$ and $G=\mathrm{GmA}-\mathrm{SigA}$. The [scalar theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/GrowthBoundGivesRiemannHypothesis.lean#L109-L122) needs
$$
 Q(\delta_2/2)(G-4x^{1/2+\varepsilon})\le \mathrm{Err}+2Q/x.
$$
The [proof of that theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean#L507-L592) takes no lattices. For $a_0\in A_0$ define
$$
 \Theta(a_0)=m\sum_{t\in TT}\Re\,\mathrm{Th}(D,\ell,T_2,b,a_t/b,a_0,t).
$$
Here [Th](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L16-L28) depends on the translate through $s+a_0-t$ for $s\in T_2$. It is independent of the word maps and of the varying weights $w$. Because $T_2\subseteq A_0$, [subgroup orthogonality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L56-L73) and the [retained-character bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L426-L441) give
$$
 Q(\delta_2/2)(G-4x^{1/2+\varepsilon})
 \le \frac1{|A_0|}\sum_{a_0\in A_0}\Theta(a_0).
$$
For any translate with the required size and weight conditions, [the comparison before hTop](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L291-L317) proves $\Theta(a_0)\le\mathrm{gapA}(a_0)+2Q/x$. Thus either of the following suffices.

* Bound the subgroup mean of the gaps by $\mathrm{Err}$. Each member has weight $1/|A_0|$, regardless of how many preimages or words it has.
* Choose a maximizer of $\Theta$ in $A_0$ **before** asking for its lattice estimate. Any translate with $\Theta$ at least the subgroup mean works. At that point alone, prove $\mathrm{gapA}\le\mathrm{Err}$.

The original [pointwise call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/CoreGm.lean#L55-L62) uses coverage, with [identity translation on the tied family](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/PrimitiveCosets/LevelGmLeOnFamilyScales.lean#L13-L26). For example, at two points take $\Theta=(1,0)$ and gaps $(1,100)$. At the first point a ceiling of one suffices for the maximum of $\Theta$ while the universal gap assertion fails. The alternatives above change the proof at [the summation in core](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChCore.lean#L318-L338). They preserve the common arithmetic data and all other scalar hypotheses. Neither an arbitrary low-cost translate nor an ambient-group mean will do. For example the function $(0,-5,4,-5)$ on $\mathbb Z/4$ has negative ambient mean and mean two on $\{0,2\}$. This is a finite averaging test only.

## 2. The frame allows a better choice of height bounds

Fix a preimage of the selected point. From here $H$ denotes a real height budget. By [the arithmetic identification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L37-L56), its gap is $\mathrm{ASK}-\mathrm{Main}$. Use the actual [ranks, slopes, word parameters and costs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L464-L505). Write $\langle\cdot\rangle$ for the mean over words $u$ with weights $d_u=\operatorname{rank}N_u>0$, $N_u=\mathrm{div.Nu}(u)$, and $\mu_C=\mathrm{RR.muDual}$. Put
$$
 H=x^{c_{HH}}b,\qquad
 F(v)=\frac{4v\log(1+H/v)+(\eta+4\sqrt e)H}{1-\delta}.
$$
Use zero for the product at $v=0$. The original parameters have $H>0$, $0\le\delta<1$, $\eta\ge0$, $0\le e\le1/4$. The function is increasing and concave on $v\ge0$. For $v>0$ the second derivative of $v\log(1+H/v)$ is $-H^2/[v(v+H)^2]$.

**Why the stronger theorem applies.** Keep the witnesses used to build the frame in [LinkMin](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/LinkMin.lean#L702-L721). [FrameReal_at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L519-L531) stores the actual $B_u$, lattices, basis changes and compressed matrices. [The construction](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L679-L689) supplies integrality and a bound $h_u$ for the [archimedean map height](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HarderNarasimhan/StatementPl.lean#L55-L71) when $B_u\ne0$. The [Bessel comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L1283-L1311) inserts the inverse word scalar into the change of basis. It does not bound that height. [LatGeom and LatNum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/FrameTraceRatioFinEquiv.lean#L59-L90) allow **any** $h'_u\ge h_u$ in the frame application, provided
$$
 s\le\langle\mu_{N,u}-h'_u\rangle,\qquad
 v\ge0,\qquad \mu_{\max N,u}-h'_u\le s+v,\qquad
 s-\mu_{\min C}\le H .
$$
The last inequality follows from [the original height budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L713-L728) whenever $s\le\langle\mu_N-h\rangle$. The [actual proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L538-L600) uses the first projection of [ramification_condition_holds](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean#L215-L258). The second projection gives $s-F(v)\le\mu_C$ with the same $\eta=5\,\mathrm{sg}+3\sqrt{\mathrm{de}}$, $e=2e_0$ and **no** $\log\#\mathrm{Word}$. Here $\mathrm{sg}$ is the frame parameter, distinct from the finite-place sum below. Reuse the rank and compression hypotheses verbatim. Only the numerical bounds change.

**Optimal cutoff for fixed $H$ and the supplied majorants.** Write $p_u=\mu_{\max N,u}-h_u$, $g_u=\mu_{\max N,u}-\mu_{N,u}\ge0$. For any real $z$ set
$$
 h'_u=h_u+(p_u-z)_+,\qquad
 v(z)=\langle g_u+(z-p_u)_+\rangle,\qquad s=z-v(z).
$$
Then $\mu_{\max N,u}-h'_u=\min(p_u,z)$ and $\langle\mu_N-h'\rangle=s$. Hence
$$
 \max_{z\in\{p_u\}}\{z-v(z)-F(v(z))\}\le\mu_C. \tag{1}
$$
This is the best lower bound from this frame inequality with fixed $H$ and $h'\ge h$. Indeed for any admissible $(s,v,h')$, set $z=s+v$. The upper-slope conditions force $h'_u\ge h_u+(p_u-z)_+$, hence $s\le z-v(z)$ and $v\ge v(z)$. Between successive $p_u$ the objective is convex since $v(z)$ is affine. Below the smallest $p_u$ it increases, and above the largest it decreases. The finite maximum follows. This operation changes only the frame majorants. The original heights stay in all arithmetic comparisons, as required by [TieLocal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TieGlobal.lean#L63-L72). See also [the variable-budget test](g31-cutoff.md).

The extra frame data matter. As a scalar test take two equally weighted words, $s=0$, $v=\delta=\eta=e=0$, and $\mu_C=\mu_{\min C}=-\log2$, $H=1$. The [recorded slope inequality](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L151-L163) holds with equality, but the sharp inequality fails. It cannot be inferred just from the exported scalar clause.

## 3. The exact arithmetic cost

Use the [weighted-mean definitions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L84-L129) and [the local sums](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataParams₂.lean#L203-L236). Set
$$
 A=\sum_t a_t,\quad t_u=\log T_u,\quad E_*=m A\,\mathrm{lg},\quad
 L=\sum_j f^{-1}\sum_\rho\log(w_{j\rho}v_{\rm host}/\pi)+m\,\mathrm{lg}.
$$
Here $L$ is a logarithmic expression. Write $D_0=m\sum_t(a_t\log a_t-a_t-a_t\log\Omega)$, with $\log\Omega=\mathrm{gam}+\log(\pi/v_{\rm host})-\mathrm{LpL}$. Then $\mathrm{Main}=D_0-AL+E_*$. Let $C_D$ be the sum of the two additive errors in [DIV](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L580-L591). Put
$$
 d'_u=D_0+C_D+\mathrm{Fo}-\mu_C-h_u-A t_u\ge0,\qquad
 Z_u=E_u-E_*+A(L-t_u),
$$
where $E_u$ sums the word's finite errors over all lifts. Use $V=\mu_C+\mathrm{Ga}-\mathrm{Main}-C_D$. Taking $z=V+\lambda$ in the preceding proof gives, for every real $\lambda$,
$$
 \mathrm{gapA}\le C_D+(\mathrm{ASK}-\mathrm{Ga})+
 v(V+\lambda)-\lambda+F(v(V+\lambda)). \tag{2}
$$
Indeed $s-F(v)\le\mu_C$ gives (2) by subtracting $V$ and adding $\mathrm{ASK}-\mathrm{Ga}$. The exact expression is $v(V+\lambda)=\langle\max(g_u,V+\lambda+h_u-\mu_{N,u})\rangle$.

**Which index?** Work over the word family's coefficient field $K$. Let $R_u$ denote [MuH](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean#L445-L445), the lattice [MramL](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataDIVDefs.lean#L12-L24) pulled back from the level-zero lattice by $\mathrm{nuIn}$ and given the frames of $N_u$. Write $P_u=\mathrm{NuLat}(u)$ before twisting. At $w$ in the common support put
$$
 b_w=\frac{2\log N\mathfrak p_w}{[K:\mathbb Q]},\quad
 k_w=e_w\tau_w,\quad \ell_{uw}=\operatorname{length}_{w}(R_u/P_u),\quad
 \rho_u=\sum_w b_w\{e_w\,\mathrm{sg}_{uw}\},\quad
 c_u=\sum_w b_w(\ell_{uw}/d_u-k_w).
$$
Braces denote the fractional part using floor even for negative arguments. Here $e_w$ is the ramification index, $k_w$ is integral, and [NuDef](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataDIVDefs.lean#L31-L54) identifies $\ell_{uw}=e_w\,\mathrm{lenMN}(u,w)$. The [selected hypotheses](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L297-L355) give $P_u\subseteq J R_u$ with $J=\prod_w\mathfrak p_w^{k_w}$, including $k_w=0$ over $T_u$, and zero quotient length off the support. Thus $c_u\ge0$ and
$$
 \boxed{\displaystyle
 \langle c\rangle=\frac{2}{[K:\mathbb Q]\sum_u d_u}
 \log\#\left(\bigoplus_u J R_u/P_u\right).} \tag{3}
$$
At a fixed point, the field, support, ramification indices and $\tau_w$ are common across words. [Commensurability and the twist](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L61-L69) give [equal positive ranks](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L110-L128) with [the chosen place data](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L315-L351). The negative-floor ideal may vary by word. The quotients are finite. Localization subtracts $d_u k_w$ from the length. The norm of each residue field contributes once for each composition factor. One global index suffices for this term. A verified inclusion and an upper bound on this index would also suffice.

By [mu_eq and muMax_le](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L129-L176), using the [ideal comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L179-L211),
$$
 \mu_{N,u}=\mu_{R,u}+\mathrm{Ga}+\mathrm{Fo}-E_u-\rho_u-c_u,\qquad
 \mu_{\max N,u}\le\mu_{\max R,u}+\mathrm{Ga}+\mathrm{Fo}-E_u-\rho_u .
$$
The twist is by the **negative** floors. The sum before rounding is $\mathrm{Ga}+\mathrm{Fo}-E_u+\mathrm{Ta}$. Subtracting $\sum_w b_w k_w=\mathrm{Ta}$ for the inclusion accounts for the single $\tau$ charge. [LinkMu](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L69-L75) bounds precisely $\rho_u$ by $C_\mu X''$ using the twist formula in [the slope calculation](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L135-L141). Substitution gives the single sufficient estimate
$$
 v(V+\lambda)\le
 \langle c\rangle+
 \left\langle-\mu_{R,u}+
 \max\{\mu_{\max R,u},\,\lambda+\rho_u+Z_u-d'_u\}\right\rangle . \tag{4}
$$
This retains the signs of the errors inside a rank mean. Call the right side $B(\lambda)$. Replacing $v$ by $B$ in (2) is valid by monotonicity. The best resulting estimate is attained among $\lambda=\mu_{\max R,u}-\rho_u-Z_u+d'_u$ by the same piecewise argument as in (1). These candidates require no individual $c_u$. One needs the mean of the maxima. For equal weights the lists $(1,0)$ and $(0,1)$ have means $1/2$, while their pointwise maximum has mean one.

The signed discrepancy in LinkMu is $-\rho_u$, as seen by [subtracting the unrounded slope](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L421-L435). Its absolute value is $\rho_u$.

The determinant alone cannot verify inclusion. Over a DVR the lattices with diagonal exponents $(0,2)$ and $(1,1)$ both have colength two inside the standard rank-two lattice. Only the second lies inside its uniformizer multiple. The local polynomial products are different objects from $P_u\subseteq R_u$. Their complete Smith lists would still require a comparison with these lattices, the [normalized column](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataKernels.lean#L55-L71), and [the integral maps to the dual](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataArith.lean#L165-L183).

## 4. A uniform bound with smaller charges

Here is a check using the original family estimates. The [level-prime statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean#L621-L630) gives
$$
 \sigma_u=d_u^*/d_u=(1-1/(T_u-1))^{-f},\quad
 \mu_{R,u}=\mu_{M,u}-a'_u,\quad
 a'_u=f\log(T_u-1)/(T_u-2),\qquad
 \mu_{\max R,u}\le\mu_{\max M,u}.
$$
Here $d_u^*=\mathrm{duS}(u)$, $n_T=|TT|$, $a$ is the common scale parameter, and $M_u$ is the original level-zero lattice. For $T_u>2$ and $2f/T_u\le1/2$, Bernoulli gives $\sigma_u\le2$ and $\sigma_u-1\le4f/T_u$. Away from $T_u$, [LinkG's length bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L122-L136) contributes at most $(\sigma_u-1)\mathrm{Ta}+2\sigma_u\mathrm{IO}$ to $c_u$. The factor two comes from [the definition of IO](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/Divisibility/LocalQuadraticParts.lean#L459-L461). The [place estimates](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L297-L311) give $(\sigma_u-1)\mathrm{Ta}+a'_u\le1$. Add the level-prime bound and $\rho_u\le C_\mu X''$. For [the chosen constant](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesMin.lean#L27-L39) $c_{\rm Sl1}=\max(4,C_{26},C_\mu)$ or any enlargement that still meets the required uniform constant bound, this gives
$$
 c_u+\rho_u+a'_u\le
 1+c_{\rm Sl1}\bigl(\mathrm{IO}+n_Tm(a/k+b')\log T_u+X''\bigr)
 =\mathrm{Lo5}_u.
$$
This uses the [actual place inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesMin.lean#L96-L120) before compression into the two quotient bounds.

Define
$$
 W=c_{\rm Slope}\,n_Ta\,\mathrm{La},\qquad
 P=W(1+m/k)+\mathrm{MLo5},\qquad
 R=c_E mB_0+A c_{\rm Count}(\mathrm{La}+m^2\mathrm{La}/k).
$$
[Count5 and EComp5](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L19-L42) give $Z_u\le R$ using only the lower count and upper error directions. The upper count and IO loss give $\langle\mathrm{Lo5}\rangle\le\mathrm{MLo5}$ by [the original estimate](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean#L162-L192). Take $\lambda=W-R$. In (4) the maximum is at most $W+\rho_u$ by [Slopes](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/RankGapBounds/MeanBoundSecondForm.lean#L139-L141) and $d'_u\ge0$. Hence $v(V+\lambda)\le W+P$, and
$$
 \boxed{\mathrm{gapA}\le C_D+\mathrm{LoP}+P+R+F(W+P).} \tag{5}
$$

Here $\mathrm{ASK}-\mathrm{Ga}\le\mathrm{LoP}$ is the gain-loss inequality. Under [the original sign and window conditions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean#L23-L45), this is bounded by [ErrX5at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/QuotientSlopeBoundsWith.lean#L38-L54). In fact the published width is $W+P+\mathrm{Vvar}+c_{\rm Sl1}mB_0$. Both extra terms are nonnegative. The published bound also adds $\log\#\mathrm{Word}$. To see the comparison, for $y\le b$ use monotonicity to bound $y\log(1+H/y)$ by $b\log(1+x^{c_{HH}})$, and for $y>b$ use $H/y\le x^{c_{HH}}$. Enlarge the frame parameters to the same upper bounds as in [frameF_of](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean#L638-L646). Consequently [errX5at_le](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean#L613-L617) and [the two size substitutions](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChTop.lean#L55-L72) still apply. The scalar exponent is unchanged.

**A weaker sufficient comparison.** Even the explicit $T_u$ cancels from the joint error,
$$
 Z_u-d'_u=E_u+\mu_C+h_u-\mathrm{Fo}-\mathrm{Main}-C_D .
$$
Keeping the same bound on $\langle\mathrm{Lo5}\rangle$, set $J_+=\langle(Z_u-d'_u-R)_+\rangle$. The maximum in (4) at $\lambda=W-R$ is at most $W+\rho_u+(Z_u-d'_u-R)_+$. Thus (5) holds with $P+J_+$ in both occurrences of $P$, even without the separate signs $d'_u\ge0$ and $Z_u\le R$. This version tests one weighted upper tail against the available error budget. It still requires an absolute bound for the heights of the actual maps and the original frame budget. The $T_u$ dependence of the level-prime loss also remains. Preserving the original exponent requires absorbing $J_++F(W+P+J_+)-F(W+P)$ in the remaining budget. Under the original signs $J_+=0$.

At this stage (5) needs no comparison of $h_u+A\log T_u$ between words, no lower estimate on $E_u$ and no pairwise variation estimate on $\log T_u$. This does not erase any clauses of [the released theorem](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean#L158-L164). It uses the geometric witnesses prior to their projection and supplies an alternative deduction of the scalar premise. The open comparison is to prove the inclusions, index, height, frame and gain bounds with common data and uniform constants in the required windows.

**Checks.** [Run the standalone script](g31-back.py) with Python 3. It checks 34,992 frame comparisons, 500 local index profiles, 500 quotient profiles and 502 subgroup sums with exact arithmetic. These are algebraic controls. They do not instantiate the whole family or recheck Lean.
