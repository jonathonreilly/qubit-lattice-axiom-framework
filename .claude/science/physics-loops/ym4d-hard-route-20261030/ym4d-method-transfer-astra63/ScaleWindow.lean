namespace R2456.ScaleWindow
theorem smooth :
   ((7:Int)-2=5) ∧ 7-2=5 ∧ (2:Int)*2-1>0 ∧ (4:Int)*6>5 ∧
   (5:Int)-2*2=1 ∧ 2*2>1 ∧ 5+2=7 ∧
   (4:Int)*3-5=7 ∧ 4*(2-1)-1=3 ∧ 4*2-5=3 ∧ 2*3-4-1=1 ∧ 2-1=1
   := by decide +kernel
#print axioms smooth
theorem bands (j : Int) (hj : j ≤ 2) :
   4*(3-j)-1 ≥ 3 ∧ 4*(1-2)-1= -5 ∧
   (5-4*2= -3) ∧ (5-4-4= -3) ∧ (4-5= -1) ∧
   (4*2-5=3) := by omega
#print axioms bands
theorem slope (j f c : Int) (hj : j ≥ 0) (h : f ≤ c + j) :
   4*f-2*j ≤ 4*c + 2*j := by omega
#print axioms slope
theorem quarter (u r s t : Int) (a : u ≤ r+s+t)
   (b : 4*r ≤ u) (c : 4*t ≤ u) : u ≤ 2*s := by omega
#print axioms quarter
theorem half (u r s : Int) (a : u ≤ r+s)
   (b : 2*r ≤ u) : u ≤ 2*s := by omega
#print axioms half
theorem cost (j : Int) : (3-j)+(j-2)-1=0 ∧ 2*(-1)= -2 ∧
   2*(5-2*2)=2 ∧ 4*(1-2)+5=1 := by omega
#print axioms cost
theorem product (b e : Int) :
     b^2*(b*e)^2=b^4*e^2 ∧ (b^3)^2*b^4=b^10 ∧
     (b^5)^2=b^10 ∧ b^2*b^4=b^6 ∧ b^4*b^4=b^8 := by grind
#print axioms product
theorem last :
     (2:Int)*4=8 ∧ 3*2=6 ∧ 4+4=8 ∧
     6+4=10 ∧ 6+2=8 ∧ 5*2=10 ∧ 2^8=256 ∧
     (3:Int)*2=6 ∧ (1:Int)+1=2 ∧ (5:Int)*6<36 := by decide +kernel
#print axioms last
end R2456.ScaleWindow
