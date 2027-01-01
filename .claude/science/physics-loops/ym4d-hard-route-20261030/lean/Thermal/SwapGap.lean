import Thermal.SwapBound
import Thermal.SquareGap

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

def swapTestAt (β d : ℝ) (t : ℕ) :=
  ∃ s l : List (Edge (testCube t)), pointsDown s ∧ pointsDown l ∧
    1400 * swapSum s l (cylinder β (testCube t) t) ≤ d * Z β (period t) (testCube t)

theorem swap_pass {β d : ℝ} {t : ℕ} (h : swapTestAt β d t) : squareTestAt β d t := by
  obtain ⟨s,l,hs,hl,he⟩ := h
  exact ⟨s,l,hs,hl,by linarith only [he,sum_swap s l (cylinder_strict β (testCube t) t)]⟩

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem swap_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧
      swapTestAt (betaAt L M (K j) g₀) (slack (m*mesh L K j) (period t)) t) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply square_gap hL h hm
  refine hp.mono ?_
  rintro j ⟨t,hn,ht⟩
  exact ⟨t,hn,swap_pass ht⟩

theorem fixed_swap_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      swapTestAt (betaAt L M (K j) g₀) (1/2) t) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_square_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,hs⟩
  exact ⟨t,hn,ht,swap_pass hs⟩

#print axioms swap_pass
#print axioms swap_gap
#print axioms fixed_swap_gap
end
end GapChain.Thermal
