import RadiusTransfer

/-! Remove the distant reading by the radial inequality.
Send the tolerance to zero along the same sequence of distant lags. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

theorem vanish : Tendsto (fun k => (p.u (R k)).V) atTop (𝓝 0) := by
  have r (k : ℕ) : (p.u (R k)).V ≤ (1/2:ℝ)^k * (p.u 1).V := by
    induction k with
    | zero => simp [R]
    | succ k ih =>
      have a := Shear.Smear.half p (R_pos (k+1))
      rw [R_succ,mul_div_cancel_left₀ _ (by norm_num : (2:ℝ) ≠ 0),mul_pow] at a
      have z := (p.u (2 * R k)).bounds.1
      rw [R_succ,pow_succ]
      apply le_of_mul_le_mul_left _ (pow_pos (R_pos k) 4)
      linarith only [a,mul_le_mul_of_nonneg_left ih (pow_nonneg (R_pos k).le 4),
        mul_nonneg (pow_nonneg (R_pos k).le 4) z]
  have t := (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2)
    (by norm_num)).mul_const (p.u 1).V
  rw [zero_mul] at t
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds t
    (fun k => (p.u (R k)).bounds.1) r

variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
    (live : 0 < (p.u 1).V) {q : ℝ} (pos : 0 < q) (lt : q < 1) (w : Tests L q)
include g ok live pos lt w

theorem decay (j : ℕ) :
    (p.u (R j)).V ≤ q^(2^j-1 : ℕ) * (p.u 1).V := by
  let m := (2:ℕ)^j-1
  have z := tendsto_one_div_add_atTop_nhds_zero_nat (𝕜:=ℝ)
  have t := ((tendsto_const_nhds (x:=q^m)).add (z.const_mul (m:ℝ))).mul_const (p.u 1).V
  have u := t.add (vanish p)
  rw [mul_zero,add_zero,add_zero] at u
  apply ge_of_tendsto u
  filter_upwards [eventually_ge_atTop j] with k h
  exact Radius.transfer p L g ok live pos lt w j k h (show 0 < 1 / ((k:ℝ)+1) by positivity)

#print axioms vanish
#print axioms decay
end ObliqueWilson.Time.Staple.Radius
