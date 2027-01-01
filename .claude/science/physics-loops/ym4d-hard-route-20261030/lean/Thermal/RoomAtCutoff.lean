import Thermal.RoomExponent
import Thermal.RoomSignal
import Thermal.Extraction

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem room_calibrated_speed (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S)
    (k p : ℕ) : ∀ᶠ j in atTop, best (boxData hw.inputs j) < roomSpeed k p := by
  obtain ⟨D,hd,h⟩ := calibrated_limit hL hw.inputs hr
  have hl : 0 < L := by have := hL.2; omega
  have hc := room_speed_pos k p
  have he := half_pos hc
  filter_upwards [h,beta_fits hL hw hd he,sign_scales (T := 1) hL hw he] with j hj hf hs
  have hb : 1 ≤ betaAt L M (K j) g₀ := by linarith only [hs.1,hs.2.1]
  have hu := mul_le_mul_of_nonneg_left (le_mul_of_one_le_right hd.le hb) (mesh_pos hl K j).le
  exact hj.2.2.1.trans_lt (by linarith only [hc,hf,hu])

theorem room_calibrated_rate (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S)
    (k p : ℕ) : ∀ᶠ j in atTop,
      let V := roomTrace (betaAt L M (K j) g₀) k p
      (∀ᶠ t in atTop, 0 < V t) ∧
      Tendsto (fun t => -Real.log (V t) / period (roomIndex p t)) atTop
        (nhds (best (boxData hw.inputs j))) := by
  filter_upwards [room_calibrated_speed hL hw hr k p] with j hj
  exact room_trace_limit (hw.inputs.beta_pos j) hj

def RoomCriterion (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (k p : ℕ) (m : ℝ) :=
  ∀ r, 0 < r → r < m → ∃ᶠ j in atTop, ∃ᶠ t in atTop,
    roomTrace (betaAt L M (K j) g₀) k p t ≤ Real.exp (-(r * mesh L K j)*period (roomIndex p t))

theorem room_criterion (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S)
    (k p : ℕ) (m : ℝ) :
    RoomCriterion L M g₀ K k p m ↔
      ∀ r, 0 < r → r < m → ∃ᶠ j in atTop, r*mesh L K j < best (boxData hw.inputs j) := by
  have he := room_calibrated_speed hL hw hr k p
  constructor
  · intro h r hr' hm
    obtain ⟨s,h₁,h₂⟩ := exists_between hm
    refine ((h s (hr'.trans h₁) h₂).and_eventually he).mono ?_
    rintro j ⟨hj,hc⟩
    have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
    by_contra! hn
    have hx := room_trace_lower (hw.inputs.beta_pos j) hc (hn.trans_lt (mul_lt_mul_of_pos_right h₁ ha))
    obtain ⟨_,hl,hu⟩ := (hj.and_eventually hx).exists
    exact hu.not_ge hl
  intro h r h₁ h₂
  refine ((h r h₁ h₂).and_eventually he).mono ?_
  rintro j ⟨hj,hc⟩
  exact ((room_trace_upper (hw.inputs.beta_pos j) hc hj).mono fun _ hh => hh.le).frequently

#print axioms room_calibrated_speed
#print axioms room_calibrated_rate
#print axioms room_criterion
end
end GapChain.Thermal
