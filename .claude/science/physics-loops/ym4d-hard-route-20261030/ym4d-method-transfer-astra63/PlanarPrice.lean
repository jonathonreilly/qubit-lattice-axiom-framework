namespace R2456.PlanarPrice

theorem aggregate : (20:Nat) ≥ 17+1+1 ∧ 17 > 16 ∧
    16 ≥ 4+12 ∧ 12 ≥ 1 ∧ 20 ≥ 1+4+1+14 ∧ 14 ≥ 2 ∧
    (100:Nat)≥4 ∧ 2*1=2 ∧ 1+1=2 ∧ 3+3=6 := by decide +kernel
#print axioms aggregate

theorem startPrice : (2:Nat)*200=400 ∧ 2*16=32 ∧ 2*(200-160)=80 ∧
    80≥20 ∧ 2*160=310+10 ∧ 310>150+1 ∧ 1+149=150 ∧
    3+1=4 ∧ 1+1+2*1=4 := by decide +kernel
#print axioms startPrice

theorem ordinary : (30:Nat)≥20 ∧ 30*2+10=70 ∧ 10=9+1 ∧
    150>70+1 ∧ 2*149≥70+227+1 ∧ 310≥227+1 ∧
    4=8/2 ∧ 2*2≤5 ∧ 5*3+2*2<4*5 ∧ 149>3 ∧ 227>4 := by decide +kernel
#print axioms ordinary

theorem rowHeat : 3*43>2+(125:Nat) ∧ 4*125≥400+100 ∧
    3*43*4>400+100+2*4 ∧ 2*2=4 ∧ 4+2=6 ∧ 3*2=6 := by decide +kernel
#print axioms rowHeat

end R2456.PlanarPrice
