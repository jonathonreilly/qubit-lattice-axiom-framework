/-! Exact integer facts used in check.md (row 2565). Core Lean only. They certify arithmetic, no estimate. -/
namespace Check2565

/-- m = 4 is empty for the first line of S: 7(1 - cos 36deg) > 1, i.e. sqrt 5 < 17/7. -/
theorem m4_empty : 7^2 * 5 < 17^2 := by decide

/-- m = 5 is feasible at K = 1: 7(1 - cos 30deg) < 1, i.e. sqrt 3 > 12/7. -/
theorem m5_feasible : 12^2 < 7^2 * 3 := by decide

/-- Pointwise step of section A.2 (cleared): the 2x2 form with eigenvalues d+a, d-a. -/
theorem pointwise_square (d a s x y : Int) (h : s * s = d * d - a * a) :
    (d + a) * ((d - a) * (x * x) + (d + a) * (y * y) - 2 * s * x * y)
      = (s * x - (d + a) * y) * (s * x - (d + a) * y) := by grind

/-- Discriminant behind the lifting cost N1 of section I. -/
theorem lift_discriminant (K : Int) :
    (1 + 3 * K) * (1 + 3 * K) - 4 * K = (1 + K) * (1 + K) + 8 * (K * K) := by grind

/-- Lift cost comparison: (2+5K) minus the cost K + (1 + t)^2 with t^2 = 2K is (1 - t)^2. -/
theorem loose_lift (K t : Int) (h : t * t = 2 * K) :
    (2 + 5 * K) - (K + (1 + t) * (1 + t)) = (1 - t) * (1 - t) := by grind

/-- Power count of section I: 3(b-6) = 11N - 18 is 4 for N = 2 and 15 for N = 3. -/
theorem power_count : (11 * 2 - 18 = 4) ∧ (11 * 3 - 18 = 15) := by decide

#print axioms m4_empty
#print axioms m5_feasible
#print axioms pointwise_square
#print axioms lift_discriminant
#print axioms loose_lift
#print axioms power_count
end Check2565
