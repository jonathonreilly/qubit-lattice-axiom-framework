/- Integer counts and rational exponent comparisons for VI. -/
namespace R2456

theorem coarsePowers : (1:Nat)*50 < 1*100 ∧
    1*32<1*50 ∧ 4*8=32 ∧ 4*50 < 32*8 ∧ 4*25=100 := by decide
#print axioms coarsePowers

theorem coldMargins : (4:Nat) < 32 ∧ 2*6<32 ∧ 4*6<32 ∧ 2*9<32 ∧
    4+2=6 ∧ 4+2+3=9 ∧ 4+5=9 ∧ 7+1+4=12 ∧ 2*12<32 := by decide
#print axioms coldMargins

theorem sideConditions : (2:Nat)^16=65536 ∧ 4096≥1024 ∧ 4096≥64 ∧
    1024≤2047 ∧ 3*4=12 ∧ 1*2*3*4=24 ∧ 4*3/2=6 := by decide
#print axioms sideConditions

theorem meshScaling : (4:Nat)-2=2 ∧ 5>4 ∧ 2+3>4 ∧
    (2:Nat)^4=16 ∧ 16=15+1 ∧ 15*3=45 ∧ 6=3*2 ∧ 2*6=3*4 := by decide
#print axioms meshScaling

theorem pairedSizes (n l d : Nat) : (n*l)*d = n*(l*d) ∧
    (n*l*l)*d=(n*l)*(l*d) := by
  exact ⟨Nat.mul_assoc n l d, Nat.mul_assoc (n*l) l d⟩
#print axioms pairedSizes

theorem fourthPower (n l:Nat) : (n*l)^4=n^4*l^4 := by
  exact Nat.mul_pow n l 4
#print axioms fourthPower
end R2456
