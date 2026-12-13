namespace R2456

theorem boostPlane : 5^2-3^2=4^2 ∧ 5+3=2*4 ∧
    1*4≤2*3 ∧ 2*4^2≤3*(5*3) := by decide
#print axioms boostPlane

theorem boostStrip (u : Nat) :
  2*(4 + 2*u*2) ≤ 16*(1+u) ∧ 4*16*u=64*u := by omega
#print axioms boostStrip

theorem boostHeat (j l : Nat) :
  64*(1+max j l) + 2*(j+l) ≤ 64+66*(j+l) := by omega
#print axioms boostHeat

theorem boostTime (t : Nat) :
  4*t/2=2*t ∧ 2*t+4*t ≤ 2*(4*t) ∧
  2^4 * t^4 = (2*t)^4 ∧ 66^4 * t^4 = (66*t)^4 := by
  exact ⟨by omega, by omega, (Nat.mul_pow 2 t 4).symm, (Nat.mul_pow 66 t 4).symm⟩
#print axioms boostTime

end R2456
