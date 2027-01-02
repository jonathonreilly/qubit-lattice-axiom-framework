namespace R2456.TiltedRadius
theorem signs (x y a b : Int) :
    (2*x+y)-2*x=y ∧
    (x+2)-2-1=x-1 ∧ (x+1)-2=x-1 ∧
    (2-2*x)=2*(1-x) ∧ 4*a*b*(x+1)=(4*a)*(b*x+b) := by grind
#print axioms signs
theorem radial (n r t : Int) :
    -(n*(n-1)*4*t^2-2*(2*n+1)*r*t+r^2)
     +(n-1)*(4*n*t^2-2*r*t)=2*(n+2)*r*t-r^2 := by grind
#print axioms radial
theorem exps (d : Int) :
   (2*d+2)+(2*d+2)-2*d-1=2*(d+2)-1 ∧
   (2*d+2)-(2*d+1)=1 ∧
   (2*d+2)+2=2*(d+2) ∧
   (2*d-1)+2=2*(d+1)-1 ∧
   2*(d+1)-1-1=2*d := by grind
#print axioms exps
theorem transform (j : Int) :
   (2*j+1)*(2*j+2)=2*(2*j+1)*(j+1) ∧
   2*(2*j+1)*(j+1)=4*j*(j+1)+2*(j+1) := by grind
#print axioms transform
theorem quadratic (l : Int) :
    l*l^2-l^3=0 ∧ l^2-3*l^2=(-1)*(2*l^2) ∧
    (2:Int)^2*3>2 ∧ 2*1>1 := by grind
#print axioms quadratic
theorem bound (n : Nat) : n>0 → 2*n>n := by omega
#print axioms bound
end R2456.TiltedRadius
