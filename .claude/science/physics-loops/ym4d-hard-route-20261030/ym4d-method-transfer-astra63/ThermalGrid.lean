namespace R2456.ThermalGrid

theorem powers :
   (1:Nat)+1+1=3 ∧ 1+2=3 ∧ 2+2-3=1 ∧
   2+2-3=1 ∧ 1+1-1=1 ∧ 2-1=1 ∧ 2+2=4 ∧
   2*8+3=19 ∧ 4+1=5 ∧ 3+1=4 ∧ 2+2+2=6 := by decide +kernel
#print axioms powers

theorem margins :
   (1:Nat)*64>40 ∧ 1*100>2*40 ∧ 1*32>4*4 ∧
   1*64>2*4 ∧ 4*2<64 ∧ 4*8+2<64 ∧
   1*100-2>80 ∧ 2*2*4*2 < 100 ∧ 2*2*4<64 := by decide +kernel
#print axioms margins

theorem binom (h l k : Nat) (hl : 1 ≤ l) (he : k=h*l) :
    k+h*(l+1) ≤ 3*k ∧ h ≤ k := by
  have g := Nat.mul_le_mul_left h hl
  rw [Nat.mul_one] at g
  rw [Nat.mul_add, Nat.mul_one]
  omega
#print axioms binom

theorem stagger : 
    (100:Nat) - 2 > 80 ∧ 1*100 - 6 > 75 ∧ 3*100 - 18 ≥ 225 ∧
    3*100 - 6 ≥ 225 ∧ 2*100 + 10 < 5*75 ∧
    4*2/64 < 1 ∧ 2*2*2 < 64 := by decide +kernel
#print axioms stagger

theorem phase :
   1*4 > (2:Nat) ∧ 4*4 < 5*4 ∧ 1*4+1 < 2*4 ∧
   2^2 + 3^2 + 2^2 < 5^2 ∧ 2*2>3 ∧ 2+2=4 := by decide +kernel
#print axioms phase

end R2456.ThermalGrid
