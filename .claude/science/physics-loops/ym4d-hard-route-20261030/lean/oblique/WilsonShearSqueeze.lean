import WilsonShearTimeLoss

/-! Decouple the change in time from the change in spatial length.
The term between the two bounds has a single spatial source. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

variable {a b : ℕ} (per : N = 2*B) (fit : 8 ≤ B)

include per in
theorem sample_eq (ha : 4 ≤ a) (top : 2*a ≤ B) :
    sample N β (2*a) = β^2 * V β (avg N (2*a)) (2*a) :=
  congrArg (β^2 * ·) (abs_of_nonneg (pos β per ha (by omega) (avg_odd _)))

theorem squeeze (ha : 4 ≤ a) (ab : a ≤ b) (dbl : b ≤ 2*a) (top : 2*b ≤ B) :
    let x := sample N β (2*a)
    let y := sample N β (2*b)
    let z := 2*x - β^2 * loss β per fit (avg N (2*a)) a b
    2*y ≤ z ∧ z ≤ 128*y ∧ y ≤ x := by
  dsimp only
  rw [loss_eq β per fit _ (avg_odd _) ha ab top,sample_eq β per ha (by omega),
    sample_eq β per (by omega) top]
  have v := three_steps β per (s:=2*a) (t:=2*b) (a:=b) (by omega)
    (by omega) (by omega) (by omega)
  have w := time_mono β per _ (avg_odd (2*a)) ha ab top
  refine ⟨?_,?_,?_⟩
  · linarith only [mul_le_mul_of_nonneg_left v.1 (sq_nonneg β)]
  · linarith only [mul_le_mul_of_nonneg_left v.2 (sq_nonneg β)]
  · exact mul_le_mul_of_nonneg_left (v.1.trans w) (sq_nonneg β)

include per in
theorem sample_mono (ha : 4 ≤ a) (ab : a ≤ b) (dbl : b ≤ 2*a) (top : 2*b ≤ B) :
    sample N β (2*b) ≤ sample N β (2*a) :=
  (squeeze β per (by omega) ha ab dbl top).2.2

theorem necessary (ha : 4 ≤ a) (ab : a ≤ b) (dbl : b ≤ 2*a) (top : 2*b ≤ B)
    (drop : 256 * sample N β (2*b) ≤ sample N β (2*a)) :
    3 * sample N β (2*a) ≤ 2 * β^2 * loss β per fit (avg N (2*a)) a b := by
  linarith only [drop,(squeeze β per fit ha ab dbl top).2.1]

#print axioms sample_eq
#print axioms squeeze
#print axioms sample_mono
#print axioms necessary
end Smear
end ObliqueWilson.Time.Shear
