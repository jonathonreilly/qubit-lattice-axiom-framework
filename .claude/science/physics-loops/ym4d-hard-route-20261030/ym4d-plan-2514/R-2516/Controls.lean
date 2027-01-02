import Std
namespace Crossed
-- d and x are scalar and shear. Multiply covariance entries by 18.
def diag (d x : Int) := 2*d + 6*x
def off (d x : Int) := 2*d - 3*x
theorem sum_and_shear (d x : Int) :
    3 * diag d x + 6 * off d x = 18*d ∧ 2*(diag d x - off d x) = 18*x := by
  unfold diag off
  omega
#print axioms sum_and_shear

theorem signs : off 0 1 = -3 ∧ off 1 0 = 2 ∧ off 1 2 = -4 ∧
    off 1 2 + 18 > 0 := by decide +kernel
#print axioms signs

theorem allowance (d x y : Int) :
    3*x - (2*d+18*y) = -(off d x + 18*y) := by unfold off; omega
#print axioms allowance

-- Maxwell, a single colour. Diagonal signs for faces 12,13,14,23,24,34.
def shear : List Int := [0,-1,-1,1,1,0]
theorem shear_nonzero : (shear.map (fun a => 2*a^2)).sum = 8 := by decide +kernel
#print axioms shear_nonzero

end Crossed
