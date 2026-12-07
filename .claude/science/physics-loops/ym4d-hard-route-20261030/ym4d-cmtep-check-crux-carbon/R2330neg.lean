/-
Row 2330 negative controls: intentional false propositions verifying that the
predicates and budget inequalities in `R2330.lean` are non-vacuous and that
Lean 4.36.0 `decide` rejects odd-side seam collisions, under-sized rank caps,
and over-allocated pressure budgets. Expected result: `lean` exits nonzero with
three `decide` falsity errors.
-/
namespace Row2330Neg

def sideLenOdd : Nat := 5

/-- Negative Control 1: on an odd spatial ring (`Dc = 5`), periodic seam step `x = 4 → 0`
preserves even parity (`0 % 2 = 4 % 2 = 0`), falsifying `seam_parity_flip` without `2 ∣ Dc`. -/
theorem odd_seam_collision_fails :
    (((4 + 1) % sideLenOdd) % 2 ≠ 4 % 2) := by
  decide

/-- Negative Control 2: replacing `26` by `25` in Theorem 1.2(3) fails (`25^3 = 15625 < 16384`). -/
theorem nmax_const_25_fails : 16384 < 25 ^ 3 := by
  decide

/-- Negative Control 3: raising the residual budget from `649/102400` to `650/102400` breaches `1/100`. -/
theorem over_budget_650_fails : (15 * 25 + 650) * 100 ≤ 102400 := by
  decide

end Row2330Neg
