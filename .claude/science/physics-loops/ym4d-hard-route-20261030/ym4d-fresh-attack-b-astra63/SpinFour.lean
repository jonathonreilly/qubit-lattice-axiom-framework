/- OpenAI gpt-6.3-astra | persistent | FINISH 2467 | not an audit
   Exact arithmetic in the spin-four calculation. All equalities are over Nat,
   after clearing positive denominators and moving negative terms to the right.
   The integral reductions and their use are analytic arguments in build.md.
-/
namespace Row2467

def moment : Nat → Nat
| 0 => 1
| n + 1 => (n + 1) * moment n

theorem coefficients :
    (1 * 3 * 8 = 2 * 4 * 3) ∧
    (3 + 8 + 3 = 14) ∧
    (5 * 21 = 3 * 35) ∧
    (3 * (35 + 21) = 2 * 6 * 14) := by decide
#print axioms coefficients

theorem currentNorm :
    2 * 3^2 * moment 6 * moment 2 + (2 * 3^2 + 8^2) * moment 4 * moment 4 =
      3^2 * 448 + 4 * 3 * 8 * moment 5 * moment 3 := by decide
#print axioms currentNorm

theorem divergenceNorm :
    21^2 * moment 6 * moment 2 + 35^2 * moment 4 * moment 4 =
      6 * 2^2 * 11760 + 2 * 21 * 35 * moment 5 * moment 3 := by decide
#print axioms divergenceNorm

theorem exponent :
    (4^2 * 11760 * 5 = 42 * 2 * (4+1)^2 * 448) ∧
    (42 * 48 * 55 = 63 * 5 * 16 * 2 * 11) ∧
    (0 < 63 ∧ 63 < 2 * 55) := by decide
#print axioms exponent
end Row2467
