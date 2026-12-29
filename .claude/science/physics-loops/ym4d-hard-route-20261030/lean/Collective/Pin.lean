import Rectangle

/-! Three sides pinned, all parallel transports controlled. -/
open Finset
namespace Collective
noncomputable section
variable {R : Type*} [NormedRing R] [NormOneClass R]

theorem threeSides (h v : ℕ → ℕ → R)
    (hh : ∀ i j, ‖h i j‖ ≤ 1) (hv : ∀ i j, ‖v i j‖ ≤ 1)
    (m n : ℕ) (η : ℝ)
    (left : ∀ j < n, ‖v 0 j - 1‖ ≤ η)
    (right : ∀ j < n, ‖v m j - 1‖ ≤ η)
    (bottom : ∀ i < m, ‖h i 0 - 1‖ ≤ η) :
    ‖across h m n - 1‖ ≤ (m+2*n:ℝ)*η +
      ∑ j ∈ range n, ∑ i ∈ range m, face h v i j := by
  let L := line (v 0) n
  let U := line (v m) n
  let H := across h m n
  let B := across h m 0
  have l : ‖L-1‖ ≤ n*η := linePin _ (hv 0) _ left
  have r : ‖U-1‖ ≤ n*η := linePin _ (hv m) _ right
  have b : ‖B-1‖ ≤ m*η := linePin _ (fun i => hh i 0) _ bottom
  have a : ‖(1-L)*H‖ ≤ n*η := by
    refine (norm_mul_le _ _).trans ?_
    rw [norm_sub_rev]
    exact (mul_le_of_le_one_right (norm_nonneg _)
      (lineNorm _ (fun i => hh i n) m)).trans l
  have c : ‖(B-1)*U‖ ≤ m*η :=
    (norm_mul_le _ _).trans ((mul_le_of_le_one_right (norm_nonneg _)
      (lineNorm _ (hv m) n)).trans b)
  have e : H-1 = ((1-L)*H + (L*H-B*U)) + ((B-1)*U + (U-1)) := by noncomm_ring
  change ‖H-1‖ ≤ _
  rw [e]
  refine (norm_add_le _ _).trans (le_trans (add_le_add (norm_add_le _ _) (norm_add_le _ _)) ?_)
  have t : ‖L*H-B*U‖ ≤ ∑ j ∈ range n, ∑ i ∈ range m, face h v i j :=
    rectangle h v hh hv m n
  linarith only [a, t, c, r]

theorem planeCost (h v : ℕ → ℕ → R)
    (hh : ∀ i j, ‖h i j‖ ≤ 1) (hv : ∀ i j, ‖v i j‖ ≤ 1)
    (m n : ℕ) {η : ℝ} (he : 0 ≤ η)
    (left : ∀ j < n, ‖v 0 j - 1‖ ≤ η)
    (right : ∀ j < n, ‖v m j - 1‖ ≤ η)
    (bottom : ∀ i < m, ‖h i 0 - 1‖ ≤ η) :
    (∑ j ∈ range n, ‖across h m j - 1‖^2) ≤
      2*n*((m+2*n:ℝ)^2*η^2 +
        (m:ℝ)*n*∑ j ∈ range n, ∑ i ∈ range m, (face h v i j)^2) := by
  let P := fun j => ∑ i ∈ range m, face h v i j
  let Z := (m+2*n:ℝ)*η
  have cost : (∑ j ∈ range n, P j)^2 ≤
      (m:ℝ)*n*∑ j ∈ range n, ∑ i ∈ range m, (face h v i j)^2 := by
    have z : (∑ j ∈ range n, P j)^2 ≤
        ((range n).card : ℝ) * ∑ j ∈ range n, (P j)^2 := sq_sum_le_card_mul_sum_sq
    have row (j : ℕ) : (P j)^2 ≤
        ((range m).card : ℝ) * ∑ i ∈ range m, (face h v i j)^2 :=
      sq_sum_le_card_mul_sum_sq
    have b := sum_le_sum (s := range n) fun j _ => row j
    rw [card_range, ← mul_sum] at b
    rw [card_range] at z
    exact z.trans ((mul_le_mul_of_nonneg_left b (Nat.cast_nonneg n)).trans_eq (by ring))
  have all (j : ℕ) (hj : j ∈ range n) : ‖across h m j - 1‖ ≤ Z + ∑ k ∈ range n, P k := by
    have t := mem_range.mp hj
    refine (threeSides h v hh hv m j η (fun k hk => left k (by omega))
      (fun k hk => right k (by omega)) bottom).trans (add_le_add ?_ ?_)
    · have le : (j:ℝ) ≤ n := by exact_mod_cast t.le
      exact mul_le_mul_of_nonneg_right (by linarith) he
    · exact sum_le_sum_of_subset_of_nonneg (range_mono t.le)
        (fun _ _ _ => sum_nonneg fun _ _ => norm_nonneg _)
  have b := sum_le_sum (s := range n) fun j hj =>
    pow_le_pow_left₀ (norm_nonneg _) (all j hj) 2
  rw [sum_const, card_range, nsmul_eq_mul] at b
  refine b.trans ?_
  rw [mul_assoc, mul_left_comm 2 (n:ℝ)]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg n)
  dsimp [Z]
  linarith only [cost, sq_nonneg ((m+2*n:ℝ)*η-∑ j ∈ range n, P j)]

#print axioms threeSides
#print axioms planeCost
end
end Collective
