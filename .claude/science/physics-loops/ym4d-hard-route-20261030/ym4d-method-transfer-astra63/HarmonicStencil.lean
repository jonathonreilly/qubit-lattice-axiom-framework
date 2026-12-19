namespace R2456.HarmonicStencil

theorem widths :
    (256:Nat)/16=16 ∧ 2*(1+16)=34 ∧ 2*(1+8)=18 ∧
    2*256=512 ∧ 2*16+2<256 ∧ 64*34>256 ∧
    18*16>256 ∧ 2+16<64 ∧ 3*(16+1)<256 ∧
    4*16+4<256 ∧ 2*16+2<128 ∧
    4*16*2+4<256 ∧ 128*18>256 := by decide +kernel
#print axioms widths

theorem orders (l : Nat) (hl : 1≤l) :
    1+2*(l-1)=2*l-1 ∧ 2*l-1≥1 ∧ 2*l-1<8*l ∧ l≤2*l := by omega
#print axioms orders

theorem shifts :
     (256:Nat)*8=2048 ∧ 34*8=272 ∧ 4*2<272 ∧
     2*4=8 ∧ 2*8<272 ∧ 255>128 ∧ 8+1=9 ∧ 1+1+1=3 ∧
     4*2=8 ∧ 3*8<32 ∧ 3*3<16 ∧ 2*3+1<8 := by decide +kernel
#print axioms shifts

end R2456.HarmonicStencil
