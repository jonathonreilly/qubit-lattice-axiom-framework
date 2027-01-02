namespace R2456.CellThermal

theorem orientation : (2:Nat)^3=8 ∧ 8<16 ∧ 2*8=16 ∧ 16*2=32 ∧ 8*4=32 := by decide +kernel
#print axioms orientation
theorem clearance : (8:Nat)-2=6 ∧ 6>4 ∧ 16=2*8 ∧ 2*2=4 ∧ 6>2+1 := by decide +kernel
#print axioms clearance
theorem octants : (3:Nat)+1=4 ∧ 1+2+4=7 ∧ 7<8 ∧ 8+8=16 ∧ 64=4*16 := by decide +kernel
#print axioms octants
theorem price : 2*2=4 ∧ (2:Nat)*3=6 ∧ 2*2*2=8 ∧ 4*2*2=16 ∧ 4*4=16 := by decide +kernel
#print axioms price
theorem commonGap (j l : Nat) (h : j < l) (b c : Nat) (hb : b < 8) (hc : c < 8) :
  64*j+b+32 ≤ 64*l+c := by omega
#print axioms commonGap
theorem repeatCount (m n : Nat) (h : m=n+n) : 2*n=m := by omega
#print axioms repeatCount
theorem exponents (d : Nat) : 2*(2*(d+1))=4*(d+1) ∧ 2*(d+1)=2*d+2 := by omega
#print axioms exponents

end R2456.CellThermal
