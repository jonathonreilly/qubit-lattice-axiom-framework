namespace R2456.ColumnSeparation

theorem shifts : (1:Nat)+2+4=7 ∧ 7*16=112 ∧ 112+3<128 ∧
    16-3=13 ∧ 13>4+2*4 ∧ 256-115>13 := by decide +kernel
#print axioms shifts
theorem margins : (512:Nat)=4*128 ∧ 512=2*256 ∧ 512=16*32 ∧ 512=256*2 ∧
    64>32+1 ∧ 128=2*64 ∧ 2*128+2*128=512 ∧ 2*128=256 ∧
    2*32<128 ∧ 2^4=16 ∧ 85=4^3+4^2+4^1+1 := by decide +kernel
#print axioms margins
theorem codes (a b c d e f : Nat) (ha:a≤1) (hb:b≤1) (hc:c≤1)
    (hd:d≤1) (he:e≤1) (hf:f≤1) (h:a+2*b+4*c=d+2*e+4*f) :
    a=d ∧ b=e ∧ c=f := by omega
#print axioms codes
theorem heat (k : Nat) : 2*2+2*(2+2)=12 ∧ 12+1=13 ∧
    4*2=8 ∧ 8*16+2*128≤512 ∧ 3*(4*k)=4*(3*k) := by omega
#print axioms heat
theorem entropy : (4:Nat)-1=3 ∧ 4*3=3*4 ∧ 4-3=1 ∧ 3<4 ∧
    2^4=16 ∧ 16*32=512 ∧ 2+2=4 ∧ 3+1=4 := by decide +kernel
#print axioms entropy

end R2456.ColumnSeparation
