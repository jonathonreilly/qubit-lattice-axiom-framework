namespace R2456.TraceMoments
theorem twoMoment (a b c d : Int) (h : a-b=c+d) (hc : c=1) (hd : d= -1) :
    a*a-b*b=0 ∧ c*c+d*d=2 ∧ a*a-b*b ≠ c*c+d*d := by grind
#print axioms twoMoment
theorem aligned (a b : Int) :
   (a*b)^2=a^2*b^2 ∧ (a+b)*(a-b)=a^2-b^2 := by grind
#print axioms aligned
theorem top (k : Int) (hk : k≥2) :
    (2:Int)+2=4 ∧ 3+2+2=7 ∧ 7-2=5 ∧
    (k+3)+1-2=k+2 ∧ (k+3)+1-4=k ∧ (k+3)+1≥5 := by omega
#print axioms top
theorem ranks (b : Int) (h : b≥3) :
    (b-1=2 ∧ b=3) ∨ (b-1=3 ∧ b=4) ∨ b-1≥4 := by omega
#print axioms ranks
theorem chirality (x y z w p q : Int) :
    (x*p)*(w*q)-(z*q)*(y*p)=p*q*(x*w-z*y) ∧
    (x*p)*(z*q)-(z*p)*(x*q)=0 := by grind
#print axioms chirality
end R2456.TraceMoments
