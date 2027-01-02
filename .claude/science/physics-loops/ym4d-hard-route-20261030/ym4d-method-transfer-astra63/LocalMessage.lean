namespace R2456.LocalMessage

theorem times : (2:Nat)*256=512 ∧ 2*64=128 ∧ 128*2=256 ∧
   256-2≥128 ∧ 16*2=32 ∧ 1*32≤2*32 ∧ 16*256*2=8192 := by decide +kernel
#print axioms times
theorem box : (4:Nat)*2^3=32 ∧ 32+1=33 ∧ 32*32=1024 ∧
   8*2=16 ∧ 2*16=32 ∧ 2*8=16 ∧ 4*4=16 ∧
   4*2<16 ∧ 2*2+2*2<16 := by decide +kernel
#print axioms box
theorem scales : (3:Nat)+1=4 ∧ 3*4=4*3 ∧ 3*2=6 ∧ 2+2=4 ∧ 4*3=12 ∧
   4*16>32 ∧ 8+8=16 ∧ 4+1<8 ∧ 8<16 ∧ 2*4=8 := by decide +kernel
#print axioms scales
theorem ranks (m : Nat) (h : 1≤m) : m^2=m*m ∧ 1+2*m≤3*m := by
  exact ⟨Nat.pow_two _, by omega⟩
#print axioms ranks
theorem logs (a : Nat) : 3*(4*a)=4*(3*a) ∧ 2*4*a=8*a ∧ 16*(2*a)=32*a := by omega
#print axioms logs

end R2456.LocalMessage
