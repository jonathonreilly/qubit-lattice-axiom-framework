namespace R2456.Capture

theorem sizes : (3:Nat)*2^3=24 ∧ 2*4=8 ∧
    2*2=4 ∧ 2*3=6 ∧ 8*8=64 ∧ 3+1=4 ∧ 6*3=18 := by decide +kernel
#print axioms sizes

theorem single : 2*(3*18:Nat)+6=114 ∧
    2*3*18 ≤ 114-6 ∧ (3:Nat)+3<114 ∧ 2*3=6 := by decide +kernel
#print axioms single

theorem retained : (30:Nat)≥2+20 ∧ 2*2=4 ∧ 149>3+2 ∧ 227>4+2 ∧
    2*149>4 ∧ (129-2)*4>400+100 ∧ 16>3+1 ∧ 2*32=64 ∧
    2*2<5 ∧ 2000*2=4000 := by decide +kernel
#print axioms retained

end R2456.Capture
