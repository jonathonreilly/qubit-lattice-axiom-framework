import Std

namespace Consequences

theorem cube :
    (2^16 : Nat) > 400 ∧ (2^16 : Nat) - 1 ≥ 200 * 64 ∧
    8 * 240 * (2^16 : Nat)^2 < 2^64 := by decide
#print axioms cube

theorem fraction :
    (2 * 7 : Nat) > 4 * 3 ∧ 2 * 200 ≤ (2^16 : Nat) := by decide
#print axioms fraction

theorem folded :
    (2 * (2^3 + 2^2 + 2^1 + 2^0) : Nat) = 30 ∧
    (18 * 8 : Nat) = 144 := by decide
#print axioms folded

-- r(x) >= x/(4+x^2/6), circle >= x/(2+x^2/4)
theorem dimension :
    (3 * (7 * 19 * 6 * 20)^2 : Nat) > 4 * (4 * 6 * 20^2 + 19^2)^2 ∧
    (3 * (5 * 19 * 4 * 20)^2 : Nat) > 4 * (2 * 4 * 20^2 + 19^2)^2 := by decide
#print axioms dimension

theorem haar :
    (3 * 8 : Nat) = 4 * 6 ∧
    (15 * 64 : Nat) = 5 * 4 * 6 * 8 ∧
    ((2 * 64 + 16) * 32 : Nat) = 3 * 64 * 24 ∧ 2 * 3 > 5 := by decide
#print axioms haar

end Consequences
