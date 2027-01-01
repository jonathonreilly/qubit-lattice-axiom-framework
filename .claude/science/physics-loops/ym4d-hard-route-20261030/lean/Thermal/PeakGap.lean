import Thermal.Prefix
import Thermal.BoundaryGap

namespace GapChain.Thermal
open Filter Wilson.Assembly
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem calibrated_link_floor (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ t : ℕ, 3 ≤ period t →
      ∀ T : ℝ, mesh L K j * period t ≤ T →
        Real.exp (-D*T) * mesh L K j ^ 3 <
          9600*T^3 * linkPeak (betaAt L M (K j) g₀) t := by
  obtain ⟨D,hd,hh⟩ := calibrated_limit hL h hr
  refine ⟨D+1, by linarith,?_⟩
  filter_upwards [hh] with j hj
  intro t hn T ht
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact link_floor (h.beta_pos j) ha (by linarith)
    (hj.2.2.1.trans_lt (mul_lt_mul_of_pos_right (lt_add_one D) ha)) hn ht

theorem link_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 3 ≤ period t ∧ mesh L K j * period t ≤ T ∧
      19200*T^3 * linkPeak (betaAt L M (K j) g₀) t ≤ mesh L K j ^ 3) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply boundary_gap hL h (div_pos (Real.log_pos (by norm_num)) hT)
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,hj⟩
  exact link_pass (h.beta_pos j) (mesh_pos (by have := hL.2; omega : 0 < L) K j) hT hn ht hj

theorem calibrated_prefix (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ t : ℕ, 3 ≤ period t →
      ∀ s : List (Wilson.Edge (testCube t)), FullOrder s →
      ∃ u e v, s = u ++ e :: v ∧
        Real.exp (-(D*mesh L K j)*period t) *
          costMass (cylinder (betaAt L M (K j) g₀) (testCube t) t) <
        400 * linkCount t * linkCost (cylinder (betaAt L M (K j) g₀) (testCube t) t) u e := by
  obtain ⟨D,hd,hh⟩ := calibrated_limit hL h hr
  refine ⟨D+1, by linarith,?_⟩
  filter_upwards [hh] with j hj
  intro t hn s hs
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact prefix_witness (h.beta_pos j) hn
    (hj.2.2.1.trans_lt (mul_lt_mul_of_pos_right (lt_add_one D) ha)) hs

theorem prefix_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 3 ≤ period t ∧
      ∃ s : List (Wilson.Edge (testCube t)), FullOrder s ∧ ∀ u e v, s = u ++ e :: v →
        400 * linkCount t * linkCost (cylinder (betaAt L M (K j) g₀) (testCube t) t) u e ≤
        Real.exp (-(m*mesh L K j)*period t) *
          costMass (cylinder (betaAt L M (K j) g₀) (testCube t) t)) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply boundary_gap hL h hm
  refine hp.mono ?_
  rintro j ⟨t,hn,s,hs,hj⟩
  exact prefix_test (h.beta_pos j) hn hs hj

#print axioms calibrated_prefix
#print axioms prefix_gap
#print axioms calibrated_link_floor
#print axioms link_gap
end
end GapChain.Thermal
