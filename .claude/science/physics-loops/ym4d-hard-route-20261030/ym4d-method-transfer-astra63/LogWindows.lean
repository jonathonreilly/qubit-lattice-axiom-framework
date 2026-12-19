namespace R2456.LogWindows
theorem coeff : 3*2=2*3 ∧ 2*3/2=3 ∧ 18*2=36 ∧ (2:Int)-3= -1 := by decide +kernel
#print axioms coeff
theorem powers : (4:Int)-2-2=0 ∧ 3-1=2 ∧ (-8:Int)+2+1<0 ∧
   3+1-2=2 ∧ 1-2= -1 ∧ 2*2-2=2 ∧ 2*1-2=0 ∧
   (-1:Int)+1=0 ∧ 4-2=2 := by decide +kernel
#print axioms powers
theorem diff (x y : Int) :
   2*(x^2+y^2-2*x*y)=2*(x-y)^2 := by grind
#print axioms diff
theorem quarter (x y u v : Int) (h : x*x+y*y=1) (k : u*u+v*v=1) :
     2*(1-x*u-y*v)=(x-u)^2+(y-v)^2 := by grind
#print axioms quarter
end R2456.LogWindows
