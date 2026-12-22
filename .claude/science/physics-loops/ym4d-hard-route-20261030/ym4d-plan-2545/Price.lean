import Std

namespace Price

-- Geometry counts and a strict pointwise comparison for the sign experiment.
theorem incidence : 2 * (4 - 2) + 2 = (6 : Nat) := by decide +kernel
#print axioms incidence

theorem diagAtEquator : 1 + 6 * 1 + 1 ^ 2 = (8 : Nat) := by decide +kernel
#print axioms diagAtEquator

theorem signTest :
    9 * 8 < (9 : Nat) ^ 2 ∧
    9 + 9 * (9 - 1) = (9 : Nat) ^ 2 ∧
    (9 : Nat) ^ 2 ≤ 9 * 8 + 9 * (9 - 1) := by decide +kernel
#print axioms signTest

-- Symbolic scalar identities in the rational model. No analytic theorem is imported.
theorem productBalance (l c : Rat) :
    l*l + c*l = l*(l+c) := by grind
#print axioms productBalance

theorem twoDirections (x y p q : Rat) :
    (x*x+y*y)*(p*p+q*q) - (x*p+y*q)^2 = (x*q-y*p)^2 := by grind
#print axioms twoDirections

theorem scaleFactor (a n s b d k : Rat) :
    a*((n*s*b)^2 - s*d*(n*s*b + k)) =
      n*s*s*(n*a*b*b-d*a*b) - s*d*(a*k) := by grind
#print axioms scaleFactor

theorem splitPrice (r h c m off : Rat)
    (hr : r = h + c*m) :
    (r+c*r) - c*(h+m+off) = h+c*c*m-c*off := by grind
#print axioms splitPrice

theorem squareSlack (l t : Rat) :
    (l+t)^2 - 4*l*t = (l-t)^2 := by grind
#print axioms squareSlack

end Price
