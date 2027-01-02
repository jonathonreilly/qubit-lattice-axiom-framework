import Std

/- Finite identities used in W. All scale exponents are integers.
   The estimates, positivity and distributional arguments are on paper. -/
namespace ShellResponse
open Std Lean.Grind
open Lean.Grind.OrderedRing Lean.Grind.OrderedAdd

-- Exponents in S and in the discount from (6.3).
theorem scale_costs : (12 : Int) - 2 * 4 - 2 = 2 ∧
    (4 : Int) - 2 - 2 = 0 ∧ (6 : Int) - 2 = 4 ∧
    (4 : Int) - 2 = 2 := by omega
#print axioms scale_costs

theorem cone_sum (i j h : Int) (hh : h ≤ j) :
    (h ≤ i → 4 * (j-h) + 4 * (i-h) ≥ 4 * (j-i) ∧
             4 * (j-h) + 4 * (i-h) ≥ 4 * (i-j)) ∧
    (i < h → 4 * (j-h) + 4 * (h-i) = 4 * (j-i)) := by omega
#print axioms cone_sum

theorem cutoff_tail (i j n : Int) (hj : j ≤ n) (hi : 3*n ≤ i) :
    -4*(i-j)+2*i ≤ -2*n - 2*(i-3*n) := by omega
#print axioms cutoff_tail

-- Alignment of the boosted angular contraction with the Wick tensor.
variable {R : Type} [CommRing R]
theorem wick (u d a b c : R) (hu : u*u = -1) :
    a + 2 * u * b + u*u*c = a + 2 * u * b - c ∧
    (d*u)*(d*u) = -(d*d) := by grind
#print axioms wick

-- The anisotropic term of the angular fourth moment. A and B
-- are the two distinct-index and diagonal moments of uniform axes.
theorem angular (A B : R) (h : 4 * B = B + 6 * A + B)
    (hc : ∀ x y : R, 2*x = 2*y → x = y) : B = 3 * A := by
  apply hc
  grind
#print axioms angular

-- The spatial diagonal rank-one matrix minus its scalar part.
-- Squared Frobenius norm with the denominator cleared (aligned axis).
theorem traceless : (3-1 : Int)^2 + 1^2 + 1^2 = 6 ∧ (6 : Int) > 0 := by decide +kernel
#print axioms traceless

-- Soft region: t=2^j, r=2^i, moments of orders 2,4 and Taylor remainder 6.
theorem small_region (i j : Int) (h : i ≤ j) :
    4*j-2*j + (2+4-6)*i + 3*(i-j) = 3*i-j ∧
    4*j-4*j + (4+4-6)*i + (i-j) = 3*i-j ∧
    4*j-6*j + (6+4-6)*i ≤ 3*i-j ∧
    4*j-6*j + (6+4-6)*i = 4*i-2*j := by omega
#print axioms small_region

-- Summing annuli below the cube root.
theorem boundary (i j : Nat) (h : i ≤ j/3) :
    3*i ≤ j ∧ i ≤ j ∧ j-3*i ≥ 3*(j/3-i) := by omega
#print axioms boundary

-- A check on the sign in the Lorentzian spectral transport identity.
theorem boost_phase (u E p t x : R) (hu : u*u = -1) :
    u * (p * (-t) + E * (-u*x)) = x*E - u*t*p := by grind
#print axioms boost_phase

end ShellResponse
