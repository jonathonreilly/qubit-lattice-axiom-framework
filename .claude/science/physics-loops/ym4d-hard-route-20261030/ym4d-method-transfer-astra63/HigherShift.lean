namespace R2456.HigherShift
theorem rotation (a b c d v : Int) (h : -2*a-2*b=0) :
    2*a+2*b=0 ∧ (2*a+2*b)+2*(c+d)*v=2*(c+d)*v := by grind
#print axioms rotation
theorem singleSphere (w z d r f h : Int) :
    w - 2*z*d - r + 2*z*f + h = 0 → w = 2*z*(d-f)+r-h := by grind
#print axioms singleSphere
theorem lowering (s : Int) :
   (s+2)-1=s+1 ∧ s-1+2=s+1 ∧ s-1-2=s-3 ∧
   (s+2)+1=s+3 ∧ (s-2)-1=s-3 ∧
   s+2-2=s ∧ s+1-2=s-1 := by grind
#print axioms lowering
theorem stress (r c e q : Int) :
   2*(11*c)=22*c ∧ 2*r*e^2 = r*(2*e*e) ∧ 4*q=2*(2*q) ∧
   2*24 = (48:Int) ∧ 4*4*24= (192:Int)*2 := by grind
#print axioms stress
theorem shifts (b : Int) :
  2*(2*b+2)-2*(2*b)=4 ∧
  2*(2*b+2)-2*(2*b+2)=0 ∧
  2*(-2*b-2)-2*(-2*b) = -4 := by grind
#print axioms shifts
end R2456.HigherShift
