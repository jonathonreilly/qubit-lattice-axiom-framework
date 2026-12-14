import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Tactic.NormNum

/-!
Joint realization of the hypotheses of `RankOneScattering.scattering_unitary`
(non-vacuity for its certification): `E = ℂ`, `v = 1`, `s = i`. The statement is
the proposition that `docs/audit/scripts/lean_certify.py` builds from the
theorem's binders and checks by definitional equality.
-/

namespace RankOneScattering

theorem scattering_unitary_joint_model :
    ∃ (E : Type) (_ : NormedAddCommGroup E) (_ : InnerProductSpace ℂ E) (v : E) (s : ℂ),
      CompleteSpace E ∧ ‖v‖ = 1 ∧ ‖s‖ = 1 :=
  ⟨ℂ, inferInstance, inferInstance, 1, Complex.I, inferInstance, by simp, by simp⟩

end RankOneScattering
