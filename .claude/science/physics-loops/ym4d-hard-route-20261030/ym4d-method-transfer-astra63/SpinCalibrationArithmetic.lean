namespace R2456

theorem spinScaleStep :
    2^4 = 16 ∧ 4+4=8 ∧ 2^3 = 8 ∧ 8-1=7 ∧
    2*2=4 ∧ 1+1=2 ∧ 1+2^2=5 ∧ 5*2=10 ∧
    (1:Int)+(-2)*2 = -3 ∧ (1:Int)*(-2)+2*1=0 ∧
    (1:Int)^2+(-2)^2=5 := by decide
#print axioms spinScaleStep

theorem spinRelative (z v : Int) :
    (z-4*v)-5*z = 2*(-2*v-2*z) ∧
    (-2)*(-2)*z-v=4*z-v := by
  omega
#print axioms spinRelative

theorem spinCoordinates (a b : Int) :
    (a+2*b)-2*(-2*a+b)=5*a ∧ 2*(a+2*b)+(-2*a+b)=5*b := by
  omega
#print axioms spinCoordinates

theorem spinSums (j : Nat) :
    (j+2)*2-(j+1)=j+3 ∧ (j+1)*2-j=j+2 ∧ 1+1=2 := by omega
#print axioms spinSums

theorem spinTraceSplit (q1 q2 q3 q4 : Int) :
    (4*q1-(q1+q2+q3+q4))+(4*q2-(q1+q2+q3+q4))+
    (4*q3-(q1+q2+q3+q4))+(4*q4-(q1+q2+q3+q4))=0 := by omega
#print axioms spinTraceSplit

end R2456
