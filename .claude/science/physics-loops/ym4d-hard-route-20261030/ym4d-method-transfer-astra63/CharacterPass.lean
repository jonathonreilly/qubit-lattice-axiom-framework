namespace R2456.CharacterPass

theorem smoothing : (2:Nat)*8=16 ∧ 8=4*2 ∧ 8*32=256 ∧ 16*32=512 ∧
    16*2<64 ∧ 2*4=8 ∧ 1+1≤4 ∧ 2*8=16 := by decide +kernel
#print axioms smoothing
theorem separation : (16:Nat)*2≤64 ∧ 2+8<16 ∧ 16-4≥8 ∧ 16+4<32 ∧
   2*2=4 ∧ 1*4=4 ∧ 4*2=8 ∧ 8+8=16 ∧ 2^3=8 ∧ 4^2=16 := by decide +kernel
#print axioms separation
theorem marks (s : Nat) : s*(2*s)=2*s^2 := by
  rw [Nat.mul_left_comm, Nat.pow_two]
#print axioms marks
theorem abundant (s left right : Nat) (h : left+right=2*s) :
    s≤left ∨ s≤right := by omega
#print axioms abundant
theorem levels (l j : Nat) (hj : j ≤ l+1) : j+1 ≤ l+2 := by omega
#print axioms levels
theorem energy (h r m : Nat) (hr : r≤m) (ha : h=2*m+1) : 2*(h-r)≥h ∧
    h>m ∧ h-r>0 := by omega
#print axioms energy
theorem sine (x : Nat) (h : x≥8) : x/8≥1 ∧ 2*(x/8)≥x/8 ∧ 16*(x/8)≥x := by omega
#print axioms sine

end R2456.CharacterPass
