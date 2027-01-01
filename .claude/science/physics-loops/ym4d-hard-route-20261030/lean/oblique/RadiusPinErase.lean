import RadiusPinMoment

/-! Condition on the whole field except the outgoing links at one site. Use the fixed origin for the projection and translate both the test and the prediction. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube

def blind (x : Site N) (f : Obs G N) :=
  ∀ U V : Field G N, Local.agreeOff x U V → f U = f V

def retained (N : ℕ) := Patch.mask (N:=N) (fun x => x ≠ 0) (by
  intro x
  exact not_congr ⟨fun e => by simpa using congrArg Fold.mirror e,fun e => by simp [e]⟩)

section
omit [NeZero N]
theorem retained_at (x : Site N) : (retained N).has x ↔ x ≠ 0 := Patch.in_mask _ _ x

theorem omission : (retained N).reads f ↔ blind 0 f := by
  refine ⟨fun h U V e => Band.same_kept _ h (fun x hx => e x ((retained_at x).mp hx)),?_⟩
  intro h U V
  exact h _ _ fun x hx => if_pos ((retained_at x).mpr hx)

theorem translated_blind (x y : Site N) (h : blind y f) : blind (x+y) (tr x f) := by
  intro U V e
  exact h (Fold.move x U) (Fold.move x V) (fun z hz =>
    e (x+z) (fun k => hz (add_left_cancel k)))

end

def prediction (x : Site N) : Module.End ℝ (Obs G N) :=
  (tr x).comp (((retained N).given ct β).comp (tr (-x)))

def diff (x : Site N) : Module.End ℝ (Obs G N) := 1 - prediction β x

theorem predicted_blind (x : Site N) (f : Obs G N) : blind x (prediction β x f) := by
  have a : (retained N).reads ((retained N).given ct β (tr (-x) f)) := project_kept _ _ _ _ _
  simpa only [add_zero,prediction,LinearMap.comp_apply] using translated_blind x 0 (omission.mp a)

#print axioms retained_at
#print axioms omission
#print axioms translated_blind
#print axioms predicted_blind
end Pin
end ObliqueWilson.Time.Staple.Radius
