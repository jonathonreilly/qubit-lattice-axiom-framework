import Thermal.SquareOrders
import Thermal.PairProjection
import Thermal.ForestPairs
import Thermal.ScaleInformation

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k p : PairFn (Slice R)} {s : List (Edge R)}

theorem penalty_floor (hk : StrictAmp k) (hp : StrictAmp p) :
    3/2 * amplitudeError k p ≤ fitPenalty k p := by
  have hi : Integrable (fun z => (k z - p z)^2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have ht : Integrable (fun z => tailPenalty (k z) (p z)) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport
      ((continuous_const.mul ((k.continuous.sub p.continuous).pow 2)).max
        ((k.continuous.pow 2).mul ((continuous_dist hk hp).sub continuous_const)))
      (HasCompactSupport.of_compactSpace _)
  rw [amplitudeError,← integral_const_mul]
  exact integral_mono (hi.const_mul _) ht fun _ => le_max_left _ _

theorem square_charge (hk : StrictAmp k) (f e : Edge R) :
    pairSquare k hk f e ≤ 2 * pairCost f e k := by
  have hu := product_penalty hk f e
  have he : fitAmp (ampLog _ (recoupled_pos f e hk)) = recoupled f e k hk := by
    ext z
    exact Real.exp_log (recoupled_pos f e hk z)
  rw [he] at hu
  unfold pairSquare
  linarith only [hu,penalty_floor hk (recoupled_pos f e hk)]

theorem square_upper (hs : pointsDown s) (l : List (Edge R))
    (hk : StrictAmp k) (hg : endGauge (reverseEnds k)) :
    squareSum s l k hk ≤ 2 * mutualCost l k := by
  rw [← forest_pairs hs l hk hg,pairSum,← along_scale]
  refine along_le l _ _ fun v e _ _ => ?_
  rw [← along_scale]
  exact along_le s _ _ fun u f _ _ => square_charge (twoEnds_pos hk u v) f e

theorem square_doubled {β : ℝ} {t : ℕ} (hb : 0 < β) (hn : 3 ≤ period t)
    {s : List (Edge (testCube (t+t+1)))} (hs : pointsDown s)
    (l : List (Edge (testCube (t+t+1)))) :
    squareSum s l _ (cylinder_strict β (testCube (t+t+1)) (t+t+1)) ≤
      (128 * Real.log (1+(Wilson.Assembly.torusData β hb).seed (period t))) *
        Z β (period (t+t+1)) (testCube (t+t+1)) := by
  have hk := cylinder_strict β (testCube (t+t+1)) (t+t+1)
  have ht := info_doubled hb hn l
  rw [boundaryInfo,div_le_iff₀ (cost_pos hk)] at ht
  rw [show period (t+t+1) = 2*(t+t+1+1) from rfl,← cost_eq_Z hb]
  exact (square_upper hs l hk (gauge_front _ _ _)).trans ht

#print axioms penalty_floor
#print axioms square_charge
#print axioms square_upper
#print axioms square_doubled
end
end GapChain.Thermal
