namespace R2456.CrossRadial

theorem scalar : 8 = 2*4 ∧ 4+4=8 ∧ 2*8=16 := by decide +kernel
#print axioms scalar

theorem ratio (r : Int) :
   (1+r)^2-4*r=(1-r)^2 := by grind
#print axioms ratio

theorem swap (q : Int) :
   ((1+q)^2-(1-q)^2)^2=16*q^2 ∧
   (1-q)^2*(1+q)^2=(1-q^2)^2 := by grind
#print axioms swap

theorem factors (q : Int) :
    (-1+q)*(-q^2+q)*(q^2+q)*(1+q) = -q^2*(1-q^2)^2 := by grind
#print axioms factors

theorem jac : 16^4 = 4^8 := by decide +kernel
#print axioms jac

theorem frames (t p u : Int) :
  (p-t)+(t-p)=0 ∧ p+(t+u-p)=u+t ∧ (-t)+(t+u)=u := by grind
#print axioms frames

theorem light (a b : Int) : (a^2+b^2)^2-4*a^2*b^2=(a^2-b^2)^2 := by grind
#print axioms light

end R2456.CrossRadial
