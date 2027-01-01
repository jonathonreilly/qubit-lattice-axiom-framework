import Thermal.RoomDepth

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem room_physical_error (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (T : ℝ) {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ j in atTop, ∀ t k d : ℕ, mesh L K j * ((period t:ℝ)+4) ≤ T →
      roomDepth (betaAt L M (K j) g₀) k ≤ d →
      roomCost k t d ≤ ε := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [sign_scales (T := T) hL hw he] with j h t k d ht hd
  let A := (K j:ℝ)*Real.log L
  have ha := mesh_pos hl K j
  have hm : mesh L K j * period t ≤ T := by linarith
  have hp := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hm 4)
    (Real.exp_pos (-A/50)).le
  rw [mul_pow,mesh_exp hl] at hp
  push_cast at hp
  refine (room_cost_small h.1 h.2.1 hd t).trans (le_trans ?_ h.2.2)
  unfold A at hp
  linarith only [hp]

theorem room_physical_depth (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (k : ℕ) {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ j in atTop, mesh L K j * roomDepth (betaAt L M (K j) g₀) k ≤ δ := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [beta_fits hL hw (add_pos (room_scale_pos k) one_pos) hd,
    sign_scales (T := 1) hL hw hd] with j h ht
  let β := betaAt L M (K j) g₀
  have hb : 1 ≤ β := by unfold β; linarith only [ht.1,ht.2.1]
  refine le_trans (mul_le_mul_of_nonneg_left ?_ (mesh_pos hl K j).le) h
  have hc := Nat.ceil_lt_add_one (mul_pos (room_scale_pos k) (hw.inputs.beta_pos j)).le
  unfold roomDepth
  unfold β at hb
  linarith only [hb,hc]

theorem room_physical_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {T b : ℝ} (hT : 0 < T) (hb : b < 1/200)
    (hp : ∃ᶠ j in atTop, ∃ t k r l d : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      roomDepth (betaAt L M (K j) g₀) k ≤ d ∧ r+d < l ∧ l+d ≤ t+1 ∧
      roomValue (betaAt L M (K j) g₀) k t r l d ≤ b) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  have hl : 0 < L := by have := hL.2; omega
  have hg := Real.log_pos (by norm_num : (1:ℝ) < 2)
  apply test_gap hL hw.inputs (div_pos hg hT)
  unfold Test
  refine (hp.and_eventually (room_physical_error hL hw T (sub_pos.mpr hb))).mono ?_
  rintro j ⟨⟨t,k,r,l,d,hn,ht,hd,hs,hu,hi⟩,he⟩
  have ha := hw.inputs.beta_pos j
  refine ⟨period t,hn,room_value_pass (k := k) ha (by omega) ((room_depth_pos ha k).trans_le hd)
    hs hu (mul_pos (div_pos hg hT) (mesh_pos hl K j)) ?_⟩
  have hw' : -Real.log 2 ≤ -(Real.log 2 / T * mesh L K j) * ((period t:ℝ)+4) := by
    field_simp
    linarith only [ht]
  have hv := Real.exp_le_exp.mpr hw'
  rw [Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ) < 2)] at hv
  unfold slack
  linarith only [hi,hv,he t k d ht hd]

#print axioms room_physical_error
#print axioms room_physical_depth
#print axioms room_physical_gap
end
end GapChain.Thermal
