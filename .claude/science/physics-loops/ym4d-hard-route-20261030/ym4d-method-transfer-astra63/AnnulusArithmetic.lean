namespace R2456

theorem annulusRatios :
  2*64 ≤ 128 ∧ (2+2)*32 ≤ 128 ∧ 16*2 ≤ 128 ∧
  14=2*7 ∧ 18*2=36 ∧ 2*6 < 15 ∧ 2+36=38 ∧
  2*(4+2*38) ≤ 160 ∧ 64*4*4=1024 := by decide
#print axioms annulusRatios

theorem annulusTime (s v : Nat) (h : 2 ≤ s) :
    (s+2)*v = (s-2)*v + 4*v := by
  rw [show s+2 = (s-2)+4 by omega, Nat.add_mul]
#print axioms annulusTime

theorem annulusSides :
    16-1=15 ∧ 15-8=7 ∧ 16*4-1≥8 ∧ 32/2=16 ∧
    2^8*2=512 ∧ 4*2=8 := by decide
#print axioms annulusSides

theorem annulusPowers (n : Nat) :
    32 * 2^n * 2^(n+2) = 128 * 2^(2*n) ∧
    128^4 * 2^(8*n) = (128 * 2^(2*n))^4 := by
  constructor
  · rw [Nat.mul_assoc, ←Nat.pow_add, show n+(n+2) = 2+2*n by omega,
       Nat.pow_add, ←Nat.mul_assoc]
  · rw [Nat.mul_pow, ←Nat.pow_mul, show 2*n*4 = 8*n by omega]
#print axioms annulusPowers

theorem annulusIteration (n : Nat) :
   n+1 ≤ 2^n ∧ 8*n+8=8*(n+1) ∧ 16*n=8*n+8*n := by
  have hk : n+1 ≤ 2^n := by
    induction n with
    | zero => decide
    | succ i ih => rw [Nat.pow_succ]; omega
  omega
#print axioms annulusIteration

end R2456
