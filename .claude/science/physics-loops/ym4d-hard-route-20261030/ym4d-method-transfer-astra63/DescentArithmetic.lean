/- Finite counts and spare margins for XXVII. -/
namespace R2456
theorem descentCounts :
    (2:Nat)^4=16 ∧ 2*2=4 ∧ 2*4=8 ∧ 2^6=64 ∧
    4+1=5 ∧ 5^4=625 ∧ 2*4<10 ∧ 4*2<100 := by decide
#print axioms descentCounts
theorem arcAssignments :
    ([(1,1),(2,2),(1,2),(2,1)] : List (Nat × Nat)).Nodup ∧
    ([(1,2),(2,1),(2,2),(1,1)] : List (Nat × Nat)).Nodup := by decide
#print axioms arcAssignments
theorem signParity :
    ∀ x y : Fin 2, (((x.val + 1) % 2 + x.val) % 2 = 1) ∧
      ((2 * y.val) % 2 = 0) := by decide
#print axioms signParity
end R2456
