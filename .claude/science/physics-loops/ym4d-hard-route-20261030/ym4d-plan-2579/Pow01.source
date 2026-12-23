import Std

/- Additional finite calculations for the physical estimates and falsifier.
   No representation of the continuum, the spectral measures or a field theory. -/
namespace ResponsePowers
open Std Lean.Grind
open Lean.Grind.OrderedRing Lean.Grind.OrderedAdd

-- The raw tree replacement before arbitrarily small epsilon losses.
theorem tree_slack (n l : Nat) (hp : n+l=2) :
    8*n+4*l ≤ 16 ∧ 8*n+4*l+3 < 24 := by omega
#print axioms tree_slack

-- Square of incoming virtuality relation, after clearing the half-momenta.
variable {R : Type} [CommRing R]
theorem virtuality (s a pDotV vSq : R) (ho : pDotV=0)
    (hv : 4*vSq = -s) :
    s + 4*a*pDotV + 4*a^2*vSq = (1-a^2)*s ∧
    s - 4*a*pDotV + 4*a^2*vSq = (1-a^2)*s := by
  have step : 4*a^2*vSq = a^2*(4*vSq) := by grind
  rw [step, hv, ho]
  constructor <;> grind
#print axioms virtuality

-- Two scalar inverse powers on one leg.
theorem null_leg (e k : R) :
    (e^2-k^2)^2 = (e-k)^2 * (e+k)^2 := by grind
#print axioms null_leg

-- The two fourth-moment pairings and the Taylor factor,
-- with common factors (sphere area, a0, etc.) suppressed.
theorem calibration : (1:Rat)/2 * (1/2) * 2 * (1/2) = 1/4 := by decide +kernel
#print axioms calibration

-- In logarithmic units j = log2 t and i = log2 R.
theorem comparison (i j : Int) :
    (-4*j-2*j) - (-2*i+4*(j-i)) = -4*j+6*(i-j) ∧
    (-2*j) - (-2*i) = 2*(i-j) ∧
    (4*j+3*j+j) - 6*j = 2*j ∧
    (3*i-j)-2*j = -3*(j-i) := by omega
#print axioms comparison

-- Difference in norms. The right side is nonnegative when e >= |x-y|.
theorem interference (x y e : R) :
    2*y^2+2*e^2-x^2 = (x-2*y)^2+2*(e-(x-y))*(e+(x-y)) := by grind
#print axioms interference

-- Extra increasing scalar profile on h^3 <= t. Exponents in thirds.
theorem profile (h t : Int) (ha : 3*h ≤ t) :
    3*(4*h-4*t) ≤ -8*t := by omega
#print axioms profile
end ResponsePowers
