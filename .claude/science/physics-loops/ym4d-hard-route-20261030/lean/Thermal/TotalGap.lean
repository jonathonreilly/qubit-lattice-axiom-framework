import Thermal.TotalRate
import Thermal.PairGap

namespace GapChain.Thermal
open Filter Wilson.Assembly
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem total_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ∃ t, 3 ≤ period t ∧
      TotalTest (betaAt L M (K j) g₀) (m*mesh L K j) t) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply boundary_gap hL h hm
  refine hp.mono ?_
  rintro j ⟨t,hn,ht⟩
  exact total_test hn ht

theorem fixed_total_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 3 ≤ period t ∧ mesh L K j * period t ≤ T ∧
      ∃ (s l : List (Wilson.Edge (testCube t))) (H : AdditiveFits (testCube t)),
        FullOrder s ∧ FullOrder l ∧ AllowedAt s l H ∧
        800 * energySum s l (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t) H ≤
          Wilson.Z (betaAt L M (K j) g₀) (period t) (testCube t)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply total_gap hL h (div_pos (Real.log_pos (by norm_num)) hT)
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,s,l,H,hs,hl,hh,hu⟩
  refine ⟨t,hn,s,l,H,hs,hl,hh,?_⟩
  have he : -Real.log 2 ≤ -(Real.log 2 / T * mesh L K j) * period t := by
    have hl := Real.log_pos (by norm_num : (1:ℝ) < 2)
    field_simp
    linarith only [ht]
  have hw := Real.exp_le_exp.mpr he
  rw [Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ) < 2),← one_div] at hw
  have hm : 0 < Wilson.Z (betaAt L M (K j) g₀) (period t) (testCube t) := by
    rw [period,← cost_eq_Z (h.beta_pos j)]
    exact cost_pos (cylinder_strict _ _ _)
  linarith only [hu,mul_le_mul_of_nonneg_right hw hm.le]

theorem calibrated_total (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ t : ℕ, 3 ≤ period t →
      ∀ (s l : List (Wilson.Edge (testCube t))) (H : AdditiveFits (testCube t)),
        FullOrder s → FullOrder l → AllowedAt s l H →
        Real.exp (-(D*mesh L K j)*period t) * Wilson.Z (betaAt L M (K j) g₀) (period t) (testCube t) <
          400 * energySum s l (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t) H := by
  obtain ⟨D,hd,hh⟩ := calibrated_limit hL h hr
  refine ⟨D+1,by linarith,?_⟩
  filter_upwards [hh] with j hj
  intro t hn s l H hs hl hH
  by_contra! ht
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  have hu : TotalTest (betaAt L M (K j) g₀) ((D+1)*mesh L K j) t :=
    ⟨s,l,H,hs,hl,hH,ht⟩
  exact (hj.2.2.1.trans_lt (mul_lt_mul_of_pos_right (lt_add_one D) ha)).not_ge
    (boundary_rate (h.beta_pos j) (mul_pos (by linarith) ha) (total_test hn hu))

#print axioms total_gap
#print axioms fixed_total_gap
#print axioms calibrated_total
end
end GapChain.Thermal
