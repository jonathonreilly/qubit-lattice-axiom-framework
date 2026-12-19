namespace R2456.AngularDetector

theorem geometry (d : Nat) : 16*(2*d+2) < 128*(d+1) := by omega
#print axioms geometry
theorem modulation (i : Nat) : 2^i+1 ≤ 2^(i+1) := by
  have h : 0 < (2:Nat)^i := Nat.pow_pos (by decide)
  rw [Nat.pow_succ]
  omega
#print axioms modulation
theorem support : 8-1=7 ∧ 2*4=8 ∧ 8>2 ∧ 4>2 := by decide +kernel
#print axioms support
theorem profile : 5*4=20 ∧ 2*10=20 ∧ 2*4=8 ∧ 2*2=4 ∧ 2*5=10 := by decide +kernel
#print axioms profile
theorem costs (j : Nat) : j+1 ≤ 4*(j+1) ∧
    4*(j+1)+j ≤ 6*(j+1) ∧ 4*(j+1)≥4 := by omega
#print axioms costs
theorem energy : 6+4=10 ∧ 8+2=10 ∧ 2*4=8 ∧ 4+4=8 ∧ 6+2=8 ∧ 2+2=4 := by decide +kernel
#print axioms energy
theorem iterative (n : Nat) : 2*(n+1)+2 = 2*n+4 := by omega
#print axioms iterative

end R2456.AngularDetector
