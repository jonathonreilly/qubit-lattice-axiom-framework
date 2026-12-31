import Thermal.Cold
import Thermal.LogVolume
import ShortSteps.Crossing

/-! A slow excitation on every fixed spatial box. Time is allowed
to grow with β, so high multiplicities alone cannot supply the trace. -/

namespace GapChain.Thermal
open Filter Wilson Wilson.Assembly ShortSteps
noncomputable section

def scaleCost (R : Box) : ℝ := 1056 * sites R + 64

theorem error_budget {R : Box} {β δ : ℝ} (hβ : 1 ≤ β) (hl : 1 ≤ Real.log β)
    {t : ℕ} (ht : 3 ≤ t) (hs : scaleCost R * Real.log β * (t:ℝ)^2 ≤ β * δ) :
    10 * Real.exp (-β * δ / t) ≤ Z β (2*t) R := by
  have hn : (3:ℝ) ≤ t := by exact_mod_cast ht
  have hp : (0:ℝ) < t := by linarith
  have hx : 0 ≤ (sites R:ℝ) * Real.log β * t :=
    mul_nonneg (mul_nonneg (Nat.cast_nonneg _) (by linarith)) hp.le
  have hh := (le_div_iff₀ hp).mpr (show scaleCost R * Real.log β * t * t ≤ β * δ from
    by rw [mul_assoc _ (t:ℝ) (t:ℝ),← sq]; exact hs)
  have hz := volume_log hβ hl (2*t) R
  push_cast at hz
  rw [← Real.log_le_log_iff (by positivity) (show 0 < Z β (2*t) R from partition_pos _ _),
    Real.log_mul
    (by norm_num) (Real.exp_pos _).ne',Real.log_exp,neg_mul,neg_div]
  unfold scaleCost at hh
  linarith only [hh,hz,hx,mul_le_mul hl hn (by norm_num) (by linarith),
    Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 10)]

theorem trace_of_cost {R : Box} (hR : R.Valid) {δ : ℝ} (ho : OrbitCost R δ) :
    ∀ β : ℝ, ∀ hb : 0 < β, 1 ≤ β → 1 ≤ Real.log β →
      ∀ t : ℕ, 3 ≤ t → scaleCost R * Real.log β * (t:ℝ)^2 ≤ β * δ →
      1/42 < ((torusData β hb).spectrum R).thermal (2*t) := by
  have h := pressure_of_cost ho
  intro β hb hβ hl t ht hs
  have he := error_budget hβ hl ht hs
  have hp : 0 < Z β (2*t) R := partition_pos _ _
  have hh : 21/20 * Z β (2*(2*t)) R < Z β (2*t) R ^ 2 := by
    linarith only [pow_le_pow_left₀ (by positivity) he 2,h β hb.le t (by omega),pow_pos hp 2]
  let B := (torusData β hb).spectrum R
  by_contra! hu
  have hm : passes B (2*t) (1/20) := by
    rw [normalized]
    have hx := pow_le_pow_left₀ (by linarith [B.thermal_nonneg (2*t)] : 0 ≤ 1 + B.thermal (2*t))
      (add_le_add_right hu 1) 2
    linarith only [hx,B.thermal_nonneg (2*(2*t))]
  unfold passes B at hm
  rw [torusData_weight _ _ _ hR (by omega),torusData_weight _ _ _ hR (by omega)] at hm
  linarith only [hh,hm]

theorem time_thermal {R : Box} (hR : R.Valid) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ β : ℝ, ∀ hb : 0 < β, 1 ≤ β → 1 ≤ Real.log β →
      ∀ t : ℕ, 3 ≤ t → scaleCost R * Real.log β * (t:ℝ)^2 ≤ β * δ →
      1/42 < ((torusData β hb).spectrum R).thermal (2*t) := by
  obtain ⟨δ,hd,ho⟩ := orbit_floor hR
  exact ⟨δ,hd,trace_of_cost hR ho⟩

theorem ratio_of_trace {R : Box} (hR : R.Valid) {r : ℝ} (hr : 0 < r)
    {β : ℝ} (hb : 0 < β) (hβ : 1 ≤ β) (hl : 1 ≤ Real.log β)
    {t : ℕ} (ht : 3 ≤ t) (hf : scaleCost R * Real.log β ≤ r * t)
    (hlow : 1/42 < ((torusData β hb).spectrum R).thermal (2*t)) :
    ∃ i, Real.exp (-r) < ((torusData β hb).spectrum R).ratio i := by
  let B := (torusData β hb).spectrum R
  by_contra! h
  have htop : 1 + B.thermal 3 ≤ _ := short_volume hb hβ hl hR
  have hu := extend_trace (B := B) le_rfl (by omega : 3 ≤ 2*t) (r := r) h
  have hx := hu.trans (mul_le_mul_of_nonneg_right
    ((le_add_of_nonneg_left zero_le_one).trans htop) (Real.exp_pos _).le)
  rw [← Real.exp_add] at hx
  push_cast at hx
  unfold scaleCost at hf
  have hn : (3:ℝ) ≤ t := by exact_mod_cast ht
  have htiny : B.thermal (2*t) ≤ Real.exp (-64) := by
    refine hx.trans (Real.exp_le_exp.mpr ?_)
    linarith only [hf,hl,mul_le_mul_of_nonneg_left hn hr.le]
  rw [Real.exp_neg,← one_div] at htiny
  exact hlow.not_ge (htiny.trans (one_div_le_one_div_of_le (by norm_num)
    (by linarith [Real.add_one_le_exp 64])))

theorem slow_ratio {R : Box} (hR : R.Valid) {r : ℝ} (hr : 0 < r) :
    ∀ᶠ β : ℝ in atTop, ∀ hb : 0 < β, ∃ i,
      Real.exp (-r) < ((torusData β hb).spectrum R).ratio i := by
  obtain ⟨δ,hd,hs⟩ := time_thermal hR
  have hc : 0 < scaleCost R := by unfold scaleCost; positivity
  filter_upwards [eventually_ge_atTop 1,eventually_ge_atTop (Real.exp 1),
    time_window hr hd hc] with β hβ h₁ hw
  intro hb
  have hl := (Real.le_log_iff_exp_le hb).mpr h₁
  obtain ⟨t,ht,hf,he⟩ := hw
  exact ratio_of_trace hR hr hb hβ hl ht hf (hs β hb hβ hl t ht he)

#print axioms trace_of_cost
#print axioms ratio_of_trace
#print axioms error_budget
#print axioms time_thermal
#print axioms slow_ratio
end
end GapChain.Thermal
