import Thermal.ForestPairs
import Thermal.TotalGap

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

variable {β r : ℝ} {t : ℕ}

/-- Neither list has to integrate the final forest. -/
def forestTest (β r : ℝ) (t : ℕ) :=
  ∃ (s l : List (Edge (testCube t))) (H : AdditiveFits (testCube t)),
    pointsDown s ∧ pointsDown l ∧ AllowedAt s l H ∧
    400 * energySum s l (cylinder_strict β (testCube t) t) H ≤
      Real.exp (-r*period t) * Z β (period t) (testCube t)

theorem forest_pass (hn : 3 ≤ period t) (h : forestTest β r t) : BoundaryTest β r := by
  obtain ⟨s,l,H,hs,hl,hh,hb⟩ := h
  have hk := cylinder_strict β (testCube t) t
  let a : List (Edge (testCube t)) := Finset.univ.toList
  have he := forest_mutual hl a hk (cylinder_endGauge β (testCube t) t)
  have hp := he.trans_le (forest_energy hs hk (gauge_front β (testCube t) t) hh)
  have hall : ∀ f, f ∈ l ++ a :=
    fun f => List.mem_append.mpr (Or.inr (Finset.mem_toList.mpr (Finset.mem_univ f)))
  exact ⟨t,hn,l ++ a,hall,_,marginal_pos hk,
    (mul_le_mul_of_nonneg_left hp (by norm_num : (0:ℝ) ≤ 400)).trans hb⟩

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem forest_energy_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, ∃ t, 3 ≤ period t ∧
      forestTest (betaAt L M (K j) g₀) (m*mesh L K j) t) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  apply boundary_gap hL h hm
  refine hp.mono ?_
  rintro j ⟨t,hn,ht⟩
  exact forest_pass hn ht

#print axioms forest_pass
#print axioms forest_energy_gap
end
end GapChain.Thermal
