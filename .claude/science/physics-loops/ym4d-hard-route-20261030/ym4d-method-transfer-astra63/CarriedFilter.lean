namespace R2456.CarriedFilter

theorem periodRatios : 2*(1+16)=34 ∧ 2*(1+8)=18 ∧
    16*16=256 ∧ 16*2<256 ∧ 512=2*256 := by decide +kernel
#print axioms periodRatios
theorem stageRoom : 8*256=2048 ∧ (1:Nat)*1024+2048 ≤ 2*2048 ∧
    2048*2<128*2048 ∧ 2*128<2048 := by decide +kernel
#print axioms stageRoom
theorem centered (k L d l : Nat) (hk : k < L) (hd : 8*L*d ≤ l) :
    8*k*d ≤ l := by
  have hu := Nat.mul_le_mul_right d (Nat.mul_le_mul_left 8 (Nat.le_of_lt hk))
  exact Nat.le_trans hu hd
#print axioms centered
theorem angles : 8*34=272 ∧ 2*2<272 ∧ 4*272=1088 := by decide +kernel
#print axioms angles
theorem innerCosts : 1*128<256 ∧ 2*128<512 ∧ 3*64<256 ∧
    8*16<256 ∧ 4*32<256 ∧ 7*256<18*128 := by decide +kernel
#print axioms innerCosts
theorem offsets : 2*64<256 ∧ 2*(256+1)<2048 ∧ 8*64≤2048 ∧
    3*2*16 < 256 ∧ 5*2*16<3*256 := by decide +kernel
#print axioms offsets
theorem losses (a n k : Nat) (h : (a+2)*k ≤ a*k + 7*n) :
    2*k ≤ 7*n := by rw [Nat.add_mul] at h; omega
#print axioms losses
theorem capRatio (n C : Nat) (h: 1≤n) : C*(n+1) ≤ C*(2*n) :=
   Nat.mul_le_mul_left C (by omega)
#print axioms capRatio

end R2456.CarriedFilter
