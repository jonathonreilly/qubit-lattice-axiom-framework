namespace R2456.LimitStress

-- Cleared coefficient arithmetic for the transverse change of coordinates.
theorem twoLegs (x a b : Int) :
   x*(a+(1-x)*b)^2+(1-x)*(a-x*b)^2 = a^2+x*(1-x)*b^2 := by grind
#print axioms twoLegs

theorem radialPhase (k y p v : Int) :
   (k*y-2*p*v)^2 = k^2*y^2-4*k*y*p*v+4*p^2*v^2 := by grind
#print axioms radialPhase

-- Six times the extra pieces in the variation of the improved scalar stress.
theorem improved (u v t : Int) :
   4*(u+v)-2*t-2*(2*u+2*v-t) = 0 := by grind
#print axioms improved

theorem curlTerm (a b c d h r : Int) :
   4*(a-b)+(h-c)-(h-d)+(b-r)-(a-r) = 3*(a-b)-c+d := by grind
#print axioms curlTerm

theorem recover (t : Int) :
    3*(4*t-t)-t=8*t := by grind
#print axioms recover

theorem powers :
  5=4+1 ∧ 7=5+2 ∧ 2*5=6+2+2 ∧ 2*3=4+1+1 ∧
  3=1+2 ∧ 2*5-2=8 ∧ 8>2*3 ∧ 4+4=8 ∧ 6=4+2 ∧ 3*(4-1)>1 := by
  decide +kernel
#print axioms powers

theorem orders (p d : Nat) (h : d>2*p+5) :
    2*p+d+3 ≤ 2*(d-1) ∧ 4*p ≤ 2*(d-1) := by omega
#print axioms orders

theorem detector :
   16-1=15 ∧ 1+1=2 ∧ 2*2<15 ∧ 4-1=3 ∧ 5>4 := by decide +kernel
#print axioms detector

theorem weights (d u v : Int) :
   (d+2)*u*v-2*u*v-d*u*v=0 := by grind
#print axioms weights

end R2456.LimitStress
