import Thermal.PairProjection
import Thermal.ForestPairs
import Thermal.TreeGap

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section

variable {R : Box} {k : PairFn (Slice R)} {s l : List (Edge R)}

def penaltySum (s l : List (Edge R)) (k : PairFn (Slice R)) (H : AdditiveFits R) :=
  along l fun v e => along s fun u f =>
    fitPenalty (twoEnds k u v) (fitAmp (H u f v e))

theorem penalty_upper (hs : pointsDown s) (l : List (Edge R))
    (hk : StrictAmp k) (hg : endGauge (reverseEnds k)) :
    penaltySum s l k (independentFit hk) ≤ 3 * mutualCost l k := by
  rw [← forest_pairs hs l hk hg,pairSum,← along_scale]
  refine along_le l _ _ fun v e _ _ => ?_
  rw [← along_scale]
  exact along_le s _ _ fun u f _ _ => product_penalty (twoEnds_pos hk u v) f e

theorem penalty_lower (hs : pointsDown s) (hk : StrictAmp k)
    (hg : endGauge (reverseEnds k)) {H : AdditiveFits R} (hh : AllowedAt s l H) :
    mutualCost l k ≤ penaltySum s l k H := by
  rw [← forest_pairs hs l hk hg]
  exact along_le l _ _ fun v e z hz => along_le s _ _ fun u f w hw =>
    pair_penalty (twoEnds_pos hk u v) (hh v e z hz u f w hw)

open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem penalty_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ mesh L K j * ((period t:ℝ)+4) ≤ T ∧
      ∃ (s l : List (Edge (testCube t))) (H : AdditiveFits (testCube t)),
        pointsDown s ∧ pointsDown l ∧ AllowedAt s l H ∧
        4 * penaltySum s l (cylinder (betaAt L M (K j) g₀) (testCube t) t) H ≤
          Real.log (1807/1765) * Z (betaAt L M (K j) g₀) (period t) (testCube t)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply forest_info_gap hL h hT
  refine hp.mono ?_
  rintro j ⟨t,hn,ht,s,l,H,hs,hl,hh,hp⟩
  refine ⟨t,hn,ht,l,hl,?_⟩
  have hk := cylinder_strict (betaAt L M (K j) g₀) (testCube t) t
  rw [boundaryInfo,div_le_iff₀ (cost_pos hk)]
  rw [period,← cost_eq_Z (h.beta_pos j)] at hp
  linarith only [hp,penalty_lower hs hk (gauge_front _ _ _) hh]

#print axioms penalty_upper
#print axioms penalty_lower
#print axioms penalty_gap
end
end GapChain.Thermal
