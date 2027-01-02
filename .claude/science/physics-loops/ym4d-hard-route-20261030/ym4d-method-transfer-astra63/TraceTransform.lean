namespace R2456.TraceTransform

theorem gaussian :
    (2^4 : Nat)/4=4 ∧ 6*4=24 ∧ 4*6=24 ∧ (4:Int)-2=2 ∧
    (4:Int)-2*2=0 ∧ (2:Int)*(4-2)-3=1 ∧ (2:Int)-1=1 ∧ 4-1=3 := by decide
#print axioms gaussian

theorem subtract (s x a b : Int) :
  (b-a)*(s+a)*(s+b) - (b-x)*(s+x)*(s+b) - (x-a)*(s+x)*(s+a)
      = (b-a)*(x-a)*(x-b) ∧
  ((b-x)+(x-a)=b-a) ∧ (b-x)*a+(x-a)*b=(b-a)*x := by grind
#print axioms subtract

theorem payoff (q a b : Int) :
    (q+a)*(q+b)=q^2+(a+b)*q+a*b ∧
    (q+a)^2-(q-a)^2=4*q*a := by grind
#print axioms payoff

theorem jump (s t y : Int) :
    (s-t+y)*(s-t-y)=(s-t)^2-y^2 ∧
    (s-t+y)-(s-t-y)=2*y := by grind
#print axioms jump

end R2456.TraceTransform
