namespace R2456.PriceLevels

theorem splitMargins :
    (1:Nat)*8<64 ∧ 1*64<128 ∧ 128*8<2048 ∧ 128<2048 ∧
    4*4*4 < 1000 ∧ 4*8<128 ∧ 4*2*2<128 ∧ 16*2<64 ∧
    (2:Nat)*8<64 ∧ 2*4<64 ∧ 1*128 < 2048 ∧ 3*3<32 ∧
    (2:Nat)*4<32 ∧ 1*3<4 ∧ 1*2<3 ∧ 64*2<1000 ∧ 5*64<1000 := by decide +kernel
#print axioms splitMargins

theorem thermalPowers :
    (8:Nat)+2=10 ∧ 8+2+2=12 ∧ 12/2=6 ∧ 2*8=16 ∧
    2+1=3 ∧ 3+1=4 ∧ 1*8+2=10 ∧ 8*2=16 ∧ 2*16=32 ∧
    8+4=12 ∧ 12+4=16 ∧ 3*2=6 ∧ 2*32=64 ∧ 1*2+1=3 := by decide +kernel
#print axioms thermalPowers

theorem codeBounds :
    5*8 < (64:Nat) ∧ 2*3<8 ∧ 1*4<8 ∧ 4*2<16 ∧ 1*2<4 ∧
    8*8=64 ∧ 3*8<32 ∧ 2*3*4<32 ∧ 4*8<128 ∧
    (2:Nat)*3 + 1 < 8 ∧ 3*2*4 < 32 ∧ 3*4<16 := by decide +kernel
#print axioms codeBounds

theorem movement (p q : Nat) (h : 2048*p≤q) (hp : 1≤p) :
    128*p+2≤q ∧ 4*p+2≤q ∧ 128*p ≤ q/8 ∧ 4*p ≤ q/4 := by omega
#print axioms movement

theorem weight (p q n : Nat) (hp : 1≤p) (h : n*p ≤ q) :
    n ≤ q := by
  have t := Nat.mul_le_mul_left n hp
  rw [Nat.mul_one] at t
  exact Nat.le_trans t h
#print axioms weight

end R2456.PriceLevels
