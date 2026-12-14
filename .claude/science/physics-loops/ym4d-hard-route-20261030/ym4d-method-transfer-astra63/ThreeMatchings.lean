namespace R2456.ThreeMatchings
def h : Rat := 17/80
theorem cost : 0 < h ∧ 3*h < 1 ∧ 5*h^2 < 1 ∧
    1+8*h/(1-3*h) < 6 ∧ 3+40*h^2/(1-5*h^2) < 6 ∧ 5*h > 1 := by decide +kernel
#print axioms cost
theorem price : (3/2:Rat)*(2/3) = 1 ∧ (2:Rat)*(2/4)=1 ∧
    (2:Rat)*2^(2:Nat) > 0 ∧ 2^2*2^3 < (6:Nat)^2 := by decide +kernel
#print axioms price
theorem small : 1+1+1-2/2=2 ∧ 2+1+1-4/2=2 ∧ (2:Nat)^2=4 ∧
    3*2^3=24 ∧ 2*2*5*4=80 ∧ 2*5*4=40 ∧ 2*4=8 := by decide +kernel
#print axioms small
end R2456.ThreeMatchings
