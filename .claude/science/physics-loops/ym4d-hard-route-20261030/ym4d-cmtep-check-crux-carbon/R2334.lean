/- Independent finite arithmetic for FINISH row 2334. The general statements
   and the observation-law proofs are in library/cmtep-check-crux-carbon.md. -/
namespace Row2334

/-- Directly enumerate the residues killed by doubling on each axis. -/
def killedByTwo (n : Nat) : List Nat :=
  (List.range n).filter fun m => (2 * m) % n == 0

def nonidentityTwoTorsion (n₁ n₂ n₃ : Nat) : Nat :=
  ((killedByTwo n₁).length * (killedByTwo n₂).length * (killedByTwo n₃).length) - 1

theorem four_shapes :
    [nonidentityTwoTorsion 4 4 4, nonidentityTwoTorsion 8 4 4,
     nonidentityTwoTorsion 8 8 4, nonidentityTwoTorsion 8 8 8] = [7, 7, 7, 7] := by
  decide
#print axioms four_shapes

/-- For D=12, J=5, index 3 on a doubled axis lies only in the physical window. -/
theorem elongated_window :
    ¬ (3 * 5 < 12) ∧ 3 * 5 < 24 ∧ 24 / Nat.gcd 3 24 = 8 ∧ 5 < 8 := by
  decide
#print axioms elongated_window

/-- Count the real band by residues on the full cycle: each conjugate pair
    has two real coordinates, the endpoint at D only one. -/
def bandCount (D : Nat) : Nat :=
  ((List.range (2 * D)).filter fun m => D ≤ 2 * min m (2 * D - m)).length

theorem band_counts :
    ∀ n : Fin 40, bandCount (n.val + 2) =
      (n.val + 2) + (if (n.val + 2) % 2 = 0 then 1 else 0) := by
  decide
#print axioms band_counts

theorem budgets :
    (2 * (8 + 4 + 2 + 1) * 2 * 4096 = 15 * 16384) ∧
    ((15 * 25 + 649) * 100 = 102400) ∧
    ((15 * 25 + 1673) * 100 = 204800) ∧
    (8192 * 25 = 204800) ∧ (3 + 1 = 16384 / 4096) := by
  decide
#print axioms budgets

/-- Clear the positive denominators in the Q=512 check at six doublings. -/
theorem purity_bridge_arithmetic :
    20 * 2 ^ 36 * 7 ^ 64 ≤ 511 * 3 * 1050 * 10 ^ 64 ∧
    512 * 64 = 2 ^ 15 ∧ 7400 * 625 ≥ 457 * 9989 := by
  decide
#print axioms purity_bridge_arithmetic

end Row2334
