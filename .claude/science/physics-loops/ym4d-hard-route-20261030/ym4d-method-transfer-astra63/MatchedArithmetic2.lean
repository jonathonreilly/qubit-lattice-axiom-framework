namespace R2456

theorem matchedTime (p b n : Nat) :
  (4*p)*(b*n)=(2*b)*(2*p*n) ∧ 2*(2*b)=4*b := by grind
#print axioms matchedTime

theorem matchedPower (p b l : Int) :
   l*(2*b)+(4*p-2*b*l)=4*p ∧ 2*(2*b)=4*b := by grind
#print axioms matchedPower

end R2456
