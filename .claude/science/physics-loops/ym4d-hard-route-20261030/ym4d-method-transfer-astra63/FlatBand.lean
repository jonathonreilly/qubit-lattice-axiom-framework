namespace R2456.FlatBand
theorem constants : 4*2=8 ∧ 2^2=4 ∧ 2*1^2=4-2 ∧
   (1:Int)-2= -1 ∧ (2:Int)-2=0 ∧ (2:Int)-1=1 := by decide +kernel
#print axioms constants
theorem multiply (f g u v : Int) :
  (u+f)*(v-g)+(u-f)*(v+g)+4*f*g=2*(u*v+f*g) := by grind
#print axioms multiply
theorem integrate (u f : Int) : (u-f)+f=u := by grind
#print axioms integrate
theorem kernel (s : Int) : 2*(s+1)-2=2*s := by grind
#print axioms kernel
end R2456.FlatBand
