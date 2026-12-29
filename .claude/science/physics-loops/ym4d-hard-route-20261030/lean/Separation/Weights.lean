import Mathlib

/-! Algebra for the Euclidean diagonal difference J11 − J00.
P, r and s denote the squares of the longitudinal momentum,
transverse momentum and invariant mass. -/

namespace Separation
noncomputable section

def scalar (P r s : ℝ) := (P+s + (P+r))^2

def tensor (P r s : ℝ) :=
  (P+s)^2 + (P+r)^2 + 2*(P+r+s)*P - (P+s + (P+r))^2/3

theorem spinWeight {P r s : ℝ} (p : 0 ≤ P) (q : 0 ≤ r) (h : 0 ≤ s) :
    3/4 * (P+r)^2 ≤ scalar P r s ∧
    3/4 * (2/3 * (P+r)^2) ≤ tensor P r s := by
  constructor
  · unfold scalar
    nlinarith [mul_nonneg (add_nonneg p h) (add_nonneg p q)]
  · rw [show tensor P r s = 3/4 * (2/3 * (P+r)^2) +
        ((2*s-r)^2 + 13*P^2 + 10*P*r + 16*P*s)/6 by unfold tensor; ring]
    exact le_add_of_nonneg_right (by positivity)

/-- Angular mean of the two positive momentum-density weights. This
bound is used only on momenta inside the energy cut. -/
theorem momentumWeight {q s E : ℝ} (hq : 0 ≤ q) (hs : 0 ≤ s)
    (he : s+q ≤ E^2) :
    (s+q)*q/3 ≤ E^4 ∧ 5/9*s*q + 2/9*q^2 ≤ 2/3*E^4 := by
  have a := pow_le_pow_left₀ (add_nonneg hs hq) he 2
  constructor <;> nlinarith [mul_nonneg hs hq, sq_nonneg s, sq_nonneg q]

/-- Negative control. With zero longitudinal momentum the spin-two
factor 3/4 cannot be improved uniformly. -/
theorem sharp (r : ℝ) :
    tensor 0 r (r/2) = 3/4 * (2/3 * r^2) := by unfold tensor; ring

#print axioms spinWeight
#print axioms momentumWeight
#print axioms sharp
end
end Separation
