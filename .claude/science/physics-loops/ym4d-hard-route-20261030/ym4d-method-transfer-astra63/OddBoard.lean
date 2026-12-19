namespace R2456.OddBoard
theorem geometry : 3^3 = 27 ∧ 3*27 = 81 ∧ 2*27 = 54 ∧ 2^9=512 := by decide +kernel
#print axioms geometry
theorem ratio : (17:Rat)/20 < 1 ∧ 2*1=2^1 ∧ 4*3>2^3 ∧
    6*5<2^5 ∧ 8*7 < 4*(6*5) := by decide +kernel
#print axioms ratio
theorem coshOne : (1:Rat)+1/2+1/24/(1-1/30)<8/5 ∧
    (8/5:Rat)^2-8/5-1<0 := by decide +kernel
#print axioms coshOne
end R2456.OddBoard
