namespace R2456

def rP (d : Int) := (d+3)*(d+5)*(d+6)
def rQ (d : Int) := (d+1)*(d+4)*(d+5)

theorem radialOuter (d : Int) :
  (d-2+3)*(d-2+6)*(d-2+7) = rQ d := by
  rw [show d-2+3=d+1 by omega, show d-2+6=d+4 by omega,
      show d-2+7=d+5 by omega]
  <;> rfl
#print axioms radialOuter

theorem radialInside (d : Int) :
   (d+4-1)*(d+3+2)*(d+4+2) = rP d ∧
   (d+5-2)*(d+3+3)*(d+4+3) = (d+3)*(d+6)*(d+7) := by
  rw [show d+4-1=d+3 by omega, show d+3+2=d+5 by omega,
      show d+4+2=d+6 by omega, show d+5-2=d+3 by omega,
      show d+3+3=d+6 by omega, show d+4+3=d+7 by omega]
  exact ⟨rfl,rfl⟩
#print axioms radialInside

theorem radialCosts : rP 0 * rQ 0 = 1800 ∧
   3+4=7 ∧ 3+5-2=6 ∧ 160≥2*10 ∧ 160≥2*38*2 ∧
   7-1=6 ∧ 64/2≥28 ∧ 2^15=2*2^14 := by decide
#print axioms radialCosts

theorem radialIteration (n : Nat) :
   64 * 2^n * 2^(n+1) = 128 * 2^(2*n) ∧
   128^7 * 2^(14*n) = (128 * 2^(2*n))^7 ∧
   28*n=14*n+14*n ∧ 14*n+14=14*(n+1) := by
  constructor
  · rw [Nat.mul_assoc, ←Nat.pow_add, show n+(n+1) = 1+2*n by omega,
       Nat.pow_add, ←Nat.mul_assoc]
  constructor
  · rw [Nat.mul_pow, ←Nat.pow_mul, show 2*n*7 = 14*n by omega]
  omega
#print axioms radialIteration

end R2456
