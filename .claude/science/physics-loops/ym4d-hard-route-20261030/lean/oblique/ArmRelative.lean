import ArmComparison

/-! An error allowance relative to one reference reading gives
a single absolute tolerance for a whole list of readings. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

theorem reference {u v p K δ : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (le : v ≤ p)
    (k : 0 ≤ K) (d : 0 ≤ δ) (small : δ ≤ 1) (budget : 81*K ≤ δ^2*p)
    (h : |Real.sqrt u - Real.sqrt v| ≤ 3 * Real.sqrt K) :
    |u-v| ≤ δ*p := by
  have hp := hv.trans le
  have a : 3 * Real.sqrt K ≤ δ/3 * Real.sqrt p := by
    apply le_of_sq_le_sq _ (by positivity)
    rw [mul_pow,mul_pow,div_pow,Real.sq_sqrt hp,Real.sq_sqrt k]
    linarith only [budget]
  have b : Real.sqrt u + Real.sqrt v ≤ 3 * Real.sqrt p := by
    have t := mul_le_mul_of_nonneg_right small (Real.sqrt_nonneg p)
    linarith only [a,(abs_le.mp h).2,Real.sqrt_le_sqrt le,t,Real.sqrt_nonneg p]
  have c := mul_le_mul (h.trans a) b (by positivity) (by positivity)
  rw [← abs_of_nonneg (show 0 ≤ Real.sqrt u + Real.sqrt v by positivity),← abs_mul,
    mul_comm (_-_) (_+_),← sq_sub_sq,Real.sq_sqrt hu,Real.sq_sqrt hv] at c
  refine c.trans (le_of_eq ?_)
  rw [show δ/3 * Real.sqrt p * (3 * Real.sqrt p) = δ * Real.sqrt p ^ 2 by ring,
    Real.sq_sqrt hp]

variable {B a b s : ℕ} (per : N = 2*B) (bp : 0 ≤ β)
  {K : ℝ} (k : Budget β N s K) {δ : ℝ} (d : 0 ≤ δ) (small : δ ≤ 1)

include per bp k d small in
theorem uniform (ha : 4 ≤ a) (ab : a ≤ b) (room : 4*b ≤ B)
    (price : 81*K ≤ δ^2 * Columns.time β (wallScore β s N) a) :
    |V β (stress β N) (2*b) - Columns.time β (wallScore β s N) b| ≤
      δ * Columns.time β (wallScore β s N) a := by
  have h := positive_pair β per (ha.trans ab) room s
  have m := Columns.decreasing β (spatial_all β s (N:=N) (by omega))
    per (by omega) ab (by omega)
  exact reference h.1 h.2 m k.1 d small price (compare_at β per (ha.trans ab) room bp k)

#print axioms reference
#print axioms uniform
end Arm
end ObliqueWilson.Time.Shear.Ward
