namespace R2456.FixedRing

theorem gaussian : 2*2=4 ∧ 4/2=2 ∧ 2*2-2=2 ∧ 2-1=1 := by decide +kernel
#print axioms gaussian
theorem degree : 4+2=6 ∧ 4-1+2=5 ∧ 4-2+2=4 ∧ 4-3+2=3 ∧ 4-4+2=2 ∧
    6=2+2*2 ∧ 5=1+2*2 ∧ 4=2+2 ∧ 3=1+2 := by decide +kernel
#print axioms degree
theorem loss : 3*(4-1) ≥ 2*4 ∧ 4+1=5 ∧ 300≥5*3+3+3 ∧
    100>5*3+3+3 ∧ 1<2 ∧ 2*2=4 := by decide +kernel
#print axioms loss
theorem budget (n d : Int) (hn : 0 ≤ n) (hd : 0 ≤ d) (hc : 100*n ≤ d) :
    300*n+15*d+3*d ≤ 100*d ∧ 8*d ≤ 9*d := by omega
#print axioms budget

end R2456.FixedRing
