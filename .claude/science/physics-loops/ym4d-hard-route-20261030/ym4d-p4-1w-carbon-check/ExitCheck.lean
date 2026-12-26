import Init

-- Finite arithmetic in the hand check of row 2083. The analytic limits
-- and the crossing identities are proved in the accompanying research note.
namespace CarbonOneWallCheck

structure Quaternion where
  re : Int
  x : Int
  y : Int
  z : Int
  deriving DecidableEq

def mul (a b : Quaternion) : Quaternion :=
  ⟨a.re*b.re - a.x*b.x - a.y*b.y - a.z*b.z,
   a.re*b.x + a.x*b.re + a.y*b.z - a.z*b.y,
   a.re*b.y - a.x*b.z + a.y*b.re + a.z*b.x,
   a.re*b.z + a.x*b.y - a.y*b.x + a.z*b.re⟩

def conjugate (a : Quaternion) : Quaternion := ⟨a.re, -a.x, -a.y, -a.z⟩

theorem oneSiteCommutator :
    let i : Quaternion := ⟨0, 1, 0, 0⟩
    let j : Quaternion := ⟨0, 0, 1, 0⟩
    mul (mul (mul i j) (conjugate i)) (conjugate j) = ⟨-1, 0, 0, 0⟩ := by
  decide +kernel

-- For one Gaussian component of variance 1/2, the fourth moment is 3/4.
-- The paper proves the conditional cross-product identity and the limit.
theorem oneSiteLimitArithmetic :
    let componentSecond : Rat := 1/2
    let componentFourth : Rat := 3/4
    let meanRadiusSq := 3 * componentSecond
    let meanRadiusFourth := 3 * componentFourth + 6 * componentSecond^2
    let covariance := 2 * (meanRadiusFourth - meanRadiusSq^2)
    let cutCorrection := (2/3 : Rat) * covariance
    meanRadiusSq/2 = 3/4 ∧ covariance = 3 ∧ cutCorrection = 2 ∧
      meanRadiusSq/2 - 2 * cutCorrection = -13/4 := by
  decide +kernel

theorem crossingMargins :
    (64/255 : Rat) < 3/10 ∧
    (3/20 : Rat) + 1/(2^64) < 1/6 ∧
    (5041 : Nat) < 5^32 ∧ 8 * (4 : Nat)^32 < 5^32 ∧
    2 * (2197 : Nat)^4 < 2^49 := by
  decide +kernel

theorem oscillatorMargins :
    (2/3 : Rat) < (49/60 : Rat)^2 ∧
    0 < (13/84 : Rat)*2^2 - 2/10 - 17/60 ∧
    0 < (26/84 : Rat)*2 - 1/10 ∧
    (2 : Rat)/(1 - (1/100 : Rat)^2) < 2001/1000 ∧
    2*(2001/1000 : Rat)*6*(6/5)*(9/4) < 65 := by
  decide +kernel

#print axioms oneSiteCommutator
#print axioms oneSiteLimitArithmetic
#print axioms crossingMargins
#print axioms oscillatorMargins

end CarbonOneWallCheck
