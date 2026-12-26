/-
Row 2292. Exact integer checks for the strong-coupling charged budget (A9).
D = 3:  36*(180^8/8!)*(1/120)^9 + 108*(360^17/17!)*(1/120)^18 <= 2/6001
D = 4:  64*(1/120)*(29/60)^15 + 192*(1/120)*(29/60)^31 <= 2/6001
step :  25*29^9 < 16*60^9   (ratio (25/16)*x^9 < 1 for x = 29/60)
lattice: 20*e*16/15 < 58 is not checked here (irrational); see the note.
All denominators cleared; plain decide over Nat.
-/
namespace R2292

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

theorem fact8 : fact 8 = 40320 := by decide
theorem fact17 : fact 17 = 355687428096000 := by decide

theorem budgetD3 :
    6001 * (36 * 180^8 * 355687428096000 * 120^9 + 108 * 360^17 * 40320)
      ≤ 2 * 40320 * 355687428096000 * 120^18 := by decide

theorem budgetD4 :
    6001 * (64 * 29^15 * 60^16 + 192 * 29^31) ≤ 240 * 60^31 := by decide

theorem stepRatio : 25 * 29^9 < 16 * 60^9 := by decide

theorem shapeWeights :
    (3 * 1 ≤ 4) ∧ (2 * 2 ≤ 4) ∧ (1 * 4 ≤ 4) ∧ (0 * 8 ≤ 4) ∧
    (0 * 1 ≤ 12) ∧ (1 * 1 ≤ 12) ∧ (2 * 2 ≤ 12) ∧ (3 * 4 ≤ 12) := by decide

end R2292

#print axioms R2292.fact8
#print axioms R2292.fact17
#print axioms R2292.budgetD3
#print axioms R2292.budgetD4
#print axioms R2292.stepRatio
#print axioms R2292.shapeWeights
