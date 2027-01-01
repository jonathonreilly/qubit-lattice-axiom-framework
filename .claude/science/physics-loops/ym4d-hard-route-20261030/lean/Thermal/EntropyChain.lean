import Thermal.EraseMean

/-! The cost is half the conditional relative entropy, integrated
with the unnormalized mass of the squared amplitude. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q : PairFn (Slice R)}

def logDist (k q : PairFn (Slice R)) (z : Slice R × Slice R) :=
  Real.log (k z) - Real.log (q z)

def information (k q : PairFn (Slice R)) :=
  ∫ z, k z^2 * logDist k q z ∂boundaryLaw R

def linkInformation (e : Edge R) (k q : PairFn (Slice R)) :=
  ∫ z, k z^2 * (logDist k q z - logDist (hidden e k) (hidden e q) z) ∂boundaryLaw R

def chainCost : List (Edge R) → PairFn (Slice R) → PairFn (Slice R) → ℝ
  | [],_,_ => 0
  | e :: s,k,q => linkInformation e k q + chainCost s (hidden e k) (hidden e q)

theorem continuous_dist (hk : StrictAmp k) (hq : StrictAmp q) : Continuous (logDist k q) :=
  (k.continuous.log (fun z => (hk z).ne')).sub (q.continuous.log fun z => (hq z).ne')

theorem erase_step (e : Edge R) (hk : StrictAmp k) (hq : StrictAmp q) :
    linkInformation e k q =
      information k q - information (hidden e k) (hidden e q) := by
  let w : PairFn (Slice R) := ⟨_,continuous_dist (hidden_pos e hk) (hidden_pos e hq)⟩
  have hw : FixedAt e w := by
    intro g z
    simp only [w,ContinuousMap.coe_mk,logDist,hidden_fixed _ _ g z]
  have he : information (hidden e k) (hidden e q) = weighted k w := weighted_erase e _ hw
  rw [he]
  have hi : Integrable (fun z => k z^2 * logDist k q z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hq)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z^2 * w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [information,weighted,← integral_sub hi hj]
  exact integral_congr_ae (ae_of_all _ fun z => mul_sub _ _ _)

theorem chain_identity (s : List (Edge R)) (hk : StrictAmp k) (hq : StrictAmp q) :
    chainCost s k q = information k q - information (hideAll s k) (hideAll s q) := by
  induction s generalizing k q with
  | nil => simp [hideAll,chainCost]
  | cons e s ih =>
    rw [chainCost,erase_step e hk hq,ih (hidden_pos e hk) (hidden_pos e hq),hideAll,hideAll]
    ring

#print axioms continuous_dist
#print axioms erase_step
#print axioms chain_identity
end
end GapChain.Thermal
