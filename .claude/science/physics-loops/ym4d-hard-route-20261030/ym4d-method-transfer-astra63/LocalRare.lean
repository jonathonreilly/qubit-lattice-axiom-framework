namespace R2456.LocalRare
theorem density : 2*4=8 ∧ 4+1=5 ∧ 2*3 = 6 := by decide +kernel
#print axioms density
theorem positive : 2*3=3*2 ∧ 4+1=5 ∧ 3+2=5 := by decide +kernel
#print axioms positive
theorem shell : 2*2=4 ∧ 2*4=8 ∧ 1+4=5 ∧ 5+4=9 := by decide +kernel
#print axioms shell
theorem balance : 5+9=14 ∧ 9*3 < 14*2 ∧ 5*9=45 := by decide +kernel
#print axioms balance
theorem directions : 6*2 < 16 ∧ (16*2)^2 + 1 < 33^2 ∧ 6*4 < 32 := by decide +kernel
#print axioms directions
end R2456.LocalRare
