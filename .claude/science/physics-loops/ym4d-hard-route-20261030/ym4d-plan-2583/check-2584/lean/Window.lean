import Std

/- Exact polynomial and integer steps in the window calculation.
   Integers are used after clearing equal denominators on a common grid. -/
namespace Window

-- Conjugating the off-diagonal variation by the unnormalized two-state basis.
theorem rotating_pair (z : Int) :
    (z + (-z) = 0) ∧ (z - (-z) = 2*z) ∧
    ((1 : Int)*z*1 + (-1)*(-z)*(-1) = 0) := by
  omega
#print axioms rotating_pair

-- The two mixed terms of the cylinder filter have equal paired traces.
-- a and b are spectral weights with common denominator q.
theorem three_period_pair (a b q w : Int) :
    (q-a)*(q-b)*w + a*q*w + b*q*w =
    q*q*w + a*b*w := by
  grind
#print axioms three_period_pair

-- Squared score centered at the Perron value versus the thermal mean.
-- n = total mass, m = first moment, z = Perron score, v = second moment.
theorem change_of_center (n m z v : Int) :
    n*(v - 2*z*m + n*z*z) =
    n*v - m*m + (m-n*z)*(m-n*z) := by
  grind
#print axioms change_of_center

-- Nonnegative off-block damping factor on a probability grid.
theorem dephase_factor (a b q : Nat) (ha : a ≤ q) (hb : b ≤ q) :
    (a-b + (b-a))^2 ≤ q^2 := by
  have h : a-b + (b-a) ≤ q := by omega
  simp only [Nat.pow_two]
  exact Nat.mul_le_mul h h
#print axioms dephase_factor

-- The power remaining after two inverse eigenvalues and half-time summation.
theorem half_tail (D : Nat) (h : 8 ≤ D) :
    2*D + D ≤ 4*(D-2) := by omega
#print axioms half_tail

-- Sharp integer slack tests in the two sufficient versions of the tail bill.
theorem log_tail (B b : Nat) (h : 4*(B+8) < b) :
    4*B + 32 + 1 ≤ b ∧ 2*(B+4) < b := by omega
#print axioms log_tail

-- Spatial growth on three successive axes.
theorem three_axes (x y z w : Nat) (h : y ≤ 4*x) (k : z ≤ 4*y) (l : w ≤ 4*z) :
    w ≤ 64*x := by omega
#print axioms three_axes

-- The iterated squaring estimate after multiplication by C_*.
theorem dyadic (v : Nat → Nat) (h : ∀ k, v (k+1) ≤ v k ^ 2) (j : Nat) :
    v j ≤ v 0 ^ (2 ^ j) := by
  induction j with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ 2 k, Nat.pow_mul]
    apply Nat.le_trans (h k)
    simp only [Nat.pow_two]
    exact Nat.mul_le_mul ih ih
#print axioms dyadic

-- Surface comparison costs after clearing a positive denominator.
theorem surface_power (A B G : Nat) (ha : 3*A < 4*B) (hg : G < A+B) :
    3*G < 7*B := by omega
#print axioms surface_power

end Window
