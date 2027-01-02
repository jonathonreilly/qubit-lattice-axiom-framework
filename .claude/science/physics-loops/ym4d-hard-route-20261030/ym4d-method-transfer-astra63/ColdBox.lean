namespace R2456.ColdBox

theorem grid : (2:Nat)^3=8 ∧ 2^4=16 ∧ 2*8=16 ∧ 1+4+6+4=15 ∧
     4*8=32 ∧ 2*16=32 ∧ 8*2=16 ∧ 16-1=15 ∧ 8-1=7 := by decide +kernel
#print axioms grid

theorem clear : (4:Nat)*2<3*4 ∧ 4*2+4<16 ∧ 2*2=4 ∧ 2*1+4<8 ∧
     2*3=6 ∧ 4*4=16 ∧ 2*8*4=64 ∧ 8*8=64 ∧ 8*2=16 := by decide +kernel
#print axioms clear

theorem flow (n : Nat) : (2*n)^3*(2*n) = 16*n^4 ∧ (2*n)^3=8*n^3 := by
  constructor
  · rw [← Nat.pow_succ,Nat.mul_pow]
  · rw [Nat.mul_pow]
#print axioms flow

theorem normalize (n : Nat) : 16*n=2*(8*n) ∧ 16*n-15*n=n ∧
    16*n-8*n=8*n ∧ 2*8*n=16*n := by omega
#print axioms normalize

theorem edges (k : Nat) : (1+2*k)*2=4*k+2 ∧ 8*(k+1)=8*k+8 ∧
    16*(k+1)=16*k+16 ∧ 2*(k+1)=2*k+2 := by omega
#print axioms edges

end R2456.ColdBox
