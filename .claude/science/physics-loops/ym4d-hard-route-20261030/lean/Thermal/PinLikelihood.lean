import Thermal.PinApprox
import Thermal.InfoGap

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}
variable {k : PairFn (Slice R)}

def pinRoot (k : PairFn (Slice R)) := (Real.sqrt (costMass k))⁻¹ • marginal k

def pinRef (k : PairFn (Slice R)) := firstWeight (pinRoot k) * lastWeight (marginal k)

theorem pin_root_pos (hk : StrictAmp k) : StrictAmp (firstWeight (pinRoot k)) :=
  positive_scale (inv_pos.mpr (Real.sqrt_pos.mpr (cost_pos hk)))
    (show StrictAmp (firstWeight (marginal k)) from fun z => marginal_pos hk z.1)

theorem pin_ref_pos (hk : StrictAmp k) : StrictAmp (pinRef k) :=
  fun z => mul_pos (pin_root_pos hk z) (marginal_pos hk z.2)

theorem pin_ref_eq (hk : StrictAmp k) (z : Slice R × Slice R) :
    costMass k * pinRef k z ^ 2 = marginal k z.1 ^ 2 * marginal k z.2 ^ 2 := by
  change costMass k * ((Real.sqrt (costMass k))⁻¹ * marginal k z.1 * marginal k z.2)^2 = _
  rw [mul_pow,mul_pow,inv_pow,Real.sq_sqrt (cost_pos hk).le,← mul_assoc,← mul_assoc,
    mul_inv_cancel₀ (cost_pos hk).ne',one_mul]

theorem pin_root_mass (hk : StrictAmp k) :
    weighted (lastWeight (marginal k)) ((firstWeight (pinRoot k))^2) = costMass k := by
  change weighted (lastWeight (marginal k))
    (((Real.sqrt (costMass k))⁻¹ • firstWeight (marginal k))^2) = _
  rw [mass_scale,weighted_split,marginal_norm,inv_pow,Real.sq_sqrt (cost_pos hk).le,
    ← mul_assoc,inv_mul_cancel₀ (cost_pos hk).ne',one_mul]

def pinLikelihood (k : PairFn (Slice R)) (hk : StrictAmp k) : PairFn (Slice R) :=
  ⟨fun z => (k z / pinRef k z)^2,
    (k.continuous.div (pinRef k).continuous fun z => (pin_ref_pos hk z).ne').pow 2⟩

theorem pin_likelihood_pos (hk : StrictAmp k) : StrictAmp (pinLikelihood k hk) :=
  fun z => sq_pos_of_pos (div_pos (hk z) (pin_ref_pos hk z))

theorem pin_likelihood_mass (hk : StrictAmp k) (z : Slice R × Slice R) :
    (marginal k z.1 ^ 2 * marginal k z.2 ^ 2) * pinLikelihood k hk z =
      costMass k * k z ^ 2 := by
  rw [← pin_ref_eq hk]
  simp only [pinLikelihood,ContinuousMap.coe_mk,div_pow,mul_assoc,
    mul_div_cancel₀ _ (pow_pos (pin_ref_pos hk _) 2).ne']

#print axioms pin_root_pos
#print axioms pin_ref_pos
#print axioms pin_ref_eq
#print axioms pin_root_mass
#print axioms pin_likelihood_pos
#print axioms pin_likelihood_mass
end
end GapChain.Thermal
