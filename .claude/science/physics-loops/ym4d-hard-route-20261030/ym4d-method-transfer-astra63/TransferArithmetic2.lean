namespace R2456

theorem rectangleScale :
    3*4=12 ∧ 12<4*4 ∧ ((1:Int)^4+(-1)^4 > 0) ∧
    1-3=( -2:Int) ∧ 3 = 1+2 := by decide
#print axioms rectangleScale

theorem narrowMargins :
    2*64 ≤ 128 ∧ 2*128=256 ∧ 2+1=3 ∧ 2*2>3 ∧ 2*1<3 ∧
    3*(2+1)+2=11 ∧ 2+2+1=5 ∧ 11<3*5 := by decide
#print axioms narrowMargins

theorem transferShell (a b : Nat) :
   (3*a ≤ 2*b → a ≤ b ∧ 3*(2*b-a) ≥ 4*b) ∧
   (2*b ≤ 3*a → 3*(2*a) ≥ 4*b) ∧
   2*2*a-3*a=a := by omega
#print axioms transferShell

theorem energyRepeat (f : Nat → Nat) (c : Nat) (h0 : f 0 = 0)
     (h : ∀ j, f (j+1) ≤ f j + c) (k : Nat) :
     f k ≤ k*c := by
  induction k with
  | zero => rw [h0, Nat.zero_mul]; exact Nat.le_refl 0
  | succ j ih =>
    rw [Nat.succ_mul]
    exact Nat.le_trans (h j) (Nat.add_le_add_right ih c)
#print axioms energyRepeat

end R2456
