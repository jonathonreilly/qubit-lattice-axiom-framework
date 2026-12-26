namespace R2456.HeatPriceB

theorem sizes (t : Nat) : 3*(2*t)^3 = 24*t^3 := by
   rw [Nat.mul_pow,← Nat.mul_assoc]
   <;> rfl
#print axioms sizes

theorem endpoints (d n : Nat) (h : 32 ≤ d) :
    (n ≤ d/8 → 2*(n+2)+1 < d) ∧
    (d/8 < n → 5 ≤ n ∧ n ≤ 5*(n-4) ∧ d<40*(n-4)) := by omega
#print axioms endpoints

theorem crease : (2:Nat)*32=64 ∧ 2*4=8 ∧ 2*2^3=4^2 ∧
    2*2=4 ∧ 2*6=12 ∧ 3*2=6 ∧ 6^2=36 ∧ 3*6=18 ∧ 9*2=18 ∧
    3*(3-1)=6 ∧ 3-1=2 ∧ 2-1=1 ∧ 1+1=2 := by decide +kernel
#print axioms crease

theorem exponents : 1*(1+2)=3 ∧ 2*(2+2)=8 ∧ (1:Nat)+1=2 ∧
    4*3=12 ∧ 3*2=6 ∧ 12*2=24 ∧ 24=3*8 ∧ 24=2*12 ∧
    4*2=8 ∧ 2*2+1=5 ∧ 8*5=40 ∧ 4*8=32 ∧ 2*6^2=72 ∧
    4-1=3 ∧ 4-2=2 ∧ 2-1=1 := by decide +kernel
#print axioms exponents

end R2456.HeatPriceB
