namespace R2456.ImpactPowers

theorem columns (s a l z : Int) :
    (s+a)^2*l+3*((s+a)^2-6*s*a)*z =
       (a^2+s^2)*(l+3*z)+2*s*a*(l-6*z) ∧
    ((l+3*z)-(l-6*z))=9*z := by grind
#print axioms columns

theorem scaling :
    (1:Int)-4= -3 ∧ (-1:Int)-4= -5 ∧ 2-5= -3 ∧
    4-2-2=(0:Int) ∧ 2^4=16 ∧ (16:Int)=4*4 ∧
    2*2=4 ∧ 5+1=6 ∧ 6-4=2 ∧ 4-6=( -2:Int) := by decide
#print axioms scaling

theorem radial (h a p q : Int) :
   (h+a)^2+p*(h+a)+q=h^2+(p+2*a)*h+(a^2+p*a+q) := by grind
#print axioms radial

theorem index (k : Int) (h : 0 ≤ k) (h' : k ≤ 4) :
   (k=0 ∧ 6-k=2+2*2) ∨ (k=1 ∧ 6-k=1+2*2) ∨
   (k=2 ∧ 6-k=2+2*1) ∨ (k=3 ∧ 6-k=1+2*1) ∨
   (k=4 ∧ 6-k=2) := by omega
#print axioms index

theorem coefficient (r b m : Int) :
   (m-b)*(m-b) = m^2+b^2-2*m*b ∧
   r*(b^2+2*b*m+m^2)=r*(m+b)^2 := by grind
#print axioms coefficient

end R2456.ImpactPowers
