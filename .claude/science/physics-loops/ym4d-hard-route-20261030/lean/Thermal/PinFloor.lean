import Thermal.PinPhysical

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- On a rich extraction, even the retained fields cannot have
uniformly vanishing information at bounded physical times. -/
theorem pin_physical_floor (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S)
    (T : ℝ) : ∃ c : ℝ, 0 < c ∧
      ∀ᶠ j in atTop, ∀ t : ℕ, 800 ≤ period t → mesh L K j * ((period t:ℝ)+4) ≤ T →
        ¬ pinSmall (betaAt L M (K j) g₀) t c := by
  obtain ⟨D,hd,hh⟩ := info_required hL hw.inputs hr
  let c := Real.log (1+84/1765 * Real.exp (-D*T))/4
  have hc : 0 < c := div_pos (Real.log_pos (lt_add_of_pos_right _ (by positivity))) (by norm_num)
  refine ⟨c,hc,?_⟩
  filter_upwards [hh,pin_physical_error hL hw T hc] with j h he t hn ht
  rintro ⟨r,l,d,hk,hs,hu,hi⟩
  let s := (Finset.univ : Finset (Edge (testCube t))).toList
  have hf := h t hn s (fun e => Finset.mem_toList.mpr (Finset.mem_univ e))
  have hv : (testCube t).Valid := by
    exact ⟨by change 3 ≤ 2*period t; omega,by change 3 ≤ 2*period t; omega,
      by change 3 ≤ 2*period t; omega⟩
  have hb := hw.inputs.beta_pos j
  have hm := pin_transfer hb ((pin_depth_pos hb).trans_le hk) hv
    (by change 2*period t % 2 = 0; omega) (by change 2*period t % 2 = 0; omega) hs hu hi s
  have hp : Real.exp (-D*T) ≤ slack (D * mesh L K j) (period t) := by
    apply Real.exp_le_exp.mpr
    linarith only [mul_le_mul_of_nonneg_left ht hd.le]
  have hl : 4*c ≤ Real.log (1+84/1765 * slack (D * mesh L K j) (period t)) := by
    unfold c
    rw [mul_div_cancel₀ _ (by norm_num : (4:ℝ) ≠ 0)]
    exact Real.log_le_log (by positivity)
      (add_le_add le_rfl (mul_le_mul_of_nonneg_left hp (by norm_num)))
  linarith only [hl,hf,hm,he t d ht hk]

#print axioms pin_physical_floor
end
end GapChain.Thermal
