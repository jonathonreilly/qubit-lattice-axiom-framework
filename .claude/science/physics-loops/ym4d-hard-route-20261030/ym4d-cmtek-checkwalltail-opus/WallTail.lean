-- Row 2308: exact constants in row 2303 (cmtek-wall-tail.md). Core Lean 4, no Mathlib.

-- eta = 24 pi beta^(-1/4):  beta eta^2 / (64 pi^2) = (576/64) sqrt(beta) = 9 sqrt(beta)
theorem eta_const : 24 * 24 = 9 * 64 := by decide

-- (11): denominator 8 (beta+1) R with R <= 4 and beta^2/(beta+1) >= beta/2, b >= eta/pi
theorem tail_const : 8 * 4 * 2 = 64 := by decide

-- beta^2/(8(beta+1)*4) >= beta/64 for beta >= 1, cleared denominators (integer form)
theorem tail_poly (b : Int) (h : 1 ≤ b) : 32 * b * (b + 1) ≤ 64 * b * b := by
  have h1 : 0 ≤ b * (b - 1) := Int.mul_nonneg (by omega) (by omega)
  have e1 : 64 * b * b - 32 * b * (b + 1) = 32 * (b * (b - 1)) := by
    simp only [Int.mul_add, Int.mul_one, Int.mul_assoc, Int.sub_eq_add_neg]
    omega
  omega

-- (12): P <= 8 V e^{-9 sqrt b}, V <= 8 e^{3 sqrt b}  =>  b^2 V P <= 8 * 8^2 b^2 e^{-3 sqrt b}
theorem global_const : 8 * (8 * 8) = 512 := by decide

-- row 2294 5.1 factor 36 b^2 h^3 V at h = 2, times (12)
theorem consumer_const : 36 * 2 ^ 3 * 512 = 147456 := by decide

-- shell count: (2j+1)^3 - (2j-1)^3 = 24 j^2 + 2 <= 32 j^2 for j >= 1
theorem shell_id (j : Int) : (2*j+1)^3 - (2*j-1)^3 = 24*j^2 + 2 := by
  grind

theorem shell_le (j : Int) (h : 1 ≤ j) : 24*j^2 + 2 ≤ 32*j^2 := by
  have : 1 ≤ j^2 := by
    have := Int.mul_le_mul h h (by omega) (by omega)
    simpa [Int.pow_succ, Int.pow_zero] using this
  omega

-- shell sum: (1/V) sum_{j=1}^{floor(n/2)} 32 j^2 * n^2/(16 j^2) = 2 n^2 floor(n/2) / n^3 <= 1
theorem shell_sum (n : Nat) : 2 * (n * n) * (n / 2) ≤ n * n * n := by
  have h : 2 * (n / 2) ≤ n := Nat.mul_div_le n 2
  calc 2 * (n * n) * (n / 2) = (n * n) * (2 * (n / 2)) := by
          rw [Nat.mul_comm 2 (n*n), Nat.mul_assoc]
    _ ≤ (n * n) * n := Nat.mul_le_mul_left _ h

#print axioms eta_const
#print axioms tail_const
#print axioms tail_poly
#print axioms global_const
#print axioms consumer_const
#print axioms shell_id
#print axioms shell_le
#print axioms shell_sum
