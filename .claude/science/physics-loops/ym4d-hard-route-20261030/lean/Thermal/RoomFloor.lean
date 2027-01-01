import Thermal.RoomPhysical
import Thermal.PinLimit

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- The very same bounded statistic in the upper test has positive
excess under the joint law at every bounded physical time scale. -/
theorem room_physical_floor (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ T : ℝ, ∀ᶠ j in atTop, ∀ t k r l d : ℕ,
      800 ≤ period t → mesh L K j * ((period t:ℝ)+4) ≤ T →
      roomDepth (betaAt L M (K j) g₀) k ≤ d → r+d < l → l+d ≤ t+1 →
      Real.exp (-D*T)/200 < roomValue (betaAt L M (K j) g₀) k t r l d := by
  have hl : 0 < L := by have := hL.2; omega
  obtain ⟨D,hD,h⟩ := ratio_floor hL hw.inputs hr
  refine ⟨D,hD,fun T => ?_⟩
  have hc : 0 < Real.exp (-D*T)/200 := by positivity
  filter_upwards [h,room_physical_error hL hw T hc] with j hj he t k r l d hn ht hd hg hs
  apply lt_of_not_ge
  intro hv
  have ha := hw.inputs.beta_pos j
  apply hj (period t) hn
  apply room_value_pass (k := k) ha (by omega) ((room_depth_pos ha k).trans_le hd) hg hs
    (mul_pos hD (mesh_pos hl K j))
  have hp : Real.exp (-D*T) ≤ slack (D * mesh L K j) (period t) := by
    apply Real.exp_le_exp.mpr
    linarith only [mul_le_mul_of_nonneg_left ht hD.le]
  linarith only [hp,hv,he t k d ht hd]

def roomSignal (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (T D : ℝ) (k : ℕ) :=
  ∀ᶠ j in atTop,
    let β := betaAt L M (K j) g₀
    let d := roomDepth β k
    ∃ t l : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧ d < l ∧ l+d = t+1 ∧
      T/8 ≤ mesh L K j * ((l:ℝ)-d) ∧ Real.exp (-D*T)/200 < roomValue β k t 0 l d

theorem room_survival (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ T : ℝ, 0 < T → ∀ k, roomSignal L M g₀ K T D k := by
  have hl : 0 < L := by have := hL.2; omega
  obtain ⟨D,hD,h⟩ := room_physical_floor hL hw hr
  refine ⟨D,hD,fun T hT k => ?_⟩
  filter_upwards [h T,room_physical_depth hL hw k (show 0 < T/4096 by positivity)] with j hj hd
  obtain ⟨t,l,hn,ht,hs,he,hg⟩ := pin_separation (mesh_pos hl K j) hT
    (room_depth_pos (hw.inputs.beta_pos j) k) hd
  exact ⟨t,l,hn,ht,hs,he,hg,hj t k 0 l _ hn ht le_rfl (by simpa using hs) he.le⟩

#print axioms room_physical_floor
#print axioms room_survival
end
end GapChain.Thermal
