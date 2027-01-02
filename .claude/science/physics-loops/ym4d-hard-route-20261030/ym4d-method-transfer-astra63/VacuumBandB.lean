namespace R2456.VacuumBandB

theorem exponents : (5:Nat)*9=45 ∧ 45/5=9 ∧ 9*5=5*9 ∧ 2*5=10 ∧ 16*2=32 := by decide +kernel
#print axioms exponents
theorem loss : (16:Nat)*8=128 ∧ 1+1=2 ∧ 8-1=7 ∧ 7*2>8 ∧ 2*2=4 ∧ (9:Nat)>5 := by decide +kernel
#print axioms loss
theorem filter (j : Nat) : 5*(j+1)=5*j+5 ∧ 9*(j+1)=9*j+9 := by omega
#print axioms filter
theorem partialSum (k n : Nat) (h : k ≤ n) : k + 1 ≤ n + 1 ∧ 16*k+1 ≤ 16*n+1 := by omega
#print axioms partialSum

end R2456.VacuumBandB
