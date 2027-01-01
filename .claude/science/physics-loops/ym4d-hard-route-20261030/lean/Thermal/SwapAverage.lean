import Thermal.SquareOrders

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

def twiceMean (f : SU2 → SU2 → ℝ) := ∫ t, ∫ g, f t g ∂linkHaar ∂linkHaar

theorem twice_eq (f : SU2 → SU2 → ℝ) (hf : Continuous (Function.uncurry f)) :
    twiceMean f = ∫ w, f w.1 w.2 ∂linkHaar.prod linkHaar :=
  (integral_prod _ (hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))).symm

theorem twice_mono {f g : SU2 → SU2 → ℝ} (hf : Continuous (Function.uncurry f))
    (hg : Continuous (Function.uncurry g)) (h : ∀ x y, f x y ≤ g x y) :
    twiceMean f ≤ twiceMean g := by
  rw [twice_eq f hf,twice_eq g hg]
  exact integral_mono (hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (hg.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)) fun z => h z.1 z.2

theorem mean_combine {f g : SU2 → SU2 → ℝ} (hf : Continuous (Function.uncurry f))
    (hg : Continuous (Function.uncurry g)) (a b : ℝ) :
    twiceMean (fun x y => a*f x y + b*g x y) = a*twiceMean f + b*twiceMean g := by
  rw [twice_eq f hf,twice_eq g hg,twice_eq (fun x y => a*f x y + b*g x y)
    ((continuous_const.mul hf).add
    (continuous_const.mul hg)),← integral_const_mul,← integral_const_mul]
  exact integral_add ((hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)).const_mul _)
    ((hg.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)).const_mul _)

theorem mean_constant (a : ℝ) (f : SU2 → SU2 → ℝ) :
    twiceMean (fun x y => a * f x y) = a * twiceMean f := by
  simp only [twiceMean,integral_const_mul]

theorem mean_transpose (f : SU2 → SU2 → ℝ) (hf : Continuous (Function.uncurry f)) :
    twiceMean (fun x y => f y x) = twiceMean f :=
  (integral_integral_swap (f := f)
    (hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))).symm

#print axioms twice_eq
#print axioms twice_mono
#print axioms mean_combine
#print axioms mean_constant
#print axioms mean_transpose
end
end GapChain.Thermal
