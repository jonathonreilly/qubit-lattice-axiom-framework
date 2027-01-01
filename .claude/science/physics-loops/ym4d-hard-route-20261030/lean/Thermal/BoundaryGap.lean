import Thermal.BoundaryBelow
import Thermal.Extraction

/-! Physical scaling is a separate obligation. At each cutoff the
size and ordering can be chosen after the coupling and the rate. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem calibrated_boundary_iff (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (m : ℝ) :
    (∀ r, 0 < r → r < m → ∃ᶠ j in atTop, r*mesh L K j < best (boxData h j)) ↔
    (∀ r, 0 < r → r < m → ∃ᶠ j in atTop, BoundaryTest (betaAt L M (K j) g₀) (r*mesh L K j)) := by
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K
  constructor
  · intro h₁ r hr hu
    exact (h₁ r hr hu).mono fun j hj =>
      boundary_test_of_lt (h.beta_pos j) (mul_pos hr (ha j)) hj
  · intro h₂ r hr hu
    obtain ⟨a,hl,hh⟩ := exists_between hu
    have hp := hr.trans hl
    exact (h₂ a hp hh).mono fun j hj =>
      (mul_lt_mul_of_pos_right hl (ha j)).trans_le
        (boundary_rate (h.beta_pos j) (mul_pos hp (ha j)) hj)

theorem boundary_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, BoundaryTest (betaAt L M (K j) g₀) (m*mesh L K j)) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply best_gap hL h hm
  intro r _ hu
  refine hp.mono ?_
  intro j hj
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact (mul_lt_mul_of_pos_right hu ha).trans_le (boundary_rate (h.beta_pos j) (mul_pos hm ha) hj)

#print axioms calibrated_boundary_iff
#print axioms boundary_gap
end
end GapChain.Thermal
