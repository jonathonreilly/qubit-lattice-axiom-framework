import Thermal.Cold
import ShortSteps.Ladder

/-! Every fixed ordinary box eventually has a large excited trace
as β increases. The first pressure crossings therefore exist without
any hypothesis on the continuum gap or on the cutoff sequence. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

theorem fixed_thermal {R : Box} (hR : R.Valid) {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ β : ℝ in atTop, ∀ hβ : 0 < β,
      1/42 < ((torusData β hβ).spectrum R).thermal n := by
  filter_upwards [cold_even hR (by omega : 0 < n)] with β hh
  intro hβ
  let B := (torusData β hβ).spectrum R
  by_contra! hs
  have ht := (B.thermal_antitone hn (by omega : n ≤ 2*n)).trans hs
  have hp : passes B (2*n) (1/20) := by
    rw [normalized]
    have hu := pow_le_pow_left₀ (by linarith [B.thermal_nonneg (2*n)] : 0 ≤ 1 + B.thermal (2*n))
      (add_le_add_right ht 1) 2
    linarith only [hu,B.thermal_nonneg (2*(2*n))]
  unfold passes B at hp
  rw [torusData_weight _ _ _ hR (by omega), torusData_weight _ _ _ hR (by omega)] at hp
  linarith only [hh,hp]

theorem fixed_pressure {n : ℕ} (hn : 3 ≤ n) :
    ∀ᶠ β : ℝ in atTop, Real.log (1 + 1/22) < pressure n β := by
  have hb : 3 ≤ 2*n := by omega
  have hv : (cube (2*n)).Valid := ⟨hb,hb,hb⟩
  filter_upwards [eventually_gt_atTop 0,fixed_thermal hv hn] with β hβ hh
  exact lt_of_not_ge fun hp => (hh hβ).not_ge
    (invert hn ((test_iff β hβ hn (by norm_num : (0:ℝ) ≤ 1/22)).mp hp)
      (by norm_num) (by norm_num) (by norm_num) (by norm_num))

theorem first_crossings : ∃ τ σ, firstTimes τ ∧ windows τ σ := by
  have every (k : ℕ) : ∃ b, reaches k b := by
    have hn := (sizes k).1
    obtain ⟨b,hb,hh⟩ := ((eventually_gt_atTop 0).and
      (fixed_pressure (by omega : 3 ≤ size k))).exists
    exact ⟨b,hb,le_trans (Real.log_le_log (by norm_num : (0:ℝ) < 65/64)
      (by norm_num : (65/64:ℝ) ≤ 1+1/22)) hh.le⟩
  obtain ⟨τ,ht⟩ := first_all every
  obtain ⟨σ,hw⟩ := ordered ht
  exact ⟨τ,σ,ht,hw⟩

#print axioms fixed_thermal
#print axioms fixed_pressure
#print axioms first_crossings
end
end GapChain.Thermal
