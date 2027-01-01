import Thermal.ForestCost
import Thermal.TotalError

namespace GapChain.Thermal
open Wilson MeasureTheory Kernel
noncomputable section

variable {R : Box} {k q : PairFn (Slice R)}

theorem gauge_front (β : ℝ) (R : Box) (t : ℕ) :
    endGauge (reverseEnds (cylinder β R t)) := by
  induction t with
  | zero => exact fun x y g => first_gauge β y x g
  | succ t ih =>
    intro x y g
    change cylinder β R (t+1) (gaugeAction R (y,g),x) = cylinder β R (t+1) (y,x)
    rw [cylinder_succ,cylinder_succ]
    exact integral_congr_ae (ae_of_all _ fun u =>
      congrArg (fun a : ℝ => a * transferKernel β R (u,x)) (ih u y g))

theorem gauge_front_hide (hg : endGauge (reverseEnds k)) (v : List (Edge R)) :
    endGauge (reverseEnds (hideAll v k)) := by
  induction v generalizing k with
  | nil => exact hg
  | cons e v ih =>
    refine ih (k := hidden e k) ?_
    intro x y g
    change √(∫ h, k (put e h (gaugeAction R (y,g),x)) ^ 2 ∂linkHaar) =
      √(∫ h, k (put e h (y,x)) ^ 2 ∂linkHaar)
    exact congrArg Real.sqrt (integral_congr_ae (ae_of_all _ fun h =>
      congrArg (fun a : ℝ => a ^ 2) (hg ((rotateLink e h)⁻¹*x) y g)))

theorem forest_pair_split {s : List (Edge R)} (hs : pointsDown s) (e : Edge R)
    (hk : StrictAmp k) (hq : StrictAmp q) (he : SameEnd k q) (hf : finalOnly q)
    (hg : endGauge (reverseEnds k)) :
    linkInformation e k q = along s (fun u f => pairCost f e (omitFirst u k)) := by
  have hp := omitFirst_pos s hk
  have hr : finalOnly (omitFirst s k) := fun x y => forest_constant hs hg y x
  have hm : SameEnd (omitFirst s k) q :=
    fun w hw => (omitFirst_end s k w hw).symm.trans (he w hw)
  have hl := link_minimal e hp hq hp hm hf hr
  have hz : linkInformation e (omitFirst s k) (omitFirst s k) = 0 := by simp [linkInformation,logDist]
  rw [hz] at hl
  rw [front_sum s e hk hq hf,le_antisymm hl (link_nonneg e hp hq),add_zero]

theorem forest_pairs {s : List (Edge R)} (hs : pointsDown s) (l : List (Edge R))
    (hk : StrictAmp k) (hg : endGauge (reverseEnds k)) :
    pairSum s l k = mutualCost l k := by
  rw [pairSum,mutualCost,← along_chain]
  congr 1
  funext v e
  exact (forest_pair_split hs e (hide_positive v hk) (hide_positive v (last_pos (marginal_pos hk)))
    (hide_end v (marginal_end k)) (hide_final v (fun _ _ => rfl)) (gauge_front_hide hg v)).symm

theorem forest_energy {s l : List (Edge R)} (hs : pointsDown s)
    (hk : StrictAmp k) (hg : endGauge (reverseEnds k))
    {H : AdditiveFits R} (hh : AllowedAt s l H) :
    mutualCost l k ≤ energySum s l hk H := by
  rw [← forest_pairs hs l hk hg]
  refine along_le l _ _ fun v e z hz => along_le s _ _ fun u f w hw => ?_
  obtain ⟨a,b,ha,hb,he⟩ := hh v e z hz u f w hw
  simpa only [he] using pair_energy f e (twoEnds_pos hk u v) ha hb

#print axioms gauge_front
#print axioms gauge_front_hide
#print axioms forest_pair_split
#print axioms forest_pairs
#print axioms forest_energy
end
end GapChain.Thermal
