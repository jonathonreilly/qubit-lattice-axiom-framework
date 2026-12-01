/-
Row 2025, item L1 (check 1983's dyadic bound sigma(R) >= 3 (1 - 5^-j)).
Lean 4.36.0, Init only; `decide` and kernel reduction only; no native_decide.

Finite arithmetic content, in natural numbers (t = 5^k, a_k = 3 (t - 1) / t):
  (R)  a_(k+1)^2 <= 6 + a_k   <=>   9 (5t - 1)^2 <= 25 t (9t - 3)
       (multiply by 25 t^2 > 0; the hand identity is 25t(9t-3) - 9(5t-1)^2 = 15t - 9).
  (C)  a_3 = 372/125 > 3000/1011  <=>  372 * 1011 > 3000 * 125,
       and check 1983's form 124 * 1011 > 125 * 1000.
The analytic steps (Rayleigh principle, bipartite symmetry, the path count
J* A_R^2 J = 6 I + A_R', monotone iteration) are by hand in
library/gap-obscheck-openai-b-opus.md. Replay: lean L1Dyadic.lean, then read
the #print axioms lines.
-/

def stepOK (k : Nat) : Bool :=
  decide (9 * (5 * 5 ^ k - 1) ^ 2 ≤ 25 * 5 ^ k * (9 * 5 ^ k - 3))

def allOK : Nat → Bool
  | 0 => true
  | n + 1 => stepOK n && allOK n

/-- (R) for k = 0, 1, ..., 39 (conjunction by the definition of allOK). -/
theorem recursion_k_lt_40 : allOK 40 = true := by decide

theorem recursion_k0 : 9 * (5 * 5 ^ 0 - 1) ^ 2 ≤ 25 * 5 ^ 0 * (9 * 5 ^ 0 - 3) := by decide
theorem recursion_k1 : 9 * (5 * 5 ^ 1 - 1) ^ 2 ≤ 25 * 5 ^ 1 * (9 * 5 ^ 1 - 3) := by decide
theorem recursion_k2 : 9 * (5 * 5 ^ 2 - 1) ^ 2 ≤ 25 * 5 ^ 2 * (9 * 5 ^ 2 - 3) := by decide

/-- a_3 = 3 (125 - 1) / 125 = 372 / 125. -/
theorem a3_value : 3 * (5 ^ 3 - 1) = 372 ∧ 5 ^ 3 = 125 := by decide

/-- (C): 372/125 > 3000/1011, and check 1983's comparison 124 * 1011 > 125 * 1000. -/
theorem compare_1011 : 3000 * 125 < 372 * 1011 ∧ 125 * 1000 < 124 * 1011 := by decide

/-- j = 2 is not enough at 1011/1000: 3 (1 - 1/25) = 72/25 and 72 * 1011 < 25 * 3000. -/
theorem j2_insufficient : 72 * 1011 < 25 * 3000 := by decide

#print axioms recursion_k_lt_40
#print axioms recursion_k0
#print axioms recursion_k1
#print axioms recursion_k2
#print axioms a3_value
#print axioms compare_1011
#print axioms j2_insufficient
