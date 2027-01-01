import Thermal.SwapShare

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

variable {k q : PairFn (Slice R)} {f e : Edge R}

/-- Charge the swap to a function of each of the two direct samples. -/
def coversSwap (f e : Edge R) (k q : PairFn (Slice R)) : Prop :=
  ∀ z h t g,
    forwardPart (copyProduct f e k z h t g) (copyProduct f e k z t h g) ≤
      q (put e h z)^2 * k (swappedInput f e z t g)^2 +
      k (put e h z)^2 * q (swappedInput f e z t g)^2

theorem cover_pair (hc : coversSwap f e k q) (z : Slice R × Slice R) (h : SU2) :
    (∫ t, copySide f e k z h t ∂linkHaar) ≤
      q (put e h z)^2 * hidden e (front f k) z^2 +
      k (put e h z)^2 * hidden e (front f q) z^2 := by
  have hf := rotate_continuous f
  have he := rotate_continuous e
  have hi (p : PairFn (Slice R)) : Continuous (Function.uncurry
      (fun t g => p (swappedInput f e z t g)^2)) := by
    simp only [swappedInput,put,hideAt,ContinuousMap.coe_mk]
    fun_prop
  rw [← partner_mass f e k,← partner_mass f e q,← mean_combine (hi k) (hi q)]
  refine twice_mono (f := fun t g =>
    forwardPart (copyProduct f e k z h t g) (copyProduct f e k z t h g)) ?_ ?_ (hc z h)
  · simp only [forwardPart,copyProduct,swappedInput,put,hideAt,ContinuousMap.coe_mk]
    fun_prop
  exact (continuous_const.mul (hi k)).add (continuous_const.mul (hi q))

theorem cover_loss (hk : StrictAmp k) (hc : coversSwap f e k q)
    (z : Slice R × Slice R) :
    swapLoss f e k z ≤ hidden e q z ^ 2 + hidden e k z ^ 2 * copyShare f e hk q z := by
  have hi (p r : PairFn (Slice R)) : Integrable
      (fun h => p (put e h z)^2 * hidden e (front f r) z^2) linkHaar :=
    Continuous.integrable_of_hasCompactSupport (by unfold put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  have hu := integral_mono ((link_mean_cont (side_fixed f e k z)).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)) ((hi q k).add (hi k q)) (cover_pair hc z)
  simp only [Pi.add_apply] at hu
  rw [integral_add (hi q k) (hi k q),integral_mul_const,integral_mul_const,
    ← hidden_square,← hidden_square] at hu
  have hp := sq_pos_of_pos (hidden_pos e (front_pos f hk) z)
  rw [swapLoss,div_le_iff₀ hp]
  simp only [copyShare,ContinuousMap.coe_mk,add_mul,mul_assoc,div_mul_cancel₀ _ hp.ne']
  exact hu

theorem cover_charge (hk : StrictAmp k) (hc : coversSwap f e k q) :
    swapCharge f e k ≤ 2 * costMass q := by
  have hi : Integrable (fun z => hidden e q z ^ 2) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => hidden e k z ^ 2 * copyShare f e hk q z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  refine (integral_mono ((swap_cont f e hk).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)) (hi.add hj) (cover_loss hk hc)).trans_eq ?_
  simp only [Pi.add_apply]
  rw [integral_add hi hj]
  change costMass (hidden e q) + weighted (hidden e k) (copyShare f e hk q) = _
  rw [hidden_mass,share_mass,two_mul]

#print axioms cover_pair
#print axioms cover_loss
#print axioms cover_charge
end
end GapChain.Thermal
