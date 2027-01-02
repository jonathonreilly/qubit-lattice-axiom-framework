import Init

set_option autoImplicit false

namespace SFSheet2

-- On replay the kernel checks only the following natural-number equalities
-- and strict comparisons, obtained by clearing positive denominators.
-- The report gives the proofs of lifting, sheet counting, connectivity,
-- the Bessel estimates, and the multiset tree bound.

-- Falsifiers: rooted doubled-cube coefficient, checkerboard size, two
-- upper bounds and the lower bound on q2 at beta equal to eleven twentieths.
theorem smallFamilies :
    (4 : Nat) * 12 * 127 = 6096 ∧
    (3 : Nat) * 6^3 = 648 ∧
    (6096 : Nat) * 100000 < 6^12 ∧
    (12 : Nat) * 5000 < 2^16 ∧
    (6 : Nat) * 29 < 200 ∧
    (128 : Nat) * 400 * 8 > (144 * 400 + 3 * 121) * 7 := by decide

-- The embedded terms at x equal to 29 over 200, in units of one
-- hundred-thousandth. The tail is 12 over 5 times (29 over 40) to power 16.
theorem embeddedBudget :
    (48 : Nat) * 29^6 * 100000 < 45 * 200^6 ∧
    (720 : Nat) * 29^10 * 100000 < 200^10 ∧
    (960 : Nat) * 29^12 * 100000 < 200^12 ∧
    (13104 : Nat) * 29^14 * 100000 < 200^14 ∧
    (12 : Nat) * 29^16 * 100000 < 1400 * 5 * 40^16 := by decide

-- Corrected low-excess bound, total with the proposed high budget,
-- and the strict Bessel price required by the tree induction.
theorem treeBudget :
    (29 : Nat) * 100 * 1011 * 4 < 3 * 40 * 99 * 1000 ∧
    (3 : Nat)^10 * 50 < 3 * 4^10 ∧
    (3 : Nat) * 3^4 * 100000 < 4 * 50^4 ∧
    (45 : Nat) + 1 + 1 + 1 + 1400 + 4 + 40 < 1500 ∧
    (1760 : Nat) * 100 > 9 * 19321 ∧
    (1100 : Nat) * 125 < 17 * 8099 ∧
    (29 : Nat) * 469 = 13601 ∧
    (17 : Nat) * 100000 < 13601 * 125 := by decide

-- The six-cycle count, witness dimensions, and growth at fixed x, both
-- with q2 greater than seven eighths and uniformly with q2 above six sevenths.
theorem denseFamily :
    (2 : Nat) * 60 = 1 * 2 * 3 * 4 * 5 ∧
    (60 : Nat) * 2^6 = 3840 ∧
    (12 : Nat) * 6^4 = 15552 ∧
    (5 : Nat) * 4 * 1000 > 12 ∧
    (4 : Nat) * 29^2 * 7 * 14 > 200^2 * 8 ∧
    (60 : Nat)^2 > 14^3 ∧
    (128 : Nat) * 7 > 147 * 6 ∧
    (4 : Nat) * 29^2 * 6 * 14 > 200^2 * 7 := by decide

-- Even the uninflated face price forces growth at the named coupling.
-- The last comparison bounds the separate, physical fixed-colour term.
theorem uninflatedPrice :
    (1320 : Nat) * 140 > 9721 * 19 ∧
    (1760 : Nat) * 11 > 19321 ∧
    (16 : Nat) * 19 * 1155 = 76 * 3 * 140 * 11 ∧
    (76 : Nat) * 61 > 4 * 1155 ∧
    (60 : Nat)^2 * 4^3 > 61^3 ∧
    (9 : Nat) * 11^2 * 8 < 24 * 20^2 := by decide

#print axioms smallFamilies
#print axioms embeddedBudget
#print axioms treeBudget
#print axioms denseFamily
#print axioms uninflatedPrice

end SFSheet2
