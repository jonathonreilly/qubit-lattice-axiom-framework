namespace R2456.TraceForm
theorem costs : (4:Rat)-2=2 ∧ (2:Rat)*(2/3)=4/3 ∧
    (3/4:Rat)*(4/3)=1 ∧ (3/4:Rat)*2=3/2 ∧
    (3/2:Rat)*(2/3)=1 ∧ (3/4:Rat)>0 := by decide +kernel
#print axioms costs
theorem norm : (4:Int)-1=3 ∧ (2:Int)+1=3 ∧
    (2:Int)-4= -2 ∧ (2:Int)-1=1 ∧ (4:Int)-2=2 := by decide +kernel
#print axioms norm
end R2456.TraceForm
