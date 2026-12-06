import Init

set_option autoImplicit false

/-!
Row 2206. Exact count inequalities for iterating row 2080's contraction (1).
After J doublings from d(D) <= 1/1600 the defect obeys d(2^J D) <= (7/10)^(2^J)/1050.
The consumer needs d <= (q-1)/(81 q^4). Cleared form:
  81 q^4 7^(2^J) <= 1050 (q-1) 10^(2^J).
After a steps of factor L with k = floor(log2 L^a): d <= (1/300)(7/10)^(2^k-1).
-/

namespace R2206

/-- q = 256: six doublings suffice, five do not (with this bound). -/
theorem q256 :
    81 * 256 ^ 4 * 7 ^ 64 ≤ 1050 * 255 * (10 : Nat) ^ 64 ∧
    1050 * 255 * (10 : Nat) ^ 32 < 81 * 256 ^ 4 * 7 ^ 32 := by decide

/-- q = L^3: thresholds in L for J = 6, 7, 8. -/
theorem qL3 :
    81 * (15 ^ 3) ^ 4 * 7 ^ 64 ≤ 1050 * (15 ^ 3 - 1) * (10 : Nat) ^ 64 ∧
    1050 * (17 ^ 3 - 1) * (10 : Nat) ^ 64 < 81 * (17 ^ 3) ^ 4 * 7 ^ 64 ∧
    81 * (211 ^ 3) ^ 4 * 7 ^ 128 ≤ 1050 * (211 ^ 3 - 1) * (10 : Nat) ^ 128 ∧
    1050 * (213 ^ 3 - 1) * (10 : Nat) ^ 128 < 81 * (213 ^ 3) ^ 4 * 7 ^ 128 ∧
    81 * (33863 ^ 3) ^ 4 * 7 ^ 256 ≤ 1050 * (33863 ^ 3 - 1) * (10 : Nat) ^ 256 := by decide

/-- Two steps of factor L = 13 (side 169 D, k = 7) suffice at q = 256 and q = 13^3. -/
theorem lsteps :
    2 ^ 7 ≤ 13 ^ 2 ∧ 13 ^ 2 < (2 : Nat) ^ 8 ∧
    81 * 256 ^ 4 * 7 ^ 127 ≤ 300 * 255 * (10 : Nat) ^ 127 ∧
    81 * (13 ^ 3) ^ 4 * 7 ^ 127 ≤ 300 * (13 ^ 3 - 1) * (10 : Nat) ^ 127 := by decide

/-- Constants of the bound chain: s0 <= 16/1600 = 1/100; (1/15)(1/100)(10/7) = 1/1050;
    (16/3)(1/1600)(10/7) = 1/210 so (16/3) d (7/10)^(2^k-1) <= (1/300)(7/10)^(2^k-1). -/
theorem chain :
    16 * 100 = (1600 : Nat) ∧ 15 * 100 * 7 = 1050 * (10 : Nat) ∧ 3 * 1600 = 300 * (16 : Nat) := by
  decide

end R2206

#print axioms R2206.q256
#print axioms R2206.qL3
#print axioms R2206.lsteps
#print axioms R2206.chain
