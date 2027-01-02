namespace R2456.CrossedContact
theorem filter : 2*2=4 ∧ 4*6=24 ∧ 3*16= 2*24 ∧
    ((-1:Int)*(-1)=1) ∧ 2*2*3=12 := by decide +kernel
#print axioms filter
theorem channel : (2:Int)*(-2)= -4 ∧ (-4)*6= (-1)*(3*4*2) ∧
    (-1)*24= (-4)*6 ∧ 2*2=4 ∧ 3*2-2=4 := by decide +kernel
#print axioms channel
theorem jac (u A b a : Int) :
     (b-a)*u+a*(u-A)=b*u-a*A := by grind
#print axioms jac
theorem rotation (x y : Int) :
  (y-x)^2-2*x*y=(x+y)^2-6*x*y ∧
  (x+y)^2-6*x*y=(y-5*x)*(x+y)+6*x^2 := by grind
#print axioms rotation
theorem frame (b a t v P : Int) :
  2*t^2*b+(v-t^2)*(b-a)+2*t*P*(b-a)-(v+t^2)*(b-a)
  =2*t^2*a+2*t*P*(b-a) := by grind
#print axioms frame
theorem powers : (-4:Int)+3= -1 ∧ -2+1= -1 ∧ -1+2+1+1=3 ∧
    2*2 > 3 ∧ 2*2-1=3 ∧ 2*2+2=6 ∧ 3*2=6 := by decide +kernel
#print axioms powers
theorem sign (x y z t : Int) :
      4*(x-y)+z= -4*y+t → 4*x+z=t := by omega
#print axioms sign
end R2456.CrossedContact
