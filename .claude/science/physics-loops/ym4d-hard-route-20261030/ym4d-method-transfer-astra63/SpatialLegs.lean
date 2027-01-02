namespace R2456.SpatialLegs

theorem shells :
 (20:Nat)^2-1>18^2 ∧ 21<22 ∧
 (80:Nat)^2-1>78^2 ∧ 84<86 ∧
 20>1 ∧ 16*9>43+4 ∧ 16*39>43+4 ∧ 43-9 < 40 := by decide +kernel
#print axioms shells

theorem legs (a b t : Int) :
    2*a + (b-a) = 2*b-(b-a) ∧ (2*a+t)-t=2*a ∧
    (2*a+t)+t=2*(a+t) ∧ (2*b-t)+t=2*b ∧
    (2*b-t)-t=2*(b-t) := by omega
#print axioms legs

theorem tube :
 (40:Nat)+1 < 50 ∧ 2*2*(2*50+2*2) < (40-2)^2 ∧
 2*40-40>0 := by decide +kernel
#print axioms tube

theorem powers (m : Nat) (h : 2 ≤ m) :
    (m-1)*2 = 2*m-2 ∧ m-2+1=m-1 ∧
    2*3=6 ∧ 6-1*2=2*2 ∧ 12-5=7 ∧ 5+2=7 ∧
    2*7=12+2 ∧ (2:Nat)^2=4 := by omega
#print axioms powers

end R2456.SpatialLegs
