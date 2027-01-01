import Thermal.ScaleInformation
import Thermal.Sharp

/-! Test the same information at the calibrated coupling.
All estimates on the right scale remain hypotheses. -/

namespace GapChain.Thermal
open Filter Wilson Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem info_pass {β r : ℝ} (hb : 0 < β) {t : ℕ} (hn : 3 ≤ period t)
    {s : List (Edge (testCube t))} (hs : ∀ e, e ∈ s)
    (hi : 2 * boundaryInfo β t s ≤ Real.log (1 + 84/1765 * slack r (period t))) :
    passesAt β r (period t) := by
  have hu : 0 < slack r (period t) := Real.exp_pos _
  exact (pressure_le (by positivity : 0 < 1 + 84/1765 * slack r (period t))).mp
    ((info_pressure hb hn hs []).2.trans hi)

theorem fixed_info_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      ∃ s : List (Edge (testCube t)), (∀ e, e ∈ s) ∧
        boundaryInfo (betaAt L M (K j) g₀) t s ≤ Real.log (1807/1765)/2) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply test_gap hL h (div_pos (Real.log_pos (by norm_num)) hT)
  unfold Test
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,s,hs,hi⟩
  refine ⟨period t,hn,info_pass (h.beta_pos j) (by omega) hs ?_⟩
  have he : -Real.log 2 ≤ -(Real.log 2 / T * mesh L K j) * ((period t:ℝ)+4) := by
    have hl := Real.log_pos (by norm_num : (1:ℝ) < 2)
    field_simp
    linarith only [ht]
  have hw := Real.exp_le_exp.mpr he
  rw [Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ) < 2)] at hw
  refine le_trans (b := Real.log (1807/1765)) (by linarith only [hi]) ?_
  apply Real.log_le_log (by norm_num)
  unfold slack
  linarith only [hw]

theorem info_required (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ t : ℕ, 800 ≤ period t →
      ∀ s : List (Edge (testCube t)), (∀ e, e ∈ s) →
        Real.log (1 + 84/1765 * slack (D * mesh L K j) (period t)) <
          2 * boundaryInfo (betaAt L M (K j) g₀) t s := by
  obtain ⟨D,hd,hh⟩ := ratio_floor hL h hr
  refine ⟨D,hd,?_⟩
  filter_upwards [hh] with j hj t hn s hs
  exact lt_of_not_ge fun hu => hj _ hn (info_pass (h.beta_pos j) (by omega) hs hu)

#print axioms info_pass
#print axioms fixed_info_gap
#print axioms info_required
end
end GapChain.Thermal
