namespace R2456.SlabMoment

theorem sums : 2*3+1 ≤ 8 ∧ 4*2 < 10 ∧
    25*1*2 > (3:Nat)*8 ∧ 3*2-3=3 ∧ 2+1=3 ∧ 5*2≤11 := by decide +kernel
#print axioms sums

theorem projected : (2:Nat)*12=24 ∧ 3*12=36 ∧ 3*12+12=48 ∧
    2*24=48 ∧ 2*12+24=48 ∧ 12+12+18=42 ∧ 2*18+12=48 ∧
    2*18≥24 ∧ 24+12+12=48 ∧ 2*42>48 := by decide +kernel
#print axioms projected

theorem triple (a b c : Nat)
    (ha : a=12 ∨ a=18) (hb : b=12 ∨ b=18) (hc : c=12 ∨ c=18)
    (h : a+b+c<48) : a+b+c=36 ∨ a+b+c=42 := by omega
#print axioms triple

theorem balance : (2:Nat)*25*2*2=8*5*5 ∧ 2*25*4=8*5*5 ∧
    24*5>3*2*16 ∧ 42*5>3*2*16 ∧ 3*16*2<24*2+5*16 ∧
    3*16*4<42*4+5*16 ∧ 3*16=48 ∧ 496<37*16 := by decide +kernel
#print axioms balance

end R2456.SlabMoment
