namespace R2456.ColdPair

theorem lower : (2:Nat)^2+1<4^2 ∧ (2:Nat)*2<8 ∧
     (2:Nat)^3=8 ∧ 2*2=4 ∧ 1*2*3*4=6*4 ∧ 4+1+1=2*3 := by decide +kernel
#print axioms lower

theorem scales : (14:Nat)-8=6 ∧ 14-2=12 ∧ 2+2=4 ∧
   2+2*2=6 ∧ 2*2=4 ∧ 2*3=6 ∧ 4+2=6 ∧ 2*6=12 ∧
   6-4=2 ∧ 2*2+2=6 ∧ (6:Nat)+2=8 := by decide +kernel
#print axioms scales

theorem kernel (x y : Nat) (h : x ≤ y) :
    (x+y)^3 ≤ 8*y^3 := by
  have a := Nat.pow_le_pow_left (show x+y ≤ 2*y by omega) 3
  rw [Nat.mul_pow] at a
  exact a
#print axioms kernel

theorem annulus : (1:Nat)^2+(2:Nat)^2<4^2 ∧ 4^2+4^2<8^2 ∧
     2*3-4=2 ∧ 3>2 ∧ 1*2+4=6 ∧ 6-2=4 := by decide +kernel
#print axioms annulus

end R2456.ColdPair
