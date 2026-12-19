namespace R2456.OrdinaryRecord

theorem exponents : (4:Nat)*3=3*4 ∧ 1+3=4 ∧ 3*4=12 ∧ 12/2 - 3=3 ∧
    12/4=3 ∧ 4*2=8 ∧ 4/2-1=1 ∧ 2+3=5 ∧ 5-4=1 := by decide +kernel
#print axioms exponents

theorem weights : (2:Nat)*3=6 ∧ 4*3=12 ∧ 2*6=12 ∧ 2*(2*2)=8 ∧
    3-1=2 ∧ 8*2^3=64 ∧ 2^3=8 ∧ 2*(2+1)=6 := by decide +kernel
#print axioms weights

theorem margins (x : Nat) : 6*x-3*x=3*x ∧ 6*x-(3*x+2*x)=x ∧
    4*x-2*x=2*x ∧ 2*(2*x)=4*x ∧ 3*x=2*x+x := by omega
#print axioms margins

theorem labels (j : Nat) : (2*j+1)^3*8 = (2*(2*j+1))^3 := by
  rw [Nat.mul_pow,Nat.mul_comm]
#print axioms labels

theorem radius (v : Nat) : (v^3)^4=(v^4)^3 ∧ v*(v^3)=v^4 := by
  constructor
  · rw [← Nat.pow_mul,← Nat.pow_mul]
  · rw [Nat.mul_comm,← Nat.pow_succ]
#print axioms radius

theorem flags (n : Nat) : 2^n * 2^n = 2^(2*n) ∧
    2^(n+1) = 2^n*2 ∧ (2*n+2)=2*(n+1) := by
  refine ⟨?_,rfl,?_⟩
  · rw [← Nat.pow_add, Nat.two_mul]
  · omega
#print axioms flags

end R2456.OrdinaryRecord
