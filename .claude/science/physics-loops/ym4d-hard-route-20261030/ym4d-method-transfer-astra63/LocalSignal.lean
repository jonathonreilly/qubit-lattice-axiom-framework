namespace R2456.LocalSignal

theorem clearance : (6:Nat)-2=4 ∧ 4>2 ∧ 2*2=4 ∧ 2<6 ∧ 6^3=216 := by decide +kernel
#print axioms clearance
theorem entropyBounds : (2:Nat)^2=4 ∧ 2*1=2 ∧ 2*3=6 ∧ 2-1=1 := by decide +kernel
#print axioms entropyBounds
theorem rates : (1:Int)-3=-2 ∧ (2:Int)-1-3=-2 ∧ 2*(1:Int)=2 ∧ 4*1=4 := by decide +kernel
#print axioms rates
theorem frequency : (2:Nat)*2=4 ∧ 1+1=2 ∧ 2*2=4 ∧ 2-1=1 ∧ 3>2 ∧ 4>3 := by decide +kernel
#print axioms frequency
theorem binary (p a b : Nat) (h : a ≤ p*b) : a+p*b ≤ 2*(p*b) := by omega
#print axioms binary

end R2456.LocalSignal
