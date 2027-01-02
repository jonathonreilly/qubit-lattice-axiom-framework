namespace R2456.AngularEnds
theorem diff (j : Int) :
   (j-1+3)*(j+4)=(j+2)*(j+4) ∧ (j-1-1)*j=j*(j-2) ∧
   (j-3+1)*(j-2+2)*(j-1+3)*(j+4)=(j-2)*j*(j+2)*(j+4) := by grind
#print axioms diff
theorem degreeFour :
    (4:Int)*(4-2)=8 ∧ (4+2)*(4+4)=48 ∧ 384=24*4^2 ∧
    (4-3+1)*(4-2+2)*(4-1+3)*(4+4)=384 ∧ 1*48=6*8 ∧
    (2:Int)+1=3 ∧ 6*2=12 ∧ 3*24+36=108 := by decide +kernel
#print axioms degreeFour
theorem square (x p q z t : Int) :
   (p+q*x+z*x^2)^2=p^2+2*p*q*x+(q^2+2*p*z)*x^2+2*q*z*x^3+z^2*x^4 ∧
   2*t+2*p-(-t)=3*t+2*p := by grind
#print axioms square
theorem scaling :
    (2:Int)*5=4*2+2 ∧ 2>1 ∧ 6>5 ∧
    2+6=8 ∧ 4*2>5 ∧ (4*6-8>0) ∧ 1+2>2 ∧
    (4:Int)*(2-1)>0 ∧ 4*2-3=5 ∧ 2*(2-1)<3 ∧ 3+1=4 := by decide +kernel
#print axioms scaling
theorem endProduct (j : Int) :
    (3-j)+(j-2)-1=0 ∧ (3-j)+(j-2)=1 ∧
    (2-1)*2-1-1=0 ∧ 4*2-3*2=2 := by omega
#print axioms endProduct
theorem cancel (h p z e : Int) (a : 24*z=h+e) :
    2*(3*h+36*z-p)=9*h+3*e-2*p := by omega
#print axioms cancel
end R2456.AngularEnds
