namespace R2456.TiledPrice

theorem lastGrade : (3:Nat)*8+1=25 ∧ 2*2=4 ∧ 4>3 ∧
    25*2*4=25*8 ∧ 3+1=4 ∧ 4*3+6=18 := by decide +kernel
#print axioms lastGrade

theorem cycles : (1:Nat)*(1+2)=3 ∧ 2*(2+2)=8 ∧ 3*(3+2)=15 ∧
   15+3*3=24 ∧ 4*8 ≥ 24 ∧ 4*3+2*8 ≥ 24 ∧ 6*3+8 ≥ 24 ∧
   8*3=24 ∧ 4*3=12 ∧ 6*3=18 ∧ 4+4-2>4 ∧ 2*4≤16 ∧ 2*7<16 := by decide +kernel
#print axioms cycles

theorem diagram (a b h : Nat) (size : 4≤a+b+h) (odd : a=0 ∨ (4≤a ∧ a%2=0))
    (cost : 3*a+8*b+15*h < 24) : h=0 ∧ ((a=4 ∧ b≤1) ∨ (a=6 ∧ b=0)) := by omega
#print axioms diagram

theorem analytic : 12+12=24 ∧ 18+18=36 ∧ (24:Nat)+18=42 ∧
   24+24=48 ∧ 2*12+18=42 ∧ 30+12=42 ∧ 12+18=30 ∧
   12+12+12<42 ∧ 42<48 ∧ 6*4=24 ∧ 6*6=36 ∧ 36-24=12 := by decide +kernel
#print axioms analytic

theorem margin : 16*31=496 ∧ 4*31*3*496=24*37*4*31+25*6*496 ∧
   3*496*31+3*6*496=48*37*31 ∧ 42*37>3*496 ∧
   24*37*31>3*6*496 ∧ (6:Nat)<31 ∧ 37*8<496 ∧ 37*13<496 := by decide +kernel
#print axioms margin

end R2456.TiledPrice
