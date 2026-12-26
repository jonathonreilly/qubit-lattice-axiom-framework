import Init

set_option autoImplicit false

namespace WilsonElectricCut

-- On replay, the kernel checks precisely the Nat comparisons below.
-- They are the cleared-denominator margins in the hand proofs.
-- The Wilson integrals, projector identities, graph counts, and decimal
-- enclosures in the Python report are outside these theorem statements.

theorem screenMargins :
    19 * 77 < 15 * (100 : Nat) ∧
    38 * 200 < 39 * (195 : Nat) ∧
    5 * 101 * 39 < 100 * (200 : Nat) ∧
    7 * 101 * 19 > 100 * (100 : Nat) ∧
    5 * 101 > 3 * (100 : Nat) ∧
    1387 * 500 > 99 * (6571 : Nat) ∧
    9 * 150 > (400 : Nat) := by decide

theorem elementaryCubeBudget :
    100 * (2 * 6 * 4^4 * 5^4 + 120 * 6^2 * 4^2 * 5^3
      + 276 * 6^3 * 4 * 5^2 + 2048 * 6^5)
      < 65 * (4 : Nat)^7 * 5^5 := by decide

theorem simpleCycleBudget :
    9 * 2^4 * 1000 < 4 * (15 : Nat)^4 ∧
    4 * 197^4 * 1000 * 25 < 19 * 5 * (200 : Nat)^4 * 999 := by decide

theorem sparseBranchBudget :
    1000000 + 250 * 3 * 1000 + (250 * 249 / 2) * 9 > (2000000 : Nat) ∧
    2^40 > (216000000 : Nat) ∧
    197 * 1003 * 100 < 99 * 200 * (999 : Nat) ∧
    1010000 * 1000 < 5 * (2 : Nat)^100 := by decide

#print axioms screenMargins
#print axioms elementaryCubeBudget
#print axioms simpleCycleBudget
#print axioms sparseBranchBudget

end WilsonElectricCut
