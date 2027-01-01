import Thermal.PairRate
import Thermal.Rectangle
import Thermal.PeakGap

namespace GapChain.Thermal
open Filter Wilson.Assembly
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem pair_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ∃ t, 3 ≤ period t ∧
      PairTest (betaAt L M (K j) g₀) (m*mesh L K j) t) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply boundary_gap hL h hm
  refine hp.mono ?_
  rintro j ⟨t,hn,ht⟩
  exact pair_test (h.beta_pos j) hn ht

theorem calibrated_pair (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ t : ℕ, 3 ≤ period t →
      ¬ PairTest (betaAt L M (K j) g₀) (D*mesh L K j) t := by
  obtain ⟨D,hd,hh⟩ := calibrated_limit hL h hr
  refine ⟨D+1,by linarith,?_⟩
  filter_upwards [hh] with j hj
  intro t hn ht
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact (hj.2.2.1.trans_lt (mul_lt_mul_of_pos_right (lt_add_one D) ha)).not_ge
    (boundary_rate (h.beta_pos j) (mul_pos (by linarith) ha) (pair_test (h.beta_pos j) hn ht))

#print axioms pair_gap
#print axioms calibrated_pair
end
end GapChain.Thermal
