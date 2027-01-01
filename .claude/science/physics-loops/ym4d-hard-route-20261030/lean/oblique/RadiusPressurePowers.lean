import RadiusPressureDoubling

/-! Iterate the one-link estimate at a finite number of scales. The lower bound uses only a relation between coupling and side. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

attribute [local instance] haar_prob

theorem I_mono {a b : ℝ} (h : a ≤ b) : I b ≤ I a := by
  refine integral_mono (finite_one (oneWeight_cont b)) (finite_one (oneWeight_cont a)) ?_
  intro t
  exact Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right (neg_le_neg h) (defect_bound t).1)

theorem I_at_one : Real.exp (-2) ≤ I 1 := by
  have e : Real.exp (-2) = ∫ _ : G.Carrier, Real.exp (-2) ∂haar G :=
    by rw [integral_const,probReal_univ,one_smul]
  rw [e]
  refine integral_mono (integrable_const _) (finite_one (oneWeight_cont 1)) ?_
  intro t
  exact Real.exp_le_exp.mpr (by linarith only [(defect_bound t).2])

theorem iterate_I (bp : 0 ≤ β) (n : ℕ) :
    I β ≤ Real.exp (97*n) * I (2^n*β) := by
  induction n with
  | zero => simp
  | succ n ih =>
    apply ih.trans
    rw [Nat.cast_succ,mul_add,mul_one,Real.exp_add,mul_assoc,pow_succ',mul_assoc]
    exact mul_le_mul_of_nonneg_left (double_I _ (by positivity)) (Real.exp_pos _).le

theorem log_budget (n : ℕ) (h : β ≤ 2^n) :
    0 ≤ 2 + 97*n + Real.log (I β) := by
  have w := iterate_I 1 zero_le_one n
  rw [mul_one] at w
  have t := Real.log_le_log (Real.exp_pos _) (I_at_one.trans (w.trans
    (mul_le_mul_of_nonneg_left (I_mono h) (Real.exp_pos _).le)))
  rw [Real.log_exp,Real.log_mul (Real.exp_pos _).ne' (pos_I _).ne',Real.log_exp] at t
  linarith


#print axioms I_mono
#print axioms I_at_one
#print axioms iterate_I
#print axioms log_budget
end Line
end ObliqueWilson.Time.Staple.Radius
