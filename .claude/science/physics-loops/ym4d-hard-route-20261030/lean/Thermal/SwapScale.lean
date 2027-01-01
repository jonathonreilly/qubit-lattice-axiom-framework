import Thermal.SwapGap
import Thermal.SquareRate
import Thermal.Extraction

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- Richness forces a positive error on bounded physical periods.
The constant in the exponential is existential. -/
theorem calibrated_squares (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ t : ℕ, 800 ≤ period t →
      ∀ s l : List (Edge (testCube t)), pointsDown s → pointsDown l →
        slack (D*mesh L K j) (period t) * Z (betaAt L M (K j) g₀) (period t) (testCube t) <
          700 * squareSum s l _ (cylinder_strict (betaAt L M (K j) g₀) (testCube t) t) := by
  obtain ⟨D,hd,hh⟩ := calibrated_limit hL h hr
  refine ⟨D+1,by linarith,?_⟩
  filter_upwards [hh] with j hj
  intro t hn s l hs hl
  by_contra! he
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  have hm : 0 < (D+1) * mesh L K j := by positivity
  exact (hj.2.2.1.trans_lt (mul_lt_mul_of_pos_right (lt_add_one D) ha)).not_ge
    (square_rate (h.beta_pos j) hm hn ⟨s,l,hs,hl,he⟩)

theorem calibrated_swaps (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ T : ℝ, ∀ t : ℕ, 800 ≤ period t →
      mesh L K j * ((period t:ℝ)+4) ≤ T →
      ∀ s l : List (Edge (testCube t)), pointsDown s → pointsDown l →
        Real.exp (-D*T) * Z (betaAt L M (K j) g₀) (period t) (testCube t) <
          1400 * swapSum s l (cylinder (betaAt L M (K j) g₀) (testCube t) t) := by
  obtain ⟨D,hd,hh⟩ := calibrated_squares hL h hr
  refine ⟨D,hd,?_⟩
  filter_upwards [hh] with j hj
  intro T t hn ht s l hs hl
  have hw : Real.exp (-D*T) ≤ slack (D*mesh L K j) (period t) :=
    Real.exp_le_exp.mpr (by linarith only [mul_le_mul_of_nonneg_left ht hd.le])
  have hk := cylinder_strict (betaAt L M (K j) g₀) (testCube t) t
  have hm : 0 < Z (betaAt L M (K j) g₀) (period t) (testCube t) := by
    rw [period,← cost_eq_Z (h.beta_pos j)]
    exact cost_pos hk
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right hw hm.le)
    (by linarith only [hj t hn s l hs hl,sum_swap s l hk])

#print axioms calibrated_squares
#print axioms calibrated_swaps
end
end GapChain.Thermal
