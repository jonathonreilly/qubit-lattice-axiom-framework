namespace R2456.TransverseMoment

theorem exponents :
 (2:Nat)+4=6 ∧ 2*6-6=6 ∧ 2*6-2=2*5 ∧ 5+1=6 ∧
 2+2+2=6 ∧ 2+4=6 ∧ 2*5=10 ∧ 8-4=4 ∧
 2*6-2*5=2 ∧ 2*6>2*5 := by decide +kernel
#print axioms exponents

theorem coefficient :
   (2:Nat)*2=4 ∧ 24=4*6 ∧ (2:Nat)^2<3^2 ∧
   1+2=3 ∧ 3-1=2 ∧ 3-2=1 ∧ 3*2-4=2 ∧
   (2:Nat)^2-1=3 ∧ 2^2+2^2<4^2 := by decide +kernel
#print axioms coefficient

end R2456.TransverseMoment
