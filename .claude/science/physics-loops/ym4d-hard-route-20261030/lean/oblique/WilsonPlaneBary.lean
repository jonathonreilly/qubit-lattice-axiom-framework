import WilsonPlaneLifts

/-! Compactly supported test functions see a fixed finite set
of lifted plaquettes. At fixed spacing its size is independent
of the period and of any multiple visits to one torus face. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

variable (L K : ℕ) [NeZero L]

theorem pitch (v : Cell) (i : Fin 4) :
    (v.1 i:ℝ) ≤ bary L K v i * L^K ∧ bary L K v i * L^K ≤ (v.1 i:ℝ)+1 := by
  have : 0 < L := NeZero.pos L
  unfold bary
  rw [div_mul_cancel₀ _ (by positivity)]
  split_ifs <;> constructor <;> linarith

def inside (n : ℕ) (v : Cell) := ∀ i, -(n:ℤ) ≤ v.1 i ∧ v.1 i ≤ n

theorem box_bound (f : Point → ℝ) (hf : HasCompactSupport f) :
    ∀ᶠ n : ℕ in atTop, ∀ v : Cell, f (bary L K v) ≠ 0 → inside n v := by
  obtain ⟨C,h⟩ := hf.isCompact.isBounded.exists_norm_le
  obtain ⟨j,u⟩ := exists_nat_gt (C*(L:ℝ)^K+1)
  filter_upwards [eventually_ge_atTop j] with n a
  have k : C*(L:ℝ)^K+1 ≤ n := u.le.trans (by exact_mod_cast a)
  intro v hv i
  have d := (norm_le_pi_norm (bary L K v) i).trans (h _ (subset_tsupport f hv))
  rw [Real.norm_eq_abs,abs_le] at d
  have q := pow_nonneg (Nat.cast_nonneg (α:=ℝ) L) K
  obtain ⟨x,y⟩ := pitch L K v i
  constructor
  · exact_mod_cast (show -(n:ℝ) ≤ (v.1 i:ℝ) by
      linarith only [k,y,mul_le_mul_of_nonneg_right d.1 q])
  exact_mod_cast (show (v.1 i:ℝ) ≤ (n:ℝ) by
    linarith only [k,x,mul_le_mul_of_nonneg_right d.2 q])

def cubes (n : ℕ) : Finset Cell :=
  (Icc (fun _ : Fin 4 => -(n:ℤ)) (fun _ => (n:ℤ))) ×ˢ univ

theorem mem_cubes {n : ℕ} {v : Cell} : v ∈ cubes n ↔ inside n v := by
  simp only [cubes,mem_product,mem_Icc,mem_univ,and_true,Pi.le_def,inside,forall_and]

#print axioms pitch
#print axioms box_bound
#print axioms mem_cubes
end ObliqueWilson.Time.Smeared
