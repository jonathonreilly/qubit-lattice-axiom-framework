import Thermal.SwapAverage

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

/-- Compare two root mean squares by a pointwise square. -/
theorem rms_swap (a p m : ℝ) (ha : 0 < a) (hp : 0 < p)
    (x y : SU2 → SU2 → ℝ) (hx : Continuous (Function.uncurry x))
    (hy : Continuous (Function.uncurry y)) (hm : twiceMean (fun t g => x t g ^ 2) = m)
    (hn : twiceMean (fun t g => y t g ^ 2) = p^2*m) :
    (a-p)^2*m ≤ twiceMean (fun t g => (a*x t g-y t g)^2) := by
  have hd : twiceMean (fun t g =>
      ((a-p)*a*p) * (x t g)^2 + (p-a) * (y t g)^2) ≤
      twiceMean (fun t g => p * (a*x t g-y t g)^2) := by
    refine twice_mono ?_ ?_ ?_
    · exact (continuous_const.mul (hx.pow 2)).add (continuous_const.mul (hy.pow 2))
    · exact continuous_const.mul (((continuous_const.mul hx).sub hy).pow 2)
    intro t g
    linarith only [mul_nonneg ha.le (sq_nonneg (p*x t g - y t g))]
  have hh := mean_combine (f := fun t g => x t g ^ 2) (g := fun t g => y t g ^ 2)
    (by change Continuous (fun z => Function.uncurry x z ^ (2:ℕ)); fun_prop)
    (by change Continuous (fun z => Function.uncurry y z ^ (2:ℕ)); fun_prop)
    ((a-p)*a*p) (p-a)
  rw [hh,hm,hn,mean_constant p] at hd
  apply le_of_mul_le_mul_left _ hp
  linarith only [hd]

def forwardPart (x y : ℝ) := (max (x-y) 0)^2

theorem halves (x y : ℝ) : (x-y)^2 = forwardPart x y + forwardPart y x := by
  unfold forwardPart
  rcases le_total x y with h|h
  · rw [max_eq_right (by linarith : x-y ≤ 0),max_eq_left (by linarith : 0 ≤ y-x)]
    ring
  rw [max_eq_right (by linarith : y-x ≤ 0),max_eq_left (by linarith : 0 ≤ x-y)]
  ring

theorem forward_bound {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    forwardPart x y ≤ x^2 ∧ forwardPart x y = x^2 * (max (1-y/x) 0)^2 := by
  unfold forwardPart
  constructor
  · exact pow_le_pow_left₀ (le_max_right _ _) (max_le (by linarith) hx.le) _
  rw [← mul_pow,mul_max_of_nonneg _ _ hx.le,mul_zero,mul_sub,mul_one,mul_div_cancel₀ _ hx.ne']

#print axioms rms_swap
#print axioms halves
#print axioms forward_bound
end
end GapChain.Thermal
