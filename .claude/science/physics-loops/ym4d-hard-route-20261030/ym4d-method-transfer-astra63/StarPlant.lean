namespace R2456.StarPlant
def price (x : Rat) := 4*(6*2)*(x^3+x^4)
theorem incidence : (4-1)*2=6 ∧ (4-2)=2 ∧ (4-2)*(4-3)=2 ∧ (6*2)*2*2=48 := by decide
#print axioms incidence
theorem failure : 2*(74/100:Rat)-1 < 53/100 ∧ 53/100 < price (21/100) ∧
    2*(74/100:Rat)-1 < price (2033/10000) := by decide +kernel
#print axioms failure
end R2456.StarPlant
