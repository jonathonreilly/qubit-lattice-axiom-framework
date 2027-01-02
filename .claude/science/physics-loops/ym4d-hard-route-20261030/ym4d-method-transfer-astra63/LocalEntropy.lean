namespace R2456.LocalEntropy

theorem massDimensions : 3-1=2 ∧ 3-2=1 ∧ 2+1=3 ∧ 2*2≥3 := by decide +kernel
#print axioms massDimensions
theorem powers : 2*3=6 ∧ 1+2=3 ∧ 1+2+3=6 ∧ 6*2=12 := by decide +kernel
#print axioms powers
theorem tail : 9*5=5*9 ∧ 9≥2 ∧ 4>3 ∧ 3>2 ∧ 2*2>3 := by decide +kernel
#print axioms tail
theorem scale : 2*2=4 ∧ 2^2=4 ∧ 2*2≥2+1 ∧ 3*2>2*2 := by decide +kernel
#print axioms scale

end R2456.LocalEntropy
