namespace R2456.TwoWaves

theorem single (t j : Int) :
    (j+1)*(j+3)=j*(j-1)+5*j+3 ∧
    2*t*t + 5*t*(1-t) + 3*(1-t)^2 = 3-t := by grind
#print axioms single

theorem mixed (t k : Int) :
    (k+3)^2 - (k+1)^2 = 4*k+8 ∧
    9*(1-t)^2 + 4*t + 8*t*(1-t) = (3-t)^2 := by grind
#print axioms mixed

theorem equalEven (j : Int) :
   (2*j+5)*(2*j+1) = 4*j*j+12*j+5 ∧
   (2*j+4)*(2*j) = 4*j*j+8*j := by grind
#print axioms equalEven

set_option maxHeartbeats 800000 in
theorem equal (t : Int) :
   2*(6*(1-t^2)^3+4*(1-t)*t^2*(1+t^2)+(12-8*t)*t^2*(1-t^2)+5*t^2*(1-t^2)^2)
     = (3-t)^2*(1-t)*(1+t)^3+(3-t^2)*(1-t)^4 := by grind
#print axioms equal

theorem monomials :
    (2:Nat)+2 > 3+0 ∧ 2+2 > 0+3 ∧ 3+3 > 2+2 ∧ 3+3 > 0+0 := by decide +kernel
#print axioms monomials

theorem differenceWeights (s : Int) :
  (s+2)+1-(s-1)=4 ∧ (s+2)-3+6=s+5 ∧
  (s+2)-3+5=s+4 ∧ s+5-(s+1)=4 ∧ (s+2)-2=s := by grind
#print axioms differenceWeights
end R2456.TwoWaves
