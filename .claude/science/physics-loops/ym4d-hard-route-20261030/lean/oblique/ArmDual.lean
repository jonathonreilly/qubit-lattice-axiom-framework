import ArmPeel

/-! Two-sided bounds on a predicted second moment. The gap between
the bounds is itself a squared residual. Both bounds can be attained
simultaneously at each finite volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (D : Region N)

def Bracket (f : Obs G N) (a b : ℝ) : Prop :=
  ∃ (v : Site N → Obs G N) (g : Obs G N), Centered β D v ∧ D.reads g ∧
    a = 2 * bil β g f - Q β g ∧ b = Q β (f - ∑ x, v x)

theorem dual_difference (u g : Obs G N) :
    Q β (u-g) = Q β u - (2 * bil β g u - Q β g) := by
  rw [Q,map_sub,Columns.sym β (u-g) u,Columns.sym β (u-g) g,map_sub,map_sub,Columns.sym β u g,
    Q,Q]
  ring

theorem residual {v : Site N → Obs G N} (c : Centered β D v) {g : Obs G N}
    (r : D.reads g) (f : Obs G N) :
    Q β (f - ∑ x, v x) - (2 * bil β g f - Q β g) =
      Q β (f - (∑ x, v x) - g) := by
  rw [dual_difference β _ g,map_sub,annihilate β D c r,sub_zero]

theorem bounds {f : Obs G N} {a b : ℝ} (h : Bracket β D f a b) :
    a ≤ Q β (D.given ct β f) ∧ Q β (D.given ct β f) ≤ b := by
  obtain ⟨v,g,c,r,rfl,rfl⟩ := h
  let P := D.given ct β f
  have s : D.reads P := project_kept _ _ _ _ _
  have e : bil β P f = Q β P := pair_project ct β D P s f
  have m : bil β g f = bil β g P := pair_project ct β D g r f
  have t := nonneg β (P - g)
  rw [dual_difference] at t
  have u := nonneg β (f - (∑ x, v x) - P)
  rw [← residual β D c s f,e] at u
  change _ ≤ Q β P ∧ Q β P ≤ _
  rw [m]
  constructor <;> linarith only [t,u]

theorem exact_bracket (f : Obs G N) :
    Bracket β D f (Q β (D.given ct β f)) (Q β (D.given ct β f)) := by
  obtain ⟨v,c,e⟩ := decompose β D f
  let P := D.given ct β f
  have s : D.reads P := project_kept _ _ _ _ _
  have b : bil β P f = Q β P := pair_project ct β D P s f
  exact ⟨v,P,c,s,by rw [b,two_mul,add_sub_cancel_right],by rw [e]⟩

#print axioms residual
#print axioms bounds
#print axioms exact_bracket
end Arm
end ObliqueWilson.Time.Shear.Ward
