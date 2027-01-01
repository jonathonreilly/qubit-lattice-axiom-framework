import RecoveryAnchor
import WilsonShearSixth

/-! A uniform constant over all physical lags. The refinement
threshold can depend on the lag. No rotating charge is required. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

variable (L : Mesh) (Y : Block L) (g : Grids K P L Y) (live : 0 < signal K P 1)
  (ok : Aligned L) (sym : Symmetric L Y)

include g live ok sym
theorem relative (k : ℕ) :
    Tendsto (fun n => lag L Y n (k+1) / lag L Y n 1)
      atTop (𝓝 (signal K P (k+1) / signal K P 1)) := by
  have t := (matching K P L Y g live ok sym k).div_const (signal K P 1)
  apply t.congr'
  refine .of_forall fun n => ?_
  dsimp [weight]
  rw [div_mul_eq_mul_div,div_right_comm,mul_div_cancel_left₀ _ live.ne']

theorem sixth_power :
    ∃ C : ℝ, 0 < C ∧ ∀ k : ℕ, ∀ᶠ n in atTop,
      (k+1:ℝ)^6 * lag L Y n (k+1) < C * lag L Y n 1 := by
  have p0 := (p.u 1).bounds.1
  refine ⟨((p.u 1).V + 1) / signal K P 1,by positivity,fun k => ?_⟩
  have h : 1 ≤ (k+1:ℝ) := le_add_of_nonneg_left (Nat.cast_nonneg _)
  have b : (k+1:ℝ)^6 * (signal K P (k+1) / signal K P 1) <
      ((p.u 1).V+1) / signal K P 1 := by
    rw [← mul_div_assoc,div_lt_div_iff_of_pos_right live]
    have z := sixth p one_pos h
    rw [one_pow,one_mul] at z
    exact ((mul_le_mul_of_nonneg_left (Probe.sandwich K P (zero_lt_one.trans_le h)).1
      (by positivity)).trans z).trans_lt (lt_add_one _)
  have lim := (relative K P L Y g live ok sym k).const_mul ((k+1:ℝ)^6)
  filter_upwards [(normalize K P L Y g live).1,lim.eventually (gt_mem_nhds b)] with n x y
  rw [← mul_div_assoc] at y
  exact (div_lt_iff₀ x).mp y

#print axioms relative
#print axioms sixth_power
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
