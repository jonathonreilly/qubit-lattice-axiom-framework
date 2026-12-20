import Std
namespace Estimates
-- Eighth power normalizations are included at each arm (two input grades 4).
theorem nested (n l : Int) :
    4*n - 8*n = -4*n ∧ -(8*n + 4*l) + 8*n = -4*l := by omega
#print axioms nested

theorem root_margin (n l : Nat) (h : n+l=2) (hp : 1 ≤ n) :
    4*n + 4*l ≤ 8 ∧ 4*l ≤ 4 ∧ 12 ≥ 4*n+4*l+3+1 := by omega
#print axioms root_margin

-- δ=1/64, α=9/10. Arbitrarily small losses absorbed in the strict margins.
theorem example_parameters :
    10*(64-5) > 9*64 ∧ (64-1)*(13+1)>12*64 ∧ 768+1 > 12*64 := by
  decide +kernel
#print axioms example_parameters

-- Four times the exponents for L=t^(5/2), r=(1+t)^(-10), α=9/10.
theorem window :
    (-2*10-4 : Int) = -24 ∧ (3*10-2*36 : Int) = -42 ∧
    (15-36-6 : Int) = -27 ∧ (3*10-8*40-12 : Int) < -24 := by
  decide +kernel
#print axioms window

-- Compare both coefficient lines at the endpoints for q^2 = 1/2 and 2.
-- Components are ordered B,N. Differences doubled.
def residuals (a : Int) : List Int := [a-4+3, 4-a, 2-2*a+6, 2*a-2]
theorem comparison :
    residuals 1 = [0,3,6,0] ∧ residuals 4 = [3,0,0,6] := by decide +kernel
#print axioms comparison

theorem face_multiplicity : 2^(4-2) = 4 ∧ 2*4=8 ∧ 4-1=3 := by decide +kernel
#print axioms face_multiplicity

theorem counts (v t q : Nat) (h : v=q*t) (hv : v ≥ 1) :
    4*v - (v-1) = 3*v+1 ∧ 3*q*(t-1) = 3*v-3*q := by
  rw [Nat.mul_sub, Nat.mul_one, Nat.mul_assoc, ← h]
  omega
#print axioms counts

theorem box_powers (w : Nat) : w^2 * w^3 = w^5 ∧ w^5 * w = w^6 := by
  constructor
  · exact (Nat.pow_add w 2 3).symm
  · exact (Nat.pow_succ w 5).symm
#print axioms box_powers

-- For a binary chain, represent a transition by a pair (equal weight,
-- unequal weight). Eliminate an internal sign. The sum and difference
-- eigenvalues multiply. Pairing the two arcs then gives the cycle formula.
theorem eliminate (a b c d : Int) :
    (a*c+b*d)+(a*d+b*c) = (a+b)*(c+d) ∧
    (a*c+b*d)-(a*d+b*c) = (a-b)*(c-d) := by
  constructor <;> grind
#print axioms eliminate

theorem cycle (a b c d : Int) :
    (a-b)*(c+d)+(a+b)*(c-d) = 2*(a*c-b*d) ∧
    (a+b)*(c+d)+(a-b)*(c-d) = 2*(a*c+b*d) := by
  constructor <;> grind
#print axioms cycle
end Estimates
