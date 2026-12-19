namespace R2456.MovingBoundary

theorem powers : (3:Nat)+2=5 ∧ 2*5=10 ∧ 10-6=4 ∧ 8-4=4 ∧ 2+4=6 ∧ 10>6 := by decide +kernel
#print axioms powers
theorem radial : (2:Nat)*5>6 ∧ 2+2=4 ∧ 2+1=3 ∧ 6-1=5 ∧ 5+1=6 := by decide +kernel
#print axioms radial
theorem waveIteration (n : Nat) : 2*(n+1)=2*n+2 := by omega
#print axioms waveIteration

end R2456.MovingBoundary
