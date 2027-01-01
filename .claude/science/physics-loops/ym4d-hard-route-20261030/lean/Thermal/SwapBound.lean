import Thermal.SwapTest

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k : PairFn (Slice R)}

theorem swap_guard (f e : Edge R) (hk : StrictAmp k) (z : Slice R × Slice R) :
    swapLoss f e k z ≤ hidden e k z ^ 2 := by
  let a (h t g : SU2) := copyProduct f e k z h t g
  have hc := side_fixed f e k z
  have hf := rotate_continuous f
  have he := rotate_continuous e
  have hb (h : SU2) : (∫ t, copySide f e k z h t ∂linkHaar) ≤
      k (put e h z)^2 * hidden e (front f k) z^2 := by
    have hi : Continuous (Function.uncurry (fun t g => forwardPart (a h t g) (a t h g))) := by
      simp only [a,forwardPart,copyProduct,swappedInput,put,hideAt,ContinuousMap.coe_mk]
      fun_prop
    have hj : Continuous (Function.uncurry (fun t g => (a h t g)^2)) := by
      simp only [a,copyProduct,swappedInput,put,hideAt,ContinuousMap.coe_mk]
      fun_prop
    have hu := twice_mono (f := fun t g => forwardPart (a h t g) (a t h g))
      (g := fun t g => (a h t g)^2) hi hj (fun t g =>
        (forward_bound (mul_pos (hk _) (hk _)) (mul_pos (hk _) (hk _))).1)
    refine hu.trans_eq ?_
    simp only [a,copyProduct,mul_pow,mean_constant,partner_mass]
  unfold swapLoss
  rw [div_le_iff₀ (sq_pos_of_pos (hidden_pos e (front_pos f hk) z)),
    hidden_square e k,← integral_mul_const]
  have hi : Integrable (fun h => k (put e h z)^2) linkHaar :=
    Continuous.integrable_of_hasCompactSupport (by unfold put; fun_prop)
      (HasCompactSupport.of_compactSpace _)
  exact integral_mono ((link_mean_cont hc).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)) (hi.mul_const _) hb

theorem swap_mass_bound (f e : Edge R) (hk : StrictAmp k) :
    swapCharge f e k ≤ costMass k := by
  rw [← hidden_mass e k]
  exact integral_mono ((swap_cont f e hk).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)) (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)) (swap_guard f e hk)

#print axioms swap_guard
#print axioms swap_mass_bound
end
end GapChain.Thermal
