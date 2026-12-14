import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.NormNum

/-!
Joint realization of the hypotheses of
`CurrentMassThreshold.finite_total_mass_bound` (non-vacuity for its
certification): two indices, `m = 1`, `e = 1`, `u = 0`. The statement is the
proposition that `docs/audit/scripts/lean_certify.py` builds from the theorem's
binders and checks by definitional equality.
-/

namespace CurrentMassThreshold

theorem finite_total_mass_bound_joint_model :
    ∃ (ι : Type) (s : Finset ι) (m : ℝ) (e u : ι → ℝ),
      (∀ i ∈ s, 0 ≤ e i) ∧ ∀ i ∈ s, m ^ 2 ≤ e i ^ 2 - u i ^ 2 :=
  ⟨Fin 2, Finset.univ, 1, fun _ => 1, fun _ => 0,
    fun _ _ => zero_le_one, fun _ _ => by norm_num⟩

end CurrentMassThreshold
