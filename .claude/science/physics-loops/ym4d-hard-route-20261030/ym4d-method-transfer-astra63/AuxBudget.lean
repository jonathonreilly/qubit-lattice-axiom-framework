namespace R2456.AuxBudget

theorem attachments : 8*8=64 ∧ 2*16=32 ∧ 2+2*2=6 ∧
    4 ≥ (1:Nat) ∧ 3+1=4 ∧ 10>9 ∧ 16*4>1 ∧ 4*2=8 := by decide +kernel
#print axioms attachments

theorem changePrice : (1:Nat)*128>2 ∧ 7*128>16 ∧ 128<256 ∧
    64<128 ∧ 32<64 ∧ 2*32=64 ∧ 3+1=4 ∧ 4*2=8 := by decide +kernel
#print axioms changePrice

theorem slabCosts : 3*3=9 ∧ (1:Nat)*5<3*2 ∧ 1+31=32 ∧ 3*4<32 ∧
    31*3=93 ∧ 17*2*2=68 ∧ 93=68+25 ∧ 25*4>96 ∧
    17*2=31+3 ∧ 2*3+3=9 ∧ 2*3=6 ∧ 2*16=32 := by decide +kernel
#print axioms slabCosts

end R2456.AuxBudget
