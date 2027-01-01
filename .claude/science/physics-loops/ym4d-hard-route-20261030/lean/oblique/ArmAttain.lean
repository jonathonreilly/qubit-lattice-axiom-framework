import ArmOneMesh

/-! Under a positive spectral edge there is room to spare at
both sampled times for every fixed pair of comparison constants. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


variable {P : ℕ} {B C δ : ℝ} (degree : 7 ≤ P) (hc : 0 < C)
  (hd : 0 < δ) (support : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z)

theorem threshold_pos (P : ℕ) (h : 0 < C) : 0 < threshold P C := by
  have := R_pos P
  unfold threshold
  positivity

theorem power (i : ℕ) : (4:ℝ)^(2*i) * R i^6 = R i^10 := by
  rw [mul_comm 2 i,pow_mul,← square_R]
  ring

include degree hc hd support in
theorem slack (B : ℝ) :
    ∀ᶠ i in atTop, ∃ U Z, (p.u 1).V < U ∧ (p.u (R i)).V < Z ∧
      Pass P B C 2 i (2*i) U Z := by
  let U := (p.u 1).V+1
  let F := threshold P C
  have q : 0 < F := threshold_pos P hc
  have u : Tendsto (fun i : ℕ => (4:ℝ)^i) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  filter_upwards [cooling p hd support (show 0 < F/524288 by positivity),
    u.eventually_ge_atTop (1024*B/F),u.eventually_ge_atTop (524288*U/F)] with i a b d
  have r := R_pos i
  let Z := F/(524288*R i^10)
  have t : (p.u (R i)).V < Z := by
    rw [lt_div_iff₀ (by norm_num)] at a
    unfold Z
    rw [lt_div_iff₀ (by positivity)]
    linarith only [a]
  refine ⟨U,Z,by unfold U; linarith,t,by omega,?_,?_,?_⟩
  · exact ((div_le_iff₀ q).mp b).trans (mul_le_mul_of_nonneg_right
      (pow_le_pow_right₀ (by norm_num) (by omega : i ≤ 2*(2*i))) q.le)
  · rw [show 2*(2*i) = (2*i+i)+i by omega,pow_add (4:ℝ) (2*i+i) i]
    have m := mul_le_mul_of_nonneg_left ((div_le_iff₀ q).mp d)
      (show 0 ≤ (4:ℝ)^(2*i+i) by positivity)
    change _ ≤ _ * F
    linarith only [m]
  · rw [← mul_assoc, mul_assoc (524288:ℝ), power]
    exact (mul_div_cancel₀ F (by positivity : 524288*R i^10 ≠ 0)).le

#print axioms threshold_pos
#print axioms power
#print axioms slack
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
