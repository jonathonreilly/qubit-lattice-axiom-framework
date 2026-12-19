/- Integer identities for scales and orbit dimensions at the edge. -/
namespace R2456
theorem edgeScales : (4:Nat)*2=8 ∧ 2*4=8 ∧ (1:Nat)*4=4 ∧
    2*2+2*2=8 ∧ 2*12<32 := by decide
#print axioms edgeScales

theorem edgeDims : (9:Nat)-3=6 ∧ 9-2=7 ∧ 3+2*2=7 ∧
    2*3=6 ∧ 3*3=9 ∧ 7+2=9 ∧ 2*2=4 ∧ 3+1=4 := by decide
#print axioms edgeDims

theorem edgeCoeffs : (2:Nat)*4=8 ∧ 2*1*4*1=2*2*2 ∧
    9-2=7 ∧ 4*2=8 ∧ 4*2/2=4 ∧ 4*2/4=2 ∧ 2*2+2=6 := by decide
#print axioms edgeCoeffs

theorem twoGaps (n w : Nat) (h : 2*w ≤ n) :
    2*(n-2*w)+4*w=2*n ∧ 2*w+(n-2*w)=n := by
  have a : n-2*w+2*w=n := Nat.sub_add_cancel h
  have b : 4*w=2*(2*w) := Nat.mul_assoc 2 2 w
  exact ⟨Eq.trans (congrArg (fun z : Nat => 2*(n-2*w)+z) b)
    (Eq.trans (Nat.mul_add 2 (n-2*w) (2*w)).symm (congrArg (fun z : Nat => 2*z) a)),
    Eq.trans (Nat.add_comm (2*w) (n-2*w)) a⟩
#print axioms twoGaps
end R2456
