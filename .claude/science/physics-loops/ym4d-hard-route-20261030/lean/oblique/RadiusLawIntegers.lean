import RadiusLawUnique

/-! Local trapezoid matching fixes every positive integer delay in the Wilson limit, with normalization at the original unit clock. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Shear.Smear Shear.Probe Shear.Probe.LocalTime Averages
open Shear.Probe.LocalTime.Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)
  (g : Averages.Local p L) (v : 0 < (p.u 1).V)
include g v

theorem fixed (k : ℕ) :
    Tendsto (fun n => (p.u 1).V * value L n (2*((k+1)*step L n)))
      atTop (𝓝 (p.u (k+1)).V) := by
  have raw : Tendsto (fun n => (p.u 1).V / unitLag L n (step L n) *
      unitLag L n ((k+1)*step L n)) atTop (𝓝 (p.u (k+1)).V) := by
    simpa only [Recovery.scale,single_lag,one_mul] using
      Drift.recover p L (Averages.single L) (single_rev L) (Drift.thin p L _ (raw_tables p L g)) v k
  have h := (raw.div (common_unit L p g v) v.ne').const_mul (p.u 1).V
  rw [← mul_div_assoc,mul_comm (p.u 1).V,mul_div_cancel_right₀ _ v.ne'] at h
  apply h.congr'
  filter_upwards [raw_live p L g v] with n a
  rw [Pi.div_apply,mul_div_mul_left _ _ (div_pos v a).ne',value,div_eq_inv_mul]
  rfl

theorem at_integer {φ : ℕ → ℕ} {u : ℝ → ℝ} (i : StrictMono φ) (l : realizes L φ u)
    (k : ℕ) (b : 0 < k) : u (1+k) = (p.u (1+k)).V / (p.u 1).V := by
  have a : AtTime L (fun n => 2*((k+1)*step L n)) (1+k) := by
    simpa only [AtTime,Drift.Located,Nat.cast_mul,Nat.cast_ofNat,Nat.cast_add,Nat.cast_one,
      add_comm (k:ℝ) 1] using Drift.units L (k+1)
  have y := fixed p L g v k
  rw [add_comm (k:ℝ) 1] at y
  apply (eq_div_iff v.ne').mpr
  rw [mul_comm]
  have kp : (0:ℝ) < k := by positivity
  exact tendsto_nhds_unique ((l _ (by linarith) _ a).const_mul _)
    (y.comp i.tendsto_atTop)

#print axioms fixed
#print axioms at_integer
end ObliqueWilson.Time.Staple.Radius.Channel.Law
