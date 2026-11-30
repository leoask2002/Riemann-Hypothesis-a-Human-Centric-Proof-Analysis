import Main

-- Elaborating each annotation checks that the export has the stated type.
#check (riemannHypothesis : RiemannHypothesis)
#check (riemannZeta_eq_zero_re : RiemannZetaZerosOnLine)
#check (LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf)
#check (LFunction_eq_zero_re : DirichletLZerosOnLine)
#check (LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine)

#print axioms riemannHypothesis
#print axioms riemannZeta_eq_zero_re
#print axioms LFunction_ne_zero_of_half_lt_re
#print axioms LFunction_eq_zero_re
#print axioms LFunction_eq_zero_re_of_isPrimitive
