namespace R2456

theorem capPriceDrop (a : Nat) (h : a + a ≤ a) : a = 0 :=
  Nat.eq_zero_of_le_zero (Nat.le_of_add_le_add_left (show a + a ≤ a + 0 from h))
#print axioms capPriceDrop

theorem axialIteration (m B : Nat) (h : B + B ≤ m) : (m + m)*B ≤ m*m :=
  Eq.mpr (congrArg (fun t => t ≤ m*m)
    ((Nat.add_mul m m B).trans (Nat.mul_add m B B).symm)) (Nat.mul_le_mul_left m h)
#print axioms axialIteration

theorem outerBoundaryCosts : 2 * 4 - 2 = 6 ∧ 4 - 1 = 3 ∧ 2 - 1 = 1 := by decide
#print axioms outerBoundaryCosts

theorem powerLossOrdering : 2 < 3 ∧ 3 < 4 ∧ 2 + 1 = 3 ∧ 2 * 1 < 4 := by decide
#print axioms powerLossOrdering

theorem localPairMargin (d : Nat) : d+1-d = 1 :=
  Nat.add_sub_cancel_left d 1
#print axioms localPairMargin

end R2456
