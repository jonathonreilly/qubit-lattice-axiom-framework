/- Arithmetic receipts for row 2566. The first two statements and proofs
   copy only the I-specific entries from Check2565.lean:15-17,23-24. -/
namespace Check2565
theorem lift_discriminant (K : Int) :
    (1 + 3 * K) * (1 + 3 * K) - 4 * K = (1 + K) * (1 + K) + 8 * (K * K) := by grind
#print axioms lift_discriminant
theorem power_count : (11 * 2 - 18 = 4) ∧ (11 * 3 - 18 = 15) := by decide
#print axioms power_count
end Check2565

namespace Row2566

-- Squared bracket sum, one-loop slope after clearing 3 and 48.
theorem slope : 3 * 2 * 2^2 = 3 * 8 ∧ 3 * (2 * 11 * 8) = 11 * 48 := by decide
#print axioms slope

-- Radial integrals with common factor pi^2, projected size to time ratio, window factor.
theorem length_and_work :
    12 = 6 * 2 ∧ 12 = 3 * 4 ∧ 3 * 2 * 8 = 3 * (4 * 4) ∧
    4 * 2 * 3 = 3 * 8 := by decide
#print axioms length_and_work

-- Three times the powers, and coefficients of pi^2/11 at the two equality cases.
theorem ultraviolet :
    22 - 3 * 5 = 7 ∧ 7 - 3 = 4 ∧ 3 * 6 + 2 * 4 = 26 ∧
    3 * 6 + 4 = 2 * 11 ∧ 2 * 11 < 26 := by decide
#print axioms ultraviolet

-- Check of the corrected characteristic polynomial.
theorem quadratic (t k : Int) :
    (t - (1 + 2*k))*(t - k) - 2*k*k = t*(t-1) - (3*t-1)*k := by grind
#print axioms quadratic

theorem printed_matrix (k : Int) :
    (1+2*k)*k - 2*k - k = 2*k*(k-1) := by grind
#print axioms printed_matrix

-- (T-1)/3 - (T-2)/5, clearing 15.
theorem margins (t : Int) : 5*(t-1) - 3*(t-2) = 2*t + 1 := by grind
#print axioms margins

-- m=4: T=3+sqrt(5)>4>2+sqrt(3)=D(1).
theorem four : 1^2 < 5 ∧ 3 < 2^2 := by decide
#print axioms four

-- Endpoint projection residual of the constant sine profile on unit cells,
-- b0 = 0 and b2 = 2 c b1; x abbreviates c b1.
theorem rotor (x l r : Int) : x*l + (x-2*x)*r = x*(l-r) := by grind
#print axioms rotor

end Row2566
