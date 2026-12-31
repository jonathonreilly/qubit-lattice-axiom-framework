import WilsonSliceWalls

/-!
For a tridiagonal Gram matrix, adding the ordinary and alternating
quadratic forms removes every off-diagonal term.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (β : ℝ)
  (v : ℕ → Obs G N) (n : ℕ)

def alternate := ∑ i ∈ range n, ((-1:ℝ)^i) • v i

theorem signs (band : ∀ i < n, ∀ k, k+1 < i → test (law G N β) (v i) (v k) = 0) :
    energyOf β (alternate v n) + energyOf β (∑ i ∈ range n, v i) =
      2 * ∑ i ∈ range n, energyOf β (v i) := by
  let μ := law G N β
  let u := fun i => ((-1:ℝ)^i) • v i
  have step (i k : ℕ) (hi : i < n) (hk : k < i) :
      test μ (u i) (u k) + test μ (v i) (v k) = 0 := by
    unfold u
    rw [map_smul,symmetry μ _ (v k),map_smul,symmetry μ (v k),smul_eq_mul,smul_eq_mul]
    by_cases adj : i = k+1
    · rw [adj,pow_succ]
      have e : (-1:ℝ)^k * (-1)^k = 1 := by rw [← sq,← pow_mul,mul_comm k,pow_mul]; simp
      linear_combination -test μ (v (k+1)) (v k) * e
    · rw [show test μ (v i) (v k) = 0 from band i hi k (by omega)]
      ring
  change test μ (∑ i ∈ range n, u i) (∑ i ∈ range n, u i) +
    test μ (∑ i ∈ range n, v i) (∑ i ∈ range n, v i) = _
  rw [map_sum,map_sum,← sum_add_distrib,mul_sum]
  apply sum_congr rfl
  intro i hi
  rw [symmetry μ _ (u i),symmetry μ _ (v i),map_sum,map_sum,← sum_add_distrib,
    sum_eq_single_of_mem i hi]
  · change (Wave.square μ).q (((-1:ℝ)^i) • v i) + test μ (v i) (v i) = 2 * test μ (v i) (v i)
    rw [(Wave.square μ).scale,← pow_mul,mul_comm i,pow_mul]
    norm_num
    change test μ (v i) (v i) + _ = _
    ring
  intro k hk hki
  rcases lt_or_gt_of_ne hki with lt|gt
  · exact step i k (mem_range.mp hi) lt
  rw [symmetry μ (u i),symmetry μ (v i)]
  exact step k i (mem_range.mp hk) gt

theorem diagonal (orth : ∀ i < n, ∀ k, k < i → test (law G N β) (v i) (v k) = 0) :
    energyOf β (∑ i ∈ range n, v i) = ∑ i ∈ range n, energyOf β (v i) := by
  let μ := law G N β
  change test μ (∑ i ∈ range n, v i) (∑ i ∈ range n, v i) = _
  rw [map_sum]
  apply sum_congr rfl
  intro i hi
  rw [symmetry,map_sum,sum_eq_single_of_mem i hi]
  · rfl
  intro k hk hki
  rcases lt_or_gt_of_ne hki with lt|gt
  · exact orth i (mem_range.mp hi) k lt
  rw [symmetry]
  exact orth k (mem_range.mp hk) i gt

theorem alt_diagonal (orth : ∀ i < n, ∀ k, k < i → test (law G N β) (v i) (v k) = 0) :
    energyOf β (alternate v n) = ∑ i ∈ range n, energyOf β (v i) := by
  linarith only [signs β v n (fun i hi k hk => orth i hi k (by omega)),diagonal β v n orth]

#print axioms signs
#print axioms diagonal
#print axioms alt_diagonal
end ObliqueWilson.Time.Shift
