/- Integer powers, real mode counts and scalar cancellations for VIII. -/
namespace R2456
theorem patchCounts : (3:Nat)*3-3=6 ∧ 6/2=3 ∧ 2^3=8 ∧
    2*2*3=2*6 ∧ 6*2+3=15 := by decide
#print axioms patchCounts

theorem measurePowers : (9:Nat)-3=6 ∧ 9-6=3 ∧
    2*8=2^4 ∧ 8=2^3 ∧ (2*8)^2=2^8 ∧ 9=6+3 ∧ 3*2+3=9 ∧
    2*2*2*2=16 := by decide
#print axioms measurePowers

theorem patchMargins : (3:Nat)+2*3=9 ∧ 2*9<32+1 ∧
    2*4<32 ∧ 4+4=8 ∧ 4*8=32 ∧ 2*7<32 ∧ 5*1>2 := by decide
#print axioms patchMargins

theorem halfProducts (m l : Nat) : (2*m)*l=m*(2*l) ∧
    (2*l)*m = 2*(l*m) := by
  exact ⟨Eq.trans (congrArg (fun x : Nat => x*l) (Nat.mul_comm 2 m)) (Nat.mul_assoc m 2 l),
    Nat.mul_assoc 2 l m⟩
#print axioms halfProducts
end R2456
