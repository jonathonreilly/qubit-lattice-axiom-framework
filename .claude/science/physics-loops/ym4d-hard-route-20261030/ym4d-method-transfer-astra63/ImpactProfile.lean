namespace R2456.ImpactProfile

theorem radiusPowers : 4+4=8 ∧ 2*4=8 ∧ 6+2+4=12 ∧ 6-4=2 ∧ 4-2=2 ∧
    2*6=12 ∧ 6+4=10 ∧ 2*5=10 := by decide +kernel
#print axioms radiusPowers
theorem derivativePowers (i : Nat) (h : i ≤ 4) : 4-i+i=4 ∧ 2*(4-i)+2*i=8 := by omega
#print axioms derivativePowers
theorem normalization : 2*4=8 ∧ 2*8=16 ∧ 16/8=2 ∧
    2*2=4 ∧ 4+1=5 ∧ 2^4=16 := by decide +kernel
#print axioms normalization
theorem costs (j : Nat) : 4*j+2*j=6*j ∧ 2*(2*j)=4*j ∧ 2+2*j=2*(j+1) := by omega
#print axioms costs
theorem intervals (j : Nat) : (2:Nat)^(j+1)=2^j*2 := Nat.pow_succ _ _
#print axioms intervals
theorem hardyConstants : 4*2^2=16 ∧ 2*2=4 ∧ 8*2=16 ∧ 16*4=64 := by decide +kernel
#print axioms hardyConstants

end R2456.ImpactProfile
