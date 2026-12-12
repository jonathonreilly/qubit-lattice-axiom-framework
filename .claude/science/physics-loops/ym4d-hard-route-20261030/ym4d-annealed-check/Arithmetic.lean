import Init

-- Row 2136, Lean 4.36.0. These closed statements check integer arithmetic
-- for four continued-fraction brackets, the depth-ten scalar comparisons
-- with literal integer caps, and the hand lower bound at beta one.
-- They do not compute path counts, cap sums, expectations or Bessel functions.
-- Ordinary kernel reduction of decide with Init is the intended trusted base.
set_option autoImplicit false

namespace AnnealedCheck

def convergent (p q : Nat) : Nat → Nat → Nat × Nat
  | 0, _ => (0, 1)
  | n + 1, i =>
    let t := convergent p q n (i + 1)
    (p * t.2, (2 * i + 2) * q * t.2 + p * t.1)

def gridBracket (p q bottom top : Nat) : Prop :=
  let low := convergent p q 20 1
  let high := convergent p q 21 1
  bottom * low.2 < 10^12 * low.1 ∧ 10^12 * high.1 < top * high.2

theorem ratios :
    gridBracket 9 10 217771003275 217771003276 ∧
    gridBracket 27 5 738398969515 738398969516 ∧
    gridBracket 1 1 240193723870 240193723871 ∧
    gridBracket 6 1 762726075749 762726075750 := by
  unfold gridBracket
  decide

theorem adjacentScalar : 2 * 1990443 * (109 : Nat)^10 < 500^10 := by decide
theorem parallelScalar : 2 * 1988080 * (109 : Nat)^10 < 500^10 := by decide

theorem betaOneMargins :
    2685 * (25 : Nat) > 19 * 3521 ∧
    4 * (114 : Nat)^3 > 3 * 125^3 ∧ 12 * (3 : Nat)^3 > 5 * 4^3 := by decide

end AnnealedCheck
