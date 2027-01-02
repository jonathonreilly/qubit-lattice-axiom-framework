/- Constants used for square subdivision. The analytic estimates are hand proofs. -/
namespace R2456
theorem quarter_weights : (4:Nat)*2=8 ∧ 4*1=4 ∧ 4*2=2*4 ∧
    4*6=24 ∧ 4*2*2=16 ∧ 2*4=8 := by decide
#print axioms quarter_weights

theorem merge_areas : (4:Nat)*2=8 ∧ 4*4=16 ∧ 4*2*2=16 ∧
    2*2=4 ∧ 2*8=16 ∧ 6-4=2 := by decide
#print axioms merge_areas

theorem crossing_count (l:Nat) (hl:2≤l) :
    (l*l-1)+1=l*l ∧ (l*l-2)+2=l*l := by
  have h : 2 ≤ l*l := Nat.le_trans (by decide : (2:Nat) ≤ 2*2)
    (Nat.mul_le_mul hl hl)
  exact ⟨Nat.sub_add_cancel (Nat.le_trans (by decide) h), Nat.sub_add_cancel h⟩
#print axioms crossing_count

theorem four_sides (a e:Nat) : a+4*(a+e)=5*a+4*e := by
  omega
#print axioms four_sides

theorem base_tile_size (d q:Nat) :
    4*(d*q) = 2*(2*d*q) ∧ 2*(d*q) = 2*d*q := by
  exact ⟨(Nat.mul_assoc 2 2 (d*q)).trans
      (congrArg (fun x => 2*x) (Nat.mul_assoc 2 d q).symm),
    (Nat.mul_assoc 2 d q).symm⟩
#print axioms base_tile_size
end R2456
