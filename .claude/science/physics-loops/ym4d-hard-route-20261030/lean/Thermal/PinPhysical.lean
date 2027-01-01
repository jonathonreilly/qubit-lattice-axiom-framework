import Thermal.PinThickness

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem pin_physical_error (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (T : ℝ) {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ j in atTop, ∀ t d : ℕ, mesh L K j * ((period t:ℝ)+4) ≤ T →
      pinDepth (betaAt L M (K j) g₀) ≤ d →
      pinError (betaAt L M (K j) g₀) (testCube t) t d ≤ ε := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [sign_scales (T := T) hL hw he] with j h t d ht hd
  let A := (K j:ℝ)*Real.log L
  have ha := mesh_pos hl K j
  have hm : mesh L K j * period t ≤ T := by linarith
  have hp := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hm 4)
    (Real.exp_pos (-A/50)).le
  rw [mul_pow,mesh_exp hl] at hp
  push_cast at hp
  refine (pin_error_small h.1 h.2.1 hd t).trans (le_trans ?_ h.2.2)
  unfold A at hp
  linarith only [hp]

theorem pin_physical_depth (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ j in atTop, mesh L K j * pinDepth (betaAt L M (K j) g₀) ≤ δ := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [beta_fits hL hw (add_pos pin_scale_pos one_pos) hd,
    sign_scales (T := 1) hL hw hd] with j h ht
  let β := betaAt L M (K j) g₀
  have hb : 1 ≤ β := by unfold β; linarith only [ht.1,ht.2.1]
  refine le_trans (mul_le_mul_of_nonneg_left ?_ (mesh_pos hl K j).le) h
  have hc := Nat.ceil_lt_add_one (mul_pos pin_scale_pos (hw.inputs.beta_pos j)).le
  unfold pinDepth
  unfold β at hb
  linarith only [hb,hc]

def pinSmall (β : ℝ) (t : ℕ) (b : ℝ) :=
  ∃ r l d : ℕ, pinDepth β ≤ d ∧ r+d < l ∧ l+d ≤ t+1 ∧
    pinInfoBound (N := sides (t+t+2) (testCube t)) β (pinMid t t) r l d b

theorem pin_physical_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {T b : ℝ} (hT : 0 < T) (hb : b < Real.log (1807/1765)/2)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      pinSmall (betaAt L M (K j) g₀) t b) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply pin_gap hL hw.inputs hT
  refine (hp.and_eventually (pin_physical_error hL hw T (sub_pos.mpr hb))).mono ?_
  rintro j ⟨⟨t,hn,ht,r,l,d,hd,hs,hu,hi⟩,he⟩
  exact ⟨t,hn,ht,r,l,d,b,(pin_depth_pos (hw.inputs.beta_pos j)).trans_le hd,hs,hu,hi,
    by linarith only [he t d ht hd]⟩

#print axioms pin_physical_error
#print axioms pin_physical_depth
#print axioms pin_physical_gap
end
end GapChain.Thermal
