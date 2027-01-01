# G13 · What one integer can guarantee

The [actual Case I argument](arithmetic-twenty-two.md) obtains one integer across kernels and across all coefficient primes. Its proof uses structure retained before projecting the hypotheses. Here we address two separate tests. First, the marked point in the deformation argument need not itself be the inverse Frobenius prescribed by the comparison. Second, the size of an integer for arbitrary trace classifiers can be forced exactly, including repeated traces. The distinction matters when asking whether the earlier reconstruction requirement has been met.

## The originally prescribed prime

Fix the [four inputs](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/LinkedUnlE.lean#L49-L54) and keep the labels S from the Case I argument, prior to choosing the two auxiliary primes. For any p,w allowed in [the original call](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L110-L139), write Q for the norm at w and B for Q to the power e. For each kernel H take

$$
 P_{w,H}=\left|\prod_{s\in S}\prod_{\ker\chi=H}
 \left(Bt_{ws}-z_\chi-B-B^2/z_\chi\right)\right|,\qquad z_\chi=\chi(Q)^{-1}.
$$

Here χ ranges over all complex characters at level N with exactly this kernel. Each factor is a nonzero algebraic integer by the size and inverse integrality tests. Both lists are invariant with multiplicity under every automorphism of the complex field. Thus the absolute product is a positive integer, including 1 for an empty orbit. A nonempty orbit has size φ([U_N:H]) by cyclicity of the quotient. Hence

$$
 \log P_{w,H}\le |S|\varphi([U_N:H])(\log 2+2e\log Q),\qquad Q\le p^2 .
$$

For every eligible coefficient prime ℓ different from p, use **that** common inverse Frobenius. Each point represented in the finite cover injects into S for its character. Its valuation at this mark is the valuation of the corresponding factor since B is an ℓ-unit. The model's original mark is retained for the three clauses of the automorphy hypothesis. The degree-zero trace element is chosen separately for the length estimate. Summing gives a bound of twice the valuation of this one integer. This meets the prescribed-prime test even if no linear combination of marks is used.

For clarity, the [abstract proof](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/FPropGKU.lean#L140-L172) is also valid if supplied only the two projected statements. Apply NumberU3U_s to the same complex orbit, before choosing ℓ. A GD witness supplies the required roots in the coefficient ring, hence a kernel-preserving bijection under the embedding. Use the integer test on singleton sets to exclude every zero gap. Invoke OneCharU_s for each character at the inverse Frobenius, now justified by that exclusion. Transport the chosen sets back through the bijection and apply the product inequality **once** to the family. Negative log base ℓ and reindexing prove the claim. Injectivity is needed within each character only. In contrast, the uniform strengthening uses actual restricted points and the inertia argument to avoid paying for the same label in distinct characters. In particular, it makes no arbitrary irreducible-restriction assumption for rank two.

## A sharp test before imposing arithmetic origin

Fix [TrData and Classifies](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/WinDefs.lean#L70-L91), q ≥ 7, e ≥ 1 and an allowed list of roots with multiplicities. Write B = q^e and let C be the absolute product of the factors above over all slots and all indices with Q = q. This is the [release integer](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/FrobeniusTraceCountBoundOfRatEigensystemCount.lean#L329-L368) up to sign. Consider precisely the quantifiers in that theorem, in particular **every** group, element and predicate classified by the fixed data.

**Claim.** The least positive admissible integer is C with all prime factors dividing q removed. Every other admissible integer is a multiple of it.

Sufficiency follows by [slot injection](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/FrobeniusTraceCountBoundOfRatEigensystemCount.lean#L376-L400). For necessity fix any ℓ not dividing q and a coefficient isomorphism as in the theorem. Take the infinite cyclic group with generator g. For each slot s choose the representation sending g to the companion matrix of

$$
 X^3-\iota^{-1}(t_s)X^2-c_s
$$

with distinct nonzero integer constants $c_s$. Each matrix is invertible with determinant $c_s$ and has the required trace. Unequal determinants forbid [isomorphism](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/AutomorphicVarieties/AutomorphicForms/BlochKatoSelmerVanishes.lean#L20) even when traces coincide. Admit just these representations, label by slot and select the entire list at every index. The right side of the local norm inequality equals the norm of C because B is a unit. Therefore $v_\ell(n)\ge v_\ell(C)$. This also handles empty lists. The argument is internal to the quantified comparison and does not realize these matrices as Galois data.

For q an odd prime, a zero trace and z = 1 give C = B²+B+1, coprime to q. Repeating a slot h times forces its hth power. Thus no bound with leading coefficient below 2 on e log q per slot and bounded additive error can hold here. The restriction to actual points in the stronger Case I argument is material.

## Exact separation threshold

For $z=\exp(iu)$ put $c=\cos u$ and $b=B+B^{-1}$. Then

$$
 |B^{-1}z+1+Bz^{-1}|^2=(B-B^{-1})^2+1+2bc+4c^2 .
$$

When b ≥ 4 this is minimized at c = −1 and the minimum modulus is b−1. For q ≥ 6 and e ≥ 1 we have b−1 > √q+2 since q−3 > √q. Thus the [separation argument](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/AdmissibleResidues/FrobeniusTraceCountBoundOfRatEigensystemCount.lean#L237-L280) works already at q = 6. At q = 5, e = 1, z = −1, the single rational trace −21/5 is permitted, since its absolute value is below √5+2 and five times it is integral. It gives zero gap. This is the sharp lower cutoff among integer thresholds for arbitrary TrData. Actual marked primes still obey their original exclusions.

The earlier [least integer over admissible classes](g13.md) and [two-generator estimate](trace-cost.md) optimize different sets of choices. The present necessity argument applies to the larger abstract class. It cannot force the same lower bound on the host's actual points.
