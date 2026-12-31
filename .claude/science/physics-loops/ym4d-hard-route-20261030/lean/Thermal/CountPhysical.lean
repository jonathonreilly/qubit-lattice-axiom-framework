import Thermal.Extraction
import Thermal.CountRate
import Thermal.LogRank

/-! The box and the counting slope are free to vary along the
same cutoff sequence that gives the fixed observable. -/

namespace GapChain.Thermal
open Filter ShortSteps Wilson.Assembly
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def RankFits (T : TorusData) (s : ℕ) : Prop :=
  0 < s ∧ ∃ n : ℕ, 800 ≤ n ∧ 36*s ≤ n ∧ RankBound (T.spectrum (cube (2*n))) s

theorem fits_lower {T : TorusData} (hb : BddAbove (rates T)) {s : ℕ} (h : RankFits T s) :
    Real.log 2 / 2 ≤ best T * s := by
  obtain ⟨hs,n,hn,hu,hh⟩ := h
  exact rank_lower hb hs hn hu hh

theorem calibrated_rank (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ j in atTop, ∀ s, RankFits (boxData h j) s → c ≤ mesh L K j * s := by
  obtain ⟨D,hd,hl⟩ := calibrated_limit hL h hr
  refine ⟨Real.log 2 / 2 / D,div_pos (div_pos (Real.log_pos (by norm_num))
    (by norm_num)) hd,?_⟩
  filter_upwards [hl] with j hj
  intro s hs
  rw [div_le_iff₀' hd,← mul_assoc]
  exact (fits_lower hj.1 hs).trans (mul_le_mul_of_nonneg_right hj.2.2.1 (Nat.cast_nonneg _))

theorem rank_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) {m : ℝ} (hm : 0 < m)
    (hf : ∃ᶠ j in atTop, ∃ s, RankFits (boxData h j) s ∧ m * mesh L K j * s ≤ Real.log 2 / 2) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  obtain ⟨_,_,hl⟩ := calibrated_limit hL h hr
  apply best_gap hL h hm
  intro r _ hu
  refine (hf.and_eventually hl).mono ?_
  rintro j ⟨⟨s,hs,he⟩,hj⟩
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  have hh := he.trans (fits_lower hj.1 hs)
  exact (mul_lt_mul_of_pos_right hu ha).trans_le
    (le_of_mul_le_mul_right hh (by exact_mod_cast hs.1 : (0:ℝ) < s))

theorem count_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) {m : ℝ} (hm : 0 < m)
    (hf : ∀ r, 0 < r → r < m → ∃ᶠ j in atTop, ∃ t : ℕ,
      800 ≤ t ∧ r*mesh L K j ≤ (t:ℝ)^2/2 ∧ Pass (h.beta_pos j) t (r*mesh L K j)) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  obtain ⟨_,_,hl⟩ := calibrated_limit hL h hr
  apply best_gap hL h hm
  intro r hr' hu
  refine ((hf r hr' hu).and_eventually hl).mono ?_
  rintro j ⟨hh,hj⟩
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact (counting_iff (hβ := h.beta_pos j) hj.1 (mul_pos hr' ha).le).mpr hh

#print axioms fits_lower
#print axioms calibrated_rank
#print axioms rank_gap
#print axioms count_gap
end
end GapChain.Thermal
