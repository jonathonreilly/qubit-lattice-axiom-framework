namespace R2456.TwoFrequencies
theorem equalities :
   (2:Int)*(2*3-2)=8 ∧ 8*3=3*8 ∧
   (8:Int)*3*2*3=9*8*2 ∧ (3:Int)*2*9=6*3^2 ∧
   (2:Int)*31*54=31*3*36 ∧ (3:Int)*16=8*2*3 ∧
   (1:Int)*18>9 ∧ (4:Int)*1=2*2 := by decide +kernel
#print axioms equalities
theorem weight (z : Int) :
   4*(1-z)-(1-(2*z^2-1)) = 2*(1-z)^2 := by grind
#print axioms weight
theorem logPowers (eta : Int) :
   4-1=3 ∧ -2+(2-eta) = -eta ∧
   (2:Int)*4-2*2=4 ∧ (4:Int)-2=2 ∧ 3*1+1=4 := by grind
#print axioms logPowers
theorem rearrange (A S T K : Int) :
   A-S+K*(T-S)=A-((K+1)*S-K*T) ∧
   (K+1)*(A-S)-(A-S+K*(T-S))=K*(A-T) := by grind
#print axioms rearrange
theorem tend (r : Int) : (2*r)^2=4*r^2 ∧ (2*r)^4=16*r^4 := by grind
#print axioms tend
end R2456.TwoFrequencies
