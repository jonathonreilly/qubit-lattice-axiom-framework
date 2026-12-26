namespace R2456.Lobe
theorem orientation : (1:Rat)/2-(1:Rat)/16>0 ∧
    (1/2:Rat)^2=1/4 ∧ (1/2:Rat)-(3/2:Rat)= -1 ∧
    (1/2:Rat)-(5/2:Rat)= -2 ∧ (5:Rat)/2-1=3/2 := by decide +kernel
#print axioms orientation
theorem integral : (2:Rat)/2=1 ∧ (1/2:Rat)*2=1 ∧
    (1:Rat)/2^2=1/4 ∧ (1:Rat)/4*4=1 ∧
    -(1:Rat)/4+1/4=0 := by decide +kernel
#print axioms integral
theorem exponents : (2:Int)+2=4 ∧ (2:Int)-2=0 ∧ (2:Int)-3= -1 ∧
    (1:Int)-2= -1 ∧ (1:Int)-3= -2 ∧ (2:Int)-4= -2 := by decide +kernel
#print axioms exponents
end R2456.Lobe
