import ArmComparison
import CircleAligned

/-! The explicit allowance cannot control a relative error if
the volume grows only quadratically in the separation. This says
nothing comparable about the actual projection loss. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B t q : ℕ} (per : N = 2*B) (bp : 1 ≤ β) (large : 3 ≤ q)
  (fit : 2*q+3 < N) (ht : 14 ≤ t) (hb : t ≤ B) (small : B ≤ t^2 + 1)

theorem rescale (f : Obs G N) (w : ℝ) (k : ℕ) :
    V β (w • f) k = w^2 * V β f k := by
  rw [V,Columns.cross,map_smul,map_smul,Columns.sym,map_smul,Columns.sym,V,Columns.cross]
  simp only [smul_eq_mul]
  ring

include bp ht large in
theorem price_floor (le : q ≤ t^2) : 500000000 * β^2 ≤ (t:ℝ) * cost β q := by
  have tpos : 0 < (t:ℝ) := by exact_mod_cast (show 0 < t by omega)
  have qpos : 0 < (q:ℝ) := by exact_mod_cast (show 0 < q by omega)
  have z : (q:ℝ) ≤ (t:ℝ)^2 := by exact_mod_cast le
  have h : 320 ≤ (t:ℝ) * Real.sqrt (110592 * β / (q:ℝ)) := by
    apply le_of_sq_le_sq _ (by positivity)
    rw [mul_pow,Real.sq_sqrt (by positivity),← mul_div_assoc,le_div_iff₀ qpos]
    linarith only [z,mul_le_mul_of_nonneg_left bp (sq_nonneg (t:ℝ)),qpos]
  unfold cost Tangent.price
  linarith only [mul_le_mul_of_nonneg_right h (sq_nonneg β),sq_nonneg β]

include per bp large fit ht hb small in
theorem quadratic_volume :
    1000000 * |V β (stress β N) t| ≤ cost β q := by
  have e := price_floor β bp large ht (show q ≤ t^2 by omega)
  have b := clover_decay β per (show 8 ≤ t by omega) hb
  have k : 14 ≤ (t:ℝ) := by exact_mod_cast ht
  have p : (t:ℝ) * |V β (clover N) t| ≤ 64 := by
    linarith only [b,mul_nonneg (sub_nonneg.mpr k) (abs_nonneg (V β (clover N) t))]
  rw [stress,rescale,abs_mul,abs_of_nonneg (sq_nonneg _)]
  apply le_of_mul_le_mul_left _ (by linarith only [k] : 0 < (t:ℝ))
  linarith only [e,mul_le_mul_of_nonneg_left p (sq_nonneg β),sq_nonneg β]

open Probe.LocalTime.Circle
include bp large in
theorem circle_floor (n : ℕ) (h : 14 ≤ units n)
    (hq : 2*q+3 < 2*(units n^2+1)) :
    1000000 * |V β (stress β (2*(units n^2+1))) (units n)| ≤ cost β q :=
  quadratic_volume β rfl bp large hq h
    (by nlinarith only [h]) le_rfl

#print axioms price_floor
#print axioms quadratic_volume
#print axioms circle_floor
end Arm
end ObliqueWilson.Time.Shear.Ward
