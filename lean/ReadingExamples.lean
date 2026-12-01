import Init

/- These examples isolate three logical moves used in the reading guide.
They have no assumption of RH and make no analytic statement about L-functions. -/
namespace ReadingMap

/-- A point at which a whole-window upper bound fails contradicts that bound. -/
theorem pointDefeatsWindow {X : Type} (inside upper : X → Prop)
    (bound : ∀ x, inside x → upper x)
    (excursion : ∃ x, inside x ∧ ¬ upper x) : False := by
  obtain ⟨x, inWindow, breaksBound⟩ := excursion
  exact breaksBound (bound x inWindow)

/-- Two estimates obtained on the same auxiliary object can be used together. -/
theorem useCommonHost {X : Type} (A B : X → Prop) (C : Prop)
    (host : ∃ x, A x ∧ B x) (transfer : ∀ x, A x → B x → C) : C := by
  obtain ⟨x, hx, hy⟩ := host
  exact transfer x hx hy

/-- A smallest counterexample to replacing a common host by separate witnesses. -/
theorem separateWitnesses :
    ((∃ x : Bool, x = true) ∧ (∃ x : Bool, x = false)) ∧
      ¬ (∃ x : Bool, x = true ∧ x = false) := by
  constructor
  · exact ⟨⟨true, rfl⟩, ⟨false, rfl⟩⟩
  · intro h
    obtain ⟨x, ht, hf⟩ := h
    cases ht.symm.trans hf

end ReadingMap
