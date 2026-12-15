namespace R2456.BesselClocks
def y : Rat := 7/8
theorem small : (1/2:Rat)-1/8>0 ∧ (1/2:Rat)-4/16=1/4 ∧
    (3/2:Rat)-5/14=8/7 ∧ (3/2:Rat)-5/14>0 ∧ (1:Rat)/(8/7)=y ∧
    7/8 < (1:Rat) ∧ (1/4:Rat)>3/16 ∧
    (1:Rat)+3/4<3 ∧ 2*(1/2:Rat)=1 ∧
    1-3/4=(1/4:Rat) := by decide +kernel
#print axioms small
theorem series : (1/2:Rat)-1/16=7/16 ∧
      ((1:Rat)/2)*(1/4)/(7/16)=2/7 ∧
      (3/2:Rat)-2/7>8/7 ∧ (1:Rat)/4-(1/4)^3/6>0 ∧
      (3/4:Rat)+(3/4)^3/3>7/8 := by decide +kernel
#print axioms series
theorem phase (x : Int) : 2*x-x=x ∧ (-1:Int)+(-2) = -3 ∧ 2+1=3 := by omega
#print axioms phase
end R2456.BesselClocks
