import ArmDescent

/-! The limiting prediction is fixed by every site update.
At finite volume the excess squared norm equals the squared
prediction error and is bounded by a constant divided by time. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

theorem fixes {g : Obs G N} (a : D.reads g) :
    update β D g = g := by
  have h (x : Site N) : atSite β D x g = g :=
    Cylinder.self_given β _ _ (D.reads_mono _ (retains D _) a)
  rw [update,LinearMap.smul_apply,LinearMap.sum_apply]
  simp only [h,sum_const,card_univ,← Nat.cast_smul_eq_nsmul ℝ,smul_smul]
  rw [show (Fintype.card (Site N):ℝ) = count N from rfl,inv_mul_cancel₀ count_pos.ne',one_smul]

theorem kept (f : Obs G N) {g : Obs G N} (a : D.reads g) (m : ℕ) :
    bil β g (run β D m f) = bil β g f := by
  induction m with
  | zero => simp [run]
  | succ m ih => rw [step,adjoint,fixes β D a,ih]

theorem distance (f : Obs G N) (m : ℕ) :
    let g := D.given ct β f
    Q β (run β D m f - g) = Q β (run β D m f) - Q β g := by
  let g := D.given ct β f
  have a : D.reads g := project_kept _ _ ct β f
  have b : bil β g f = Q β g := pair_project ct β D g a f
  change Q β (run β D m f - g) = _
  rw [dual_difference,kept β D f a,b,two_mul,add_sub_cancel_right]

theorem speed (f : Obs G N) :
    ∃ K : ℝ, ∀ m : ℕ, Q β (D.given ct β f) ≤ Q β (run β D m f) ∧
      m * (Q β (run β D m f) - Q β (D.given ct β f)) ≤ K := by
  obtain ⟨v,c,e⟩ := decompose β D f
  let g := D.given ct β f
  have a : D.reads g := project_kept _ _ ct β f
  have b (m : ℕ) : run β D m g = g := by
    induction m with
    | zero => simp [run]
    | succ m ih => rw [step,ih,fixes β D a]
  refine ⟨energy β v,fun m => ?_⟩
  have d := descent β D c m
  rw [show ∑ x, v x = f - g by unfold g; rw [← e,sub_sub_cancel],map_sub,b] at d
  have u := nonneg β (run β D m f - g)
  have w : Q β (run β D m f - g) = Q β (run β D m f) - Q β g := distance β D f m
  rw [w] at d u
  exact ⟨sub_nonneg.mp u,d⟩

#print axioms fixes
#print axioms kept
#print axioms distance
#print axioms speed
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
