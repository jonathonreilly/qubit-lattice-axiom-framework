import Thermal.SwapNorm
import Thermal.SquareOrders

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k : PairFn (Slice R)}

def swappedInput (f e : Edge R) (z : Slice R × Slice R) (t g : SU2) :=
  ((rotateLink f g)⁻¹*z.1,(put e t z).2)

def copyProduct (f e : Edge R) (k : PairFn (Slice R)) (z : Slice R × Slice R)
    (h t g : SU2) := k (put e h z) * k (swappedInput f e z t g)

theorem partner_mass (f e : Edge R) (k : PairFn (Slice R)) (z : Slice R × Slice R) :
    twiceMean (fun t g => k (swappedInput f e z t g)^2) = hidden e (front f k) z ^ 2 := by
  rw [hidden_square]
  simp only [twiceMean,swappedInput,front_square]
  rfl

theorem cross_norm (f e : Edge R) (hk : StrictAmp k) (z : Slice R × Slice R) (h : SU2) :
    twiceMean (fun t g => (copyProduct f e k z t h g)^2) =
      (recoupled f e k hk (put e h z))^2 * hidden e (front f k) z ^ 2 := by
  have he (t : SU2) :
      (∫ g, copyProduct f e k z t h g ^ 2 ∂linkHaar) =
        k (put e t z)^2 * front f k (put e h z)^2 := by
    simp only [copyProduct,mul_pow,integral_const_mul,front_square]
    rfl
  have hp := hidden_pos e (front_pos f hk) z
  simp only [twiceMean,he,integral_mul_const,← hidden_square,recoupled,
    ContinuousMap.coe_mk,hidden_fixed e _ h z]
  field_simp

theorem conditional_square (f e : Edge R) (hk : StrictAmp k) (z : Slice R × Slice R) (h : SU2) :
    (k (put e h z) - recoupled f e k hk (put e h z))^2 * hidden e (front f k) z ^ 2 ≤
      twiceMean (fun t g => (copyProduct f e k z h t g - copyProduct f e k z t h g)^2) := by
  have hf := rotate_continuous f
  have he := rotate_continuous e
  exact rms_swap _ _ _ (hk _) (recoupled_pos f e hk _)
    (fun t g => k (swappedInput f e z t g)) (fun t g => copyProduct f e k z t h g)
    (by simp only [swappedInput,put,hideAt,ContinuousMap.coe_mk]; fun_prop)
    (by simp only [copyProduct,swappedInput,put,hideAt,ContinuousMap.coe_mk]; fun_prop)
    (partner_mass f e k z) (cross_norm f e hk z h)

#print axioms partner_mass
#print axioms cross_norm
#print axioms conditional_square
end
end GapChain.Thermal
