import Init

set_option autoImplicit false
set_option maxRecDepth 12000
set_option maxHeartbeats 4000000

namespace WilsonElectricTime

-- Lean 4.36.0. On replay the kernel checks only the Nat statements below.
-- They check the rounded rational endpoints, the threshold and the count constant.
-- The Wilson operator, the Bessel recurrence and the trace bounds have hand proofs.

private def step (x : Nat × Nat) (k : Nat) : Nat × Nat :=
  (2 * x.2, 5 * (k + 1) * x.2 + 2 * x.1)

private def convergent (tail : Nat) : Nat × Nat :=
  ([8, 7, 6, 5, 4, 3, 2, 1] : List Nat).foldl step (tail, 1)

-- Eight decreasing continued-fraction steps, with final input zero or one.
-- The following checks concern the eighth powers of those exact fractions.
theorem secondMomentEndpoints :
    2079613 * (convergent 0).2 ^ 8 ≤ 10^12 * (convergent 0).1 ^ 8 ∧
    10^12 * (convergent 1).1 ^ 8 ≤ 2079614 * (convergent 1).2 ^ 8 := by
  decide

theorem projectedTraceEndpoints :
    5791812 * (3 : Nat)^1944 * (convergent 0).2 ^ 12 ≤
        10^940 * 645 * (convergent 0).1 ^ 12 ∧
    10^13 * 645 * (convergent 1).1 ^ 8 * 25^2 ≤
        4804152 * (convergent 1).2 ^ 8 * 1321^2 := by
  decide

theorem fullTraceUpperEndpoint :
    (3^648 * 25)^3 * (125^648 - 121^648) ≤
      3218098 * (10 : Nat)^925 * 1321^3 * 121^648 := by
  decide

theorem testMargins :
    3 * (6 : Nat)^3 - 3 = 645 ∧
    25 + 2 * 648 = 1321 ∧
    645 * 10^6 < 5^8 * (52 : Nat)^2 ∧
    (5041 : Nat) < 10^6 := by
  decide

theorem neutralCountConstant :
    4 * 72^4 * (4 * 3^10) = (2 : Nat)^16 * 3^18 ∧
    2 * (2^16 * 3^18) = (50779978334208 : Nat) := by
  decide

#print axioms secondMomentEndpoints
#print axioms projectedTraceEndpoints
#print axioms fullTraceUpperEndpoint
#print axioms testMargins
#print axioms neutralCountConstant

end WilsonElectricTime
