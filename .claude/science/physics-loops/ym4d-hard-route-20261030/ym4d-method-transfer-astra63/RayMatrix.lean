namespace R2456.RayMatrix

theorem weights (e : Int) :
   1*80+3*(e+4)*(e-6)=3*e*e-6*e+8 ∧
   10+6*(e-1)*(e-1)-2*(3*e*e-6*e+8)=0 ∧
   5*(e-2)+6*(e-1)+4*(e+4)=15*e ∧
   (e-1)*(e-2)-2=e*(e-3) := by
  constructor
  · grind
  constructor
  · grind
  constructor <;> grind
#print axioms weights
theorem diagonal :
   (2:Int)+2=4 ∧ 1+1-4-4= -6 ∧ 2*3=6 ∧
   25-9=16 ∧ 3*4=4*3 ∧ 25*4-2*16-12=56 ∧ 2*28=56 ∧ 28=14*2 ∧ 16=8*2 := by decide +kernel
#print axioms diagonal
theorem coefficients (z v l e : Int) :
   25*(127*(3*z)+(73-9*e)*(-3*v))-600*(14*z-8*v+8*l)
       =25*(45*z+27*(e-1)*v-192*l) ∧
   90=3*30 ∧ (90:Int)*32=15*192 ∧ (90:Int)*3=10*27 := by
  constructor
  · grind
  decide +kernel
#print axioms coefficients
theorem radial (p : Int) :
  p*(p+1)-5*p=p*(p-4) ∧ 5-1=4 ∧ (2:Int)*2*2=8 ∧ (2:Int)+2=4 ∧ (5:Int)-2=3 := by
  constructor
  · grind
  decide +kernel
#print axioms radial
theorem test (g h k : Int) (h0 : h ≤ 2*k) :
   2+2*g+2*h+2=2*(2+g+h) ∧
   7+2*g+4*k-4+1=2*(2+g+2*k) ∧
   7+2*g+4*k-4+1-2*g-4*k=4 ∧ -2*g-4*k+2*h ≤ -2*g ∧
   4+2*1=6 ∧ 4+2*2=8 := by omega
#print axioms test

end R2456.RayMatrix
