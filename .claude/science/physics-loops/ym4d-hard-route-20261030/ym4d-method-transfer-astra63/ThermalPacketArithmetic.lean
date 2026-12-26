namespace R2456
theorem thermalPacketPowers :
   10+2+14=26 ∧ 4+10=14 ∧ 1+14=15 ∧ 4+2=6 ∧
   2*14=28 ∧ 2*13=26 ∧ 6+4=10 ∧ 1+2≤4 ∧ 2<14 := by decide
#print axioms thermalPacketPowers
theorem thermalPacketMargins :
   4<64 ∧ 10<64 ∧ 1+1+1≤4 ∧
   2*2=4 ∧ 3<4 ∧ 2*2<5 ∧ 2*3>5 := by decide
#print axioms thermalPacketMargins
theorem thermalPacketBlank (w Y : Nat) (hw : 64*w≤Y) :
     4*(w+2*(Y/64))≤Y := by omega
#print axioms thermalPacketBlank
theorem thermalPacketCosts :
    4*2=8 ∧ 8+8+8<32 ∧
    2*2=4 ∧ 2+1+1=4 ∧ 1+1≤3 := by decide
#print axioms thermalPacketCosts
end R2456
