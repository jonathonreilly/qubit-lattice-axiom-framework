namespace R2456

theorem spinRayProducts (a b : Int) :
     4*(a+b)-(a-b)=3*a+5*b ∧
     -(a+b)+4*(a-b)=3*a-5*b ∧ (a+b)+(a-b)=2*a := by omega
#print axioms spinRayProducts

theorem spinRayFrame :
   ((-1:Int)+1+4*4-4*4=0) ∧ ((-1:Int)-1+4*4+4*4=3*10) ∧
   ((-1:Int)-1+4+4=6) ∧ (6:Int)-2*3=0 ∧
   (1:Int)^2+(1:Int)^2+2^2+2^2=10 := by decide
#print axioms spinRayFrame

theorem spinRaySigns (z v : Int) :
   4*(4*z-v)-(z-4*v)=15*z ∧ -(4*z-v)+4*(z-4*v) = -15*v := by omega
#print axioms spinRaySigns

theorem shellScaling (s r : Int) :
   5*(s+r)+r=5*s+6*r ∧ 3*s*(s+r)+s*r=3*s^2+4*s*r := by grind
#print axioms shellScaling

theorem shellIntegrals (a b x y dx : Int) :
   4*(5*a+5*b) + 30*(dx-x)+20*(3*x+3*y) -20*(a+b+y) =
     30*(dx+x)+40*y ∧
   2*(dx+x) + 2*x = 2*dx+4*x := by omega
#print axioms shellIntegrals

theorem shellExponents :
    6-4=2 ∧ 6-1=5 ∧ 8-1=7 ∧ 10-1=9 ∧
    (4:Int)+2-8=(-2) ∧ (6:Int)+2-8=0 ∧ (6:Int)+2-10=(-2) := by decide
#print axioms shellExponents

end R2456
