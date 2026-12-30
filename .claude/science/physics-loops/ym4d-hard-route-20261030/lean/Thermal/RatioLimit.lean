import Thermal.Extremum

namespace GapChain.Thermal
open Filter
noncomputable section

/-- Largest excited eigenvalue relative to the vacuum, with multiplicities. -/
def largest (B : BoxSpectrum) := ⨆ i, B.ratio i

theorem largest_le (B : BoxSpectrum) {x : ℝ} :
    largest B ≤ x ↔ ∀ i, B.ratio i ≤ x := by
  have h : BddAbove (Set.range B.ratio) := ⟨1,by rintro _ ⟨i,rfl⟩; exact B.le_one i⟩
  exact ⟨fun hx i => (le_ciSup h i).trans hx,fun hh => ciSup_le hh⟩

theorem no_spikes {T : TorusData} (hb : BddAbove (rates T)) (hd : 0 < best T)
    {g : ℝ} (hg : best T < g) :
    ∀ᶠ n in atTop, ¬ Below (T.spectrum (cube (2*n))) g := by
  obtain ⟨r,hr,hu⟩ := exists_between
    (show max 0 ((4*best T-g)/3) < best T from max_lt hd (by linarith))
  have hp := (max_lt_iff.mp hr).1
  have ht := (max_lt_iff.mp hr).2
  apply not_frequently.mp
  intro hf
  have h := boost hp (fit_below hp hu) (hu.trans hg) hf
  have hm := le_csSup hb (show (3*r+g)/4 ∈ rates T from
    Or.inr ⟨by linarith,h⟩)
  change _ ≤ best T at hm
  linarith

theorem ratio_limit {T : TorusData} (hb : BddAbove (rates T)) (hd : 0 < best T) :
    Tendsto (fun n : ℕ => largest (T.spectrum (cube (2*n)))) atTop
      (nhds (Real.exp (-best T))) := by
  apply tendsto_order.mpr
  constructor
  · intro x hx
    obtain ⟨g,hg,hxg⟩ : ∃ g : ℝ, best T < g ∧ x ≤ Real.exp (-g) := by
      by_cases hp : 0 < x
      · exact ⟨-Real.log x,by linarith [(Real.log_lt_iff_lt_exp hp).mpr hx],
          by rw [neg_neg,Real.exp_log hp]⟩
      · exact ⟨best T+1,by linarith,by linarith [Real.exp_pos (-(best T+1))]⟩
    filter_upwards [no_spikes hb hd hg] with n hn
    exact lt_of_le_of_lt hxg (lt_of_not_ge fun h => hn ((largest_le _).mp h))
  · intro x hx
    have hp := (Real.exp_pos _).trans hx
    obtain ⟨r,hr,hu⟩ := exists_between (show max 0 (-Real.log x) < best T from
      max_lt hd (by linarith [(Real.lt_log_iff_exp_lt hp).mpr hx]))
    have hr' := (max_lt_iff.mp hr).1
    filter_upwards [propagate_rate hr' (fit_below hr' hu)] with n hn
    exact lt_of_le_of_lt ((largest_le _).mpr hn.1)
      ((Real.lt_log_iff_exp_lt hp).mp (by linarith [(max_lt_iff.mp hr).2]))

#print axioms largest_le
#print axioms no_spikes
#print axioms ratio_limit
end
end GapChain.Thermal
