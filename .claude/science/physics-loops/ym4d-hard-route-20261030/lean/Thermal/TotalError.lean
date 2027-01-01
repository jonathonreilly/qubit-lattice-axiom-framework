import Thermal.OrderedSum
import Thermal.PairFit

/-! Sum the squared errors directly. There is no factor from
the number of pairs in either comparison with mutual cost. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k : PairFn (Slice R)} {β : ℝ}

abbrev AdditiveFits (R : Box) :=
  List (Edge R) → Edge R → List (Edge R) → Edge R → PairFn (Slice R)

def AllowedAt (s l : List (Edge R)) (H : AdditiveFits R) :=
  ∀ v e z, l = v ++ e :: z → ∀ u f w, s = u ++ f :: w → Allowed f e (H u f v e)

def energySum (s l : List (Edge R)) (hk : StrictAmp k) (H : AdditiveFits R) :=
  along l fun v e => along s fun u f =>
    errorEnergy (twoEnds k u v) (recoupled f e _ (twoEnds_pos hk u v))
      (twoEnds_pos hk u v) (H u f v e)

theorem total_lower {s l : List (Edge R)} (hs : ∀ f, f ∈ s) (hk : StrictAmp k)
    {H : AdditiveFits R} (hh : AllowedAt s l H) :
    mutualCost l k ≤ energySum s l hk H := by
  rw [← pairSum_eq hs l hk]
  refine along_le l _ _ fun v e z hz => along_le s _ _ fun u f w hw => ?_
  obtain ⟨a,b,ha,hb,he⟩ := hh v e z hz u f w hw
  simpa only [he] using pair_energy f e (twoEnds_pos hk u v) ha hb

def independentFit (hk : StrictAmp k) : AdditiveFits R :=
  fun u f v e => ampLog _ (recoupled_pos f e (twoEnds_pos hk u v))

theorem independent_allowed (s l : List (Edge R)) (hk : StrictAmp k) :
    AllowedAt s l (independentFit hk) := by
  exact fun v e _ _ u f _ _ => allowed_recoupled (twoEnds_pos hk u v) f e

theorem total_upper {s : List (Edge R)} (hs : ∀ f, f ∈ s) (l : List (Edge R))
    (hb : 0 < β) (hk : StrictAmp k) (ht : LinkStable β k) :
    energySum s l hk (independentFit hk) ≤ 4*(1+12*β)^2 * mutualCost l k := by
  rw [← pairSum_eq hs l hk,pairSum,← along_scale]
  refine along_le l _ _ fun v e _ _ => ?_
  rw [← along_scale]
  exact along_le s _ _ fun u f _ _ => independent_one hb
    (twoEnds_pos hk u v) (twoEnds_stable hk ht u v) f e

#print axioms total_lower
#print axioms independent_allowed
#print axioms total_upper
end
end GapChain.Thermal
