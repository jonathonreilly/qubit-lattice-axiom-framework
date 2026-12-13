namespace R2456
theorem signalPowers :
    2*3=6 ∧ 2+1+2=5 ∧ 2*2=4 ∧ 3+4=7 ∧
    (1+0+3=2*2) ∧ 5+1=6 ∧ (1+1+1=3) := by decide
#print axioms signalPowers
theorem signalWindow :
    1+1=2 ∧ 2+2=4 ∧ 2*2=4 ∧
    4*2=8 ∧ 2<4 ∧ 1+1+1<4 := by decide
#print axioms signalWindow
theorem signalMove (p k n : Nat) (hp : p≤n) :
    p*k≤n*k := Nat.mul_le_mul_right k hp
#print axioms signalMove
end R2456
