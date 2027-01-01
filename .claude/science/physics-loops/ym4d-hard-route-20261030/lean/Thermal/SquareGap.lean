import Thermal.SquareTrace
import Thermal.Sharp

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

def squareTestAt (β d : ℝ) (t : ℕ) :=
  ∃ s l : List (Edge (testCube t)), pointsDown s ∧ pointsDown l ∧
    700 * squareSum s l _ (cylinder_strict β (testCube t) t) ≤
      d * Z β (period t) (testCube t)

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem square_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧
      squareTestAt (betaAt L M (K j) g₀) (slack (m*mesh L K j) (period t)) t) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply exact_tail_gap hL h hm
  unfold Tail
  refine hp.mono ?_
  rintro j ⟨t,hn,s,l,hs,hl,he⟩
  have hr := mul_pos hm (mesh_pos (by have := hL.2; omega : 0 < L) K j)
  have hw : 3 ≤ 2*period t := by omega
  have hv : (testCube t).Valid := ⟨hw,hw,hw⟩
  have ht : 42 * (torusData _ (h.beta_pos j)).seed (period t) ≤ slack (m*mesh L K j) (period t) :=
    square_trace (h.beta_pos j) hv (by omega) hs hl (Real.exp_pos _).le (slack_le hr _) he
  refine ⟨1,0,(arbitrarily_large _ hr hn ht).mono ?_⟩
  rintro n ⟨hn',hu⟩
  rw [pow_zero,one_mul,one_mul]
  have hs' : slack (m*mesh L K j) n ≤ Real.exp (-(m*mesh L K j)*n) :=
    Real.exp_le_exp.mpr (by linarith)
  have hb := (pressure_bounds (h.beta_pos j) (by omega : 3 ≤ n)).2
  linarith only [hb,hu,hs',seed_nonneg (torusData _ (h.beta_pos j)) n]

theorem fixed_square_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      squareTestAt (betaAt L M (K j) g₀) (1/2) t) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply square_gap hL h (div_pos (Real.log_pos (by norm_num)) hT)
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,s,l,hs,hl,he⟩
  have hw : -Real.log 2 ≤ -(Real.log 2 / T * mesh L K j) * ((period t:ℝ)+4) := by
    have hh := Real.log_pos (by norm_num : (1:ℝ) < 2)
    field_simp
    linarith only [ht]
  have hu := Real.exp_le_exp.mpr hw
  rw [Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ) < 2),← one_div] at hu
  have hm : 0 < Z (betaAt L M (K j) g₀) (period t) (testCube t) := by
    rw [period,← cost_eq_Z (h.beta_pos j)]
    exact cost_pos (cylinder_strict _ _ _)
  exact ⟨t,hn,s,l,hs,hl,he.trans (mul_le_mul_of_nonneg_right hu hm.le)⟩

#print axioms square_gap
#print axioms fixed_square_gap
end
end GapChain.Thermal
