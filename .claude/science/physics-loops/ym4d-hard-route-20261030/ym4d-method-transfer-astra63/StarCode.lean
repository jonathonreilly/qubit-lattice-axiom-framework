namespace R2456.StarCode
theorem grid : 8^3=512 ∧ (8/2:Nat)^3=64 ∧ 2*64=128 ∧
    12-6+1=7 ∧ 8-1=7 ∧ 512-1+3=514 ∧
    4^3-1+3=66 ∧ 3*3*3+3*3+3=39 ∧ 3*3+1+3=13 ∧
    128*7=896 ∧ 1536=128*12 := by decide +kernel
#print axioms grid
theorem costs : (257:Rat)/448 = 514/896 ∧ (448:Rat)/257>17/10 ∧
    (448:Rat)/257<2 ∧ (257:Rat)/448*128-64=66/7 ∧
    (1:Rat)≤66/7 ∧ (13:Rat)≤2*(66/7) ∧
    (39:Rat)≤5*(66/7) ∧ (66:Rat)≤7*(66/7) := by decide +kernel
#print axioms costs
theorem bins (d : Nat) (p : d ≤ 7) :
    d=0 ∨ d=1 ∨ 2≤d ∧ d≤4 ∨ 5≤d ∧ d≤6 ∨ d=7 := by omega
#print axioms bins
end R2456.StarCode
