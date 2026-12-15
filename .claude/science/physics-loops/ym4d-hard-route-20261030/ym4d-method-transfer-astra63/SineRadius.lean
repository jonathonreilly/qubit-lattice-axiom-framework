namespace R2456.SineRadius
theorem constants : (6:Rat)*(1/3)*(1/2)=1 ∧
    (1:Rat)/2-(3/2:Rat)= -1 ∧ (1/2:Rat)* (1/2)=1/4 ∧
    (3/2:Rat)-1=1/2 ∧ 2*(1/2:Rat)=1 ∧
    (3:Rat)/(3*4)=1/4 := by decide +kernel
#print axioms constants
theorem powers : (4:Int)-2-5= -3 ∧ (4:Int)-2-1=1 ∧
   (4:Int)-2-2=0 ∧ (4:Int)-2=2 ∧ (2:Int)-1=1 ∧ (2:Int)+1=3 ∧
   (-1:Int)-2= -3 ∧ (-2:Int)+1= -1 ∧ (2:Int)-3= -1 ∧
   (2:Int)*1=2 ∧ (3:Int)-1=2 ∧ (1:Int)+1+1=3 := by decide +kernel
#print axioms powers
theorem square (X Y : Int) : (X-Y)^2=X^2-2*X*Y+Y^2 := by grind
#print axioms square
end R2456.SineRadius
