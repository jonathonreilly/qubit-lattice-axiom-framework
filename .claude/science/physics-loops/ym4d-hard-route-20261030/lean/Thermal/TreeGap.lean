import Thermal.ForestCost
import Thermal.TreeOrder
import Thermal.InfoGap

namespace GapChain.Thermal
open Filter Wilson Wilson.Assembly ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

theorem tree_information {R : Box} (hv : R.Valid) (β : ℝ) (t : ℕ) :
    ∃ s : List (Edge R), s.length = 2*Fintype.card (Vertex R) + 1 ∧
      s.Nodup ∧ pointsDown s ∧ ∀ l, boundaryInfo β t (s ++ l) = boundaryInfo β t s :=
  ⟨chordList hv,chord_count hv,Finset.nodup_toList _,chord_down hv,
    forest_info β t (chord_down hv)⟩

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- The calibrated information test may stop with a rooted forest still visible. -/
theorem forest_info_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      ∃ s : List (Edge (testCube t)), pointsDown s ∧
        boundaryInfo (betaAt L M (K j) g₀) t s ≤ Real.log (1807/1765)/2) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply fixed_info_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,s,hs,hi⟩
  refine ⟨t,hn,ht,s ++ Finset.univ.toList,by simp,?_⟩
  rw [forest_info _ _ hs]
  exact hi

#print axioms tree_information
#print axioms forest_info_gap
end
end GapChain.Thermal
