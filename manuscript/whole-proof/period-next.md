# G31 · J20 · A smaller period cost on the chosen weights

Keep the [period and lattice hypotheses](period-input.md) before projection, at the same sufficiently late point of the selected family. Use its notation, writing $a_{\rm sc}=xb$, $n_T=|\mathrm{TT}|$, $d_*/d=\sigma_u$ and $b_w=2\log N\mathfrak p_w/[K:\mathbb Q]$. Put
$$
 Q=\sum_{p\in\mathrm{cands}}\frac{\log p}{p}\,\mathrm{Sig}_p,
 \qquad L_x=\frac{1+1/(k x^{13})}{1-x^{-2\,\mathrm{ez}/5}}.
$$
For the **actual** weights satisfying [ChW_at](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/WeightVectorSmallSharesSeven.lean#L24-L33), the period-minor defect obeys
$$
 \boxed{\displaystyle
 \phi_u(S_u)\le I_{T,u}+2\sigma_u L_x m n_T a_{\rm sc} Q
 \le I_{T,u}+\tfrac12\sigma_u L_x m n_T b\,x^{-8}.} \tag{1}
$$
Here $\sigma_u L_x=1+o(1)$ uniformly in the word for a fixed family. The comparison is to the [scalar loss budget](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean#L203-L208), whose first term allows a constant times $m n_T b$ when $e_L=0$. This is a different bound from a coefficient multiplying the measured $\mathrm{IO}$. Take the smaller of (1) and the previous estimate. A stronger **existential** choice of the weights is given below.

## 1. Summing the orbit costs

Work off the level $T_u$ at a served prime. Put $D_0=D_p$, $c=D_0+1$, $s_v=(S_v-t_v/2-c)_+$ and $q_v=m\kappa_v$. Order by decreasing $s_v$. The previous estimate uses
$$
 \mathcal E=\sum_{i=1}^n s_i q_i\prod_{z<i}(1+q_z),\qquad
 \xi=\sum_i q_i=\mathrm{Sig}_p\le x^{-\varepsilon}\le 1/2.
$$
There is a useful second bound. Write $P_i=\prod_{z\le i}(1+q_z)-1$. Then $P_1\le\xi$ and for $i\ge2$, $P_i\le \xi/(1-\xi)\le i\xi$ by expanding the product. Thus with $s_{n+1}=0$,
$$
 \mathcal E=\sum_i(s_i-s_{i+1})P_i
 \le \left(\max_i P_i/i\right)\sum_i s_i\le\xi\sum_i s_i.
$$
The middle coefficient is best for fixed ordered $q_i$ and a total budget on the decreasing $s_i$, by taking a constant initial segment and zero thereafter. The bound $\xi\max_i s_i$ would already fail for two equal positive costs and positive shares.

Use the [actual orbit fibres](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L161-L171), $N_v=\mathrm{Nv}_v$. They are disjoint subsets of $\mathrm{TT}$. The [service definition](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L279-L296) makes every served prime a candidate. Before [svBound_of](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean#L409-L488) enlarges the constants, it gives $gU\le p/(p^2-1)\sum_{t\in v}\mathrm{al}_t$ and $\mathrm{Pr}\ge0$. By the [weight window](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataParams₂.lean#L76-L83), [definition of al](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L227-L233) and [scale](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataParams₂.lean#L23-L45), each $\mathrm{al}_t$ lies between zero and $a_{\rm sc}(1+1/(k x^{13}))$. In [Sv](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L336-L351), the subtraction of $c\ge1$ covers the one ceiling after summing all $m$ positive parts. Consequently
$$
 s_v\le m N_v a_{\rm sc}(1+1/(k x^{13}))\frac{p}{p^2-1}
 \le L_x m N_v a_{\rm sc}/p.
$$
Indeed an inert candidate is odd and has Jacobi symbol different from one by [the inert classification](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/Lemmas.lean#L1434-L1450). Hence $p>\mathrm{splitBound}\ge\lfloor x^{\mathrm{ez}/5}\rfloor$ by [split_small](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataHost.lean#L56-L59) and [split_tie](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/DataParams₂.lean#L129-L132). The [family tie](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean#L837-L849) fixes a positive $\mathrm{ez}$. The [level inequalities](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean#L305-L311) give $\sigma_u-1\le b^{-2}$ as in the earlier estimate.

Now $\sum_v N_v\le n_T$. Summing $\sigma_u\mathcal E$ with the weights $b_w e_w$ costs at most $2\sigma_u L_x m n_T a_{\rm sc} Q$, by [sum_lw_e](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalRingCardinality/RankBoundMonotoneInDimension.lean#L1090-L1107) and the [place transfer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/PowFourLtCeilThresholdPrime.lean#L247-L268). Unserved primes incur zero. All shares are [nonnegative at these inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean#L41-L61), so $4Q\le x^{-9}$. The [actual application](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean#L99-L133) takes the premise at the same index. This proves (1) without changing those weights.

## 2. What can be chosen earlier

In the [wall construction](g31-global.md), for each provisional index one can select a pair meeting **all** the box and WReq conditions and also
$$
 Q\le m n_T x^{-12}\sum_{p\in\mathrm{cands}}\frac{\log p}{p}
 \le \min\left\{\frac{x^{-9}}{4(1+x^\varepsilon)},\ 2m n_T x^{-12+\varepsilon/3}\right\}. \tag{2}
$$
Use the same thresholds, for every provisional index covered by [w_of](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/WindowShareRequirementClosedFormProof.lean#L17-L42). Minimize $Q$ over the two nonempty finite boxes **before** the Markov bound. The [per-prime box sum](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/SlopeEstimateOfLemmaBSlopeLine.lean#L317-L359) bounds the mean of $\mathrm{Sig}_p$ by $m n_T x^{-12}$. Interchange the two finite sums to prove the first inequality. For the second use [sum_cand_le](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/SlopeEstimateOfLemmaBSlopeLine.lean#L361-L366) with [NumMean.tot](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/SlopeEstimateOfLemmaBSlopeLine.lean#L153-L169), and separately the [prime-only Mertens bound](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean#L279-L286) on this same candidate set. By [nonnegativity and Markov](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/SlopeEstimateOfLemmaBSlopeLine.lean#L412-L441), $\mathrm{ZZ}\le(1+x^\varepsilon)Q$. Therefore the [original conclusion](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/SlopeEstimateOfLemmaBSlopeLine.lean#L472-L501) holds for this minimizer.

Carry (2) alongside the witness through the host and kit predicates. The same selected pair must serve every subsequent translate. This requires strengthening the construction, since an arbitrary witness of the weaker statement would not justify (2). At [hostWW](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/HostWW.lean#L51-L87), the [point-to-host comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/WeightWindowRequirementHostOfPoint.lean#L17-L54) identifies the ranks, top set, scale, candidate test and each summand by the canonical local formula. At [kitS](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/KitS.lean#L40-L62) the same weights are used for every translate. The [reverse comparison](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/WeightRequirementOfValid.lean#L20-L69) identifies the actual vectors, also off the top set. Those equalities transport (2) verbatim, and all the original duties can still use WReq. This reuses the inputs to the existential construction. WReq alone does not guarantee (2) for a previously specified pair. The stronger nonlevel term is at most
$$
 4\sigma_u L_x (m n_T)^2 a_{\rm sc}\,x^{-12+\varepsilon/3}.
$$
The provisional and final periods need never be identified.

## 3. A sharper cutoff for the same local product

There is a separate improvement even when keeping the measured shares. Use the [original orbit inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/CornerGLContinuity.lean#L180-L201) and [concrete lattice proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L4410-L4418), at $c_*=8(D_0+1)$. Write $n_v=\dim V_v$ for `dimV G.Kf (G.P.lam0 v)` and distinguish it from the orbit size $N_v$. Put $k_v=\lfloor n_v\kappa_v\rfloor/n_v$, with zero used if $n_v=0$. The [local Smith statement](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L2541-L2552) already holds with $k_v$ because the bad count is integral. Apply [jLocal](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L3972-L3999) with those numbers **before** [multiplying the counts](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L4005-L4028). In the [assembly](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L4325-L4352), for every nonempty active set $B$ this gives an error set of size at most $\lfloor d_*\prod_{v\in B}k_v\rfloor$. Use the same [slot lattices](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L803-L827).

More importantly the [Nakayama step](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L4365-L4388) proves
$$
 p^{D_0} L(B)\subseteq
 \sum_{v\in B} y_v L(B;v\text{ changed to ball})+\langle C_B\rangle_O .
$$
Indeed its finitely generated module is $p^{D_0}L(B)$, and the right side is the submodule called $T$ there. The inclusion modulo $p$ gives the actual inclusion at line 4384. The final multiplication by $p$ weakens it to the [published interface](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/LatticeSystems.lean#L4300-L4308). This saves one unit at each expansion without changing $\tau$, the product or the period thresholds.

At each cutoff $h\ge0$ one may pay $S_v$ directly on any omitted slots. For $U\subseteq V$ put
$$
 H_U=h+\tau-a_0-\sum_{v\notin U}S_v-\sum_{v\in U}m(t_v+D_0),
 \qquad r_v=(S_v-t_v/2-D_0)_+ .
$$
For $H_U\ge0$ define
$$
 F_U(H_U)=\sum_{\substack{\varnothing\ne B\subseteq U\\
 r(B)-\min_{v\in B}r_v\le H_U<r(B)}}
 m^{|B|}\left\lfloor d_*\prod_{v\in B} k_v\right\rfloor,
 \qquad r(B)=\sum_{v\in B}r_v .
$$
The count $\#\{i:\beta_i/e>h\}$ is bounded by the minimum of these values, with an additional zero option whenever $h+\tau\ge\sum_v S_v$. Indeed, run [the slot expansion](period-input.md) on $U$ with step cost $D_0$, paying $a_0$ for the lattice sandwich. At count $i_v<m$ the remaining allowance is $(m-i_v)(t_v+D_0)-t_v/2\ge t_v/2+D_0$. Thus the terminal payments fit. The factor $p^{\sum_{v\notin U}S_v}$ sends the restricted product into [the full product](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean#L453-L472). When all slots are paid directly on $M$ the sandwich is unnecessary, giving the extra zero option. The original injection, extension factor $E/e$ and half-integer rounding are unchanged. For any fixed $U$, decreasing order of $r_v$ minimizes this count bound **at each cutoff**, since making the last member of each subset smallest maximizes its interval's left endpoint while keeping the right endpoint fixed.

In fact taking $U=V$ alone dominates the old bound $F(h+(m-1)|V|)$, in the sense of being no larger. Order by decreasing $S_v-t_v/2$ for both rules. Form a tree of increasing subsets, attaching a larger index to the end. As a cutoff passes a subset sum, its weight is replaced by the weights of its children. These sum to at most the parent weight. For $A=d_*\prod_{v\in B}k_v$, this follows from $m\sum_{v\notin B}\lfloor A k_v\rfloor\le A/2\le\lfloor A\rfloor$ if $A\ge1$, with zero children otherwise. Zero-length intervals can be processed parent first. Now $H_V=h+m|V|$ and $s(B)\le r(B)\le s(B)+|V|$, so $s(B)\le h+(m-1)|V|$ implies $r(B)\le h+m|V|$. Every threshold already passed stays passed. The active sets themselves may change. Rounding the shares down can only reduce weights at a fixed cut.

Use the new minimum in the integral for $J_{ujw}$, keeping the old cap $D/e$. The minimum can vary with $h$ because every bound concerns the same exponents. Retain the maximum over one rank **after** summing places. In the previous one-slot example $S=20$, $t=D_0=a_0=0$, $m=2$, $d_*=8$, $\kappa=1/8$, the integrated bound falls from 38 to the actual 36 when $8\mid n_v$ in the count formula. This tests an abstract module, without realizing the whole arithmetic family.

## 4. Scalar use

For the [frame inequality](lattice-live.md), replace $A_u$ in the sufficient width $\langle g_u+A_u+(z-p_u-S_u)_+\rangle_{d_u}$ by the least available upper bound on $\phi_u(S_u)$ above, retaining the level charge. The [sharper penalty](lattice-later.md) remains applicable on the same witnesses. The separate signed comparison for $\mathrm{ASK}-\mathrm{Ga}$ is still required, as are the height and period hypotheses. The change in the isolated nonlevel term does not show an improved final exponent. The [finite checks](period-next.py) concern the reductions only.
