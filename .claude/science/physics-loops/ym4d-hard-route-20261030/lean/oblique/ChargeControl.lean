import ChargeEndpoint
import WilsonControl

/-! A check of the exponent at the level of the continuum assumptions.
The gapless control uses the numerical shell and axis in WilsonControl.
It supplies neither a Wilson block nor a Wightman representation. -/
noncomputable section
open Real StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open ObliqueWilson.Control

def ratioTest (ρ : ℝ) (j : ℕ) :=
  R j ^ 8 * ρ^j * (data.u (1 + R j)).V ≤ (data.u 1).V

theorem ratio_iff (j : ℕ) (ρ : ℝ) :
    ratioTest ρ j ↔ R j ^ 8 * ρ^j ≤ (1 + R j)^8 := by
  have t := R_pos j
  change R j ^ 8 * ρ^j * (Control.column (1+R j)).V ≤ (Control.column 1).V ↔ _
  rw [Control.value,Control.value,mul_one_div,div_le_div_iff₀ (by positivity) (by positivity)]
  constructor <;> intro h <;> linarith

theorem no_gain :
    (∀ D : ℕ, 5 ≤ D → Nonempty (Rotation StressControl.model D)) ∧
    (∀ t, 0 < t → StressControl.model.signal t = (data.u t).H) ∧
    (∀ j, ratioTest 1 j) ∧ ¬Gap StressControl.model := by
  refine ⟨obstruction.1,common,fun j => (ratio_iff _ _).mpr ?_,StressControl.gapless⟩
  rw [one_pow,mul_one]
  exact pow_le_pow_left₀ (R_pos j).le (le_add_of_nonneg_left zero_le_one) _

theorem with_gain {ρ : ℝ} (h : 1 < ρ) : ∀ᶠ j in atTop, ¬ratioTest ρ j := by
  have b := tendsto_pow_atTop_atTop_of_one_lt h
  filter_upwards [b.eventually (eventually_gt_atTop ((2:ℝ)^8))] with j hj
  rw [ratio_iff,not_le]
  have r := R_pos j
  have a : 1 + R j ≤ R j * 2 := by linarith [one j]
  apply (pow_le_pow_left₀ (by positivity) a 8).trans_lt
  rw [mul_pow]
  exact mul_lt_mul_of_pos_left hj (by positivity)

#print axioms no_gain
#print axioms with_gain
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
