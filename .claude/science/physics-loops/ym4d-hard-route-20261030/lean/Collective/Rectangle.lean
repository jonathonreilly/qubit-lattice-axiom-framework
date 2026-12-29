import Mathlib

/-! Ordered parallel transport on a rectangular lattice.
All products are taken in traversal order. -/
open Finset
namespace Collective
noncomputable section
variable {R : Type*} [NormedRing R] [NormOneClass R]

def line (u : ℕ → R) : ℕ → R
  | 0 => 1
  | n+1 => line u n * u n

def face (h v : ℕ → ℕ → R) (i j : ℕ) : ℝ :=
  ‖v i j * h i (j+1) - h i j * v (i+1) j‖

def across (h : ℕ → ℕ → R) (m j : ℕ) : R := line (fun i => h i j) m

theorem lineNorm (u : ℕ → R) (hu : ∀ i, ‖u i‖ ≤ 1) (m : ℕ) :
    ‖line u m‖ ≤ 1 := by
  induction m with
  | zero => simp [line]
  | succ m ih =>
    rw [line]
    exact (norm_mul_le _ _).trans ((mul_le_mul ih (hu m) (norm_nonneg _) zero_le_one).trans
      (by norm_num))

theorem linePin (u : ℕ → R) {η : ℝ} (hu : ∀ i, ‖u i‖ ≤ 1)
    (m : ℕ) (pin : ∀ i < m, ‖u i - 1‖ ≤ η) : ‖line u m - 1‖ ≤ m * η := by
  induction m with
  | zero => simp [line]
  | succ m ih =>
    rw [line, show line u m * u m - 1 = line u m * (u m-1) + (line u m-1) by noncomm_ring]
    have h := (norm_mul_le (line u m) (u m-1)).trans
      (mul_le_mul (lineNorm u hu m) (pin m (by omega)) (norm_nonneg _) zero_le_one)
    refine (norm_add_le _ _).trans ((add_le_add h (ih (fun i hi => pin i (by omega)))).trans ?_)
    push_cast
    linarith

/-- Move a single vertical step past a row of horizontal steps. -/
theorem moveStep (h v : ℕ → ℕ → R) (hh : ∀ i j, ‖h i j‖ ≤ 1) (m j : ℕ) :
    ‖v 0 j * across h m (j+1) - across h m j * v m j‖ ≤
      ∑ i ∈ range m, face h v i j := by
  induction m with
  | zero => simp [across, line]
  | succ m ih =>
    have row (j : ℕ) : across h (m+1) j = across h m j * h m j := by rfl
    rw [row, row, sum_range_succ]
    let A := v 0 j * across h m (j+1) - across h m j * v m j
    let B := v m j * h m (j+1) - h m j * v (m+1) j
    have e : v 0 j * (across h m (j+1) * h m (j+1)) -
        across h m j * h m j * v (m+1) j = A*h m (j+1) + across h m j*B := by
      unfold A B
      noncomm_ring
    rw [e]
    refine (norm_add_le _ _).trans (add_le_add ?_ ?_)
    · exact (norm_mul_le _ _).trans
        ((mul_le_of_le_one_right (norm_nonneg A) (hh m (j+1))).trans ih)
    · exact (norm_mul_le _ _).trans (mul_le_of_le_one_left (norm_nonneg B)
        (lineNorm _ (fun i => hh i j) m))

/-- Compare up then across with across then up over all faces. -/
theorem rectangle (h v : ℕ → ℕ → R)
    (hh : ∀ i j, ‖h i j‖ ≤ 1) (hv : ∀ i j, ‖v i j‖ ≤ 1) (m n : ℕ) :
    ‖line (v 0) n * across h m n - across h m 0 * line (v m) n‖ ≤
      ∑ j ∈ range n, ∑ i ∈ range m, face h v i j := by
  induction n with
  | zero => simp [line]
  | succ n ih =>
    rw [line, show line (v m) (n+1) = line (v m) n * v m n by rfl, sum_range_succ]
    let A := v 0 n * across h m (n+1) - across h m n * v m n
    let B := line (v 0) n * across h m n - across h m 0 * line (v m) n
    have e : line (v 0) n * v 0 n * across h m (n+1) -
        across h m 0 * (line (v m) n * v m n) =
        B * v m n + line (v 0) n * A := by
      unfold A B
      noncomm_ring
    rw [e]
    refine (norm_add_le _ _).trans (add_le_add ?_ ?_)
    · exact (norm_mul_le _ _).trans
        ((mul_le_of_le_one_right (norm_nonneg B) (hv m n)).trans ih)
    · exact (norm_mul_le _ _).trans
        ((mul_le_of_le_one_left (norm_nonneg A) (lineNorm _ (hv 0) n)).trans
          (moveStep h v hh m n))

#print axioms lineNorm
#print axioms linePin
#print axioms moveStep
#print axioms rectangle
end
end Collective
