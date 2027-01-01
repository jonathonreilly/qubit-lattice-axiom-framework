import RadiusGaugeLower

/-! Compare free energies by keeping the cost of the closing layer separate from the cost per site. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

theorem log_scalar (bp : 0 ≤ β) :
    Real.log (I (β/2)) ≤ 776 + Real.log (I (128*β)) := by
  have h := Real.log_le_log (pos_I _) (iterate_I (β/2) (by positivity) 8)
  rw [Real.log_mul (Real.exp_pos _).ne' (pos_I _).ne',Real.log_exp,
    show (2:ℝ)^8*(β/2) = 128*β by ring] at h
  norm_num at h
  exact h

theorem log_chains (N : ℕ) [NeZero N] (bp : 0 ≤ β) :
    Real.log (Pressure.partition G N (β/2)) - Real.log (Pressure.partition G N β) ≤
      4 * (F N:ℝ) * Real.log (I (β/2)) - 4 * (N:ℝ)^4 * Real.log (I (128*β)) := by
  have a := Real.log_le_log (pos_partition _ N) (upper_chain (β/2) N (by positivity))
  have b := Real.log_le_log (pow_pos (pos_I _) _) (lower_chain β N bp)
  rw [Real.log_pow] at a
  rw [Real.log_mul (pos_partition _ _).ne' (pow_pos (pos_I _) _).ne',
    Real.log_pow,Real.log_pow] at b
  push_cast at a b
  have d := Real.log_le_log (pos_I _) (I_mono (show β/2 ≤ 64*β by linarith))
  linarith only [a,b,mul_le_mul_of_nonneg_left d (Nat.cast_nonneg (α:=ℝ) (F N))]

theorem cast_F (N : ℕ) [NeZero N] :
    (F N:ℝ) = (N:ℝ)^4 - (N:ℝ)^3 := by
  unfold F
  rw [Nat.cast_sub (Nat.pow_le_pow_right (NeZero.pos N) (by decide : 3 ≤ 4))]
  push_cast
  rfl

theorem log_ratio (N : ℕ) [NeZero N] (bp : 0 ≤ β) (n : ℕ) (side : β/2 ≤ 2^n) :
    Real.log (Pressure.partition G N (β/2)) - Real.log (Pressure.partition G N β) ≤
      3104 * (N:ℝ)^4 + (8 + 388 * n) * (N:ℝ)^3 := by
  have a := log_chains β N bp
  rw [cast_F] at a
  linarith only [a,mul_le_mul_of_nonneg_left (log_scalar β bp) (by positivity : 0 ≤ (N:ℝ)^4),
    mul_nonneg (log_budget (β/2) n side) (by positivity : 0 ≤ (N:ℝ)^3)]

#print axioms log_scalar
#print axioms log_chains
#print axioms cast_F
#print axioms log_ratio
end Line
end ObliqueWilson.Time.Staple.Radius
