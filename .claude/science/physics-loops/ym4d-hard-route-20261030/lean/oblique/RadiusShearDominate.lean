import RadiusOrientedTail

/-! Control an imaginary contraction by two plaquette defects and pass exponential bounds through signed four-term averages. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

open Overlap.Two Tangent

theorem dot_defect (x y : SU) : |contraction x y| ≤ Line.defect x + Line.defect y := by
  rw [Tangent.three]
  have h : ∑ j : Fin 3, |coord x j.succ * coord y j.succ| ≤
      ∑ j : Fin 3, (coord x j.succ ^ 2 + coord y j.succ ^ 2)/2 := by
    refine sum_le_sum fun j _ => ?_
    rw [abs_mul]
    linarith only [sq_nonneg (|coord x j.succ| - |coord y j.succ|),
      sq_abs (coord x j.succ),sq_abs (coord y j.succ)]
  rw [← sum_div,sum_add_distrib,Line.tangent_norm,Line.tangent_norm] at h
  refine (abs_sum_le_sum_abs _ _).trans (h.trans ?_)
  change _ ≤ (1 - τ x) + (1 - τ y)
  linarith only [sq_nonneg (1-τ x),sq_nonneg (1-τ y)]

variable {β} {g f : Field G N → ℝ}

theorem ExpBound.dom (a : ExpBound β f) (b : Continuous g) (p : ∀ U, |g U| ≤ f U) :
    ExpBound β g := by
  refine ⟨b,?_⟩
  exact (integral_mono
    ((Real.continuous_exp.comp b.abs).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    a.integrable (fun U => Real.exp_le_exp.mpr ((p U).trans (le_abs_self _)))).trans a.2

theorem signed_alt {F : Field G N → Bool → Bool → ℝ} {r : ℝ}
    (e : ∀ s t, ExpBound β (fun U => r * F U s t)) :
    ExpBound β (fun U => r * Shear.alt (F U)) := by
  have a := ((e true true).mid (e false true).neg).mid
    ((e true false).mid (e false false).neg).neg
  refine Eq.mp (congrArg (ExpBound β) ?_) a
  funext U
  unfold Shear.alt
  ring

#print axioms dot_defect
#print axioms ExpBound.dom
#print axioms signed_alt
end Board
end ObliqueWilson.Time.Staple.Radius
