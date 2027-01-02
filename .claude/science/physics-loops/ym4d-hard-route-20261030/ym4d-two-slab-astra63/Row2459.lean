/- Exact arithmetic for the written estimates, row 2459.
   Standalone Lean. No imports outside the bundled prelude. -/
namespace Row2459

theorem initialThreshold :
    8 ≤ 2^4 - 1 ∧ 2 * 8 < (2^4)^2 - 1 := by decide
#print axioms initialThreshold

theorem entropyScalars :
    600 * 17 * 2049^3 ≤ 16^2 * 40 * 2048^3 ∧
    7 * (2 * 4^3) < 2 * (600 - 2 * 4^3) ∧
    7 * (5 * 4^3) < 5 * 600 - 7 * 4^3 ∧
    600 * 9^3 ≤ 76^3 ∧
    16 * 40 < 660 := by decide
#print axioms entropyScalars

abbrev node (j n : Nat) : Prop :=
    (10^6 * 32 * 21 * 4^5)^4 * (5*j^3)^j ≤
    (n * j^5)^4 * (3000*4^3 - 7*j^3)^j

theorem entropyNodes :
    node 8 3900 ∧ node 9 1690 ∧ node 10 840 ∧
    node 11 480 ∧ node 12 310 ∧ node 13 230 ∧
    node 14 185 ∧ node 15 170 ∧ node 16 165 := by decide
#print axioms entropyNodes

theorem entropySum :
    660 * ((3900 + 2*(1690+840+480+310+230+185+170) + 165) * 1024 +
          8 * 2 * 3900) < 8 * 1024 * 10^6 := by decide
#print axioms entropySum

end Row2459
