import Mathlib

/-! Common high-score point for two SU(2) one-link conditional laws.
We work on the real unit sphere in four dimensions. -/
open Module Submodule
open scoped RealInnerProductSpace
namespace Separation
noncomputable section
abbrev Four := EuclideanSpace ℝ (Fin 4)

theorem fourth (h a b : Four) :
    ∃ y : Four, ‖y‖ = 1 ∧ ⟪h,y⟫ = 0 ∧ ⟪a,y⟫ = 0 ∧ ⟪b,y⟫ = 0 := by
  classical
  let K := Submodule.span ℝ ({h,a,b} : Set Four)
  have small : finrank ℝ K ≤ 3 := by
    apply (finrank_span_le_card _).trans
    simp only [Set.toFinset_insert, Set.toFinset_singleton]
    exact (Finset.card_insert_le _ _).trans (by
      have t := Finset.card_insert_le a {b}
      simp only [Finset.card_singleton] at t
      omega)
  have full := K.finrank_add_finrank_orthogonal
  rw [finrank_euclideanSpace, Fintype.card_fin] at full
  have ne : Kᗮ ≠ ⊥ := fun e => by
    have hz := Submodule.finrank_eq_zero.mpr e
    omega
  obtain ⟨y,hy,ny⟩ := Submodule.exists_mem_ne_zero_of_ne_bot ne
  have orth (x : Four) (hx : x ∈ ({h,a,b} : Set Four)) : ⟪x,‖y‖⁻¹ • y⟫ = 0 := by
    rw [real_inner_smul_right, Submodule.inner_right_of_mem_orthogonal (subset_span hx) hy, mul_zero]
  exact ⟨‖y‖⁻¹ • y, by simp [norm_smul, ny],orth h (by simp),orth a (by simp),orth b (by simp)⟩

def price (x : ℝ) : ℝ := if x ≤ 2 then 2 - x^2/4 else 2/x

theorem price_le (x : ℝ) : price x ≤ 2 := by
  unfold price
  split_ifs with h
  · nlinarith
  · exact (div_le_iff₀ (by linarith : 0 < x)).mpr (by linarith)

theorem loss (h w : Four) (hw : ‖w‖ ≤ 2) :
    ‖h+w‖ - ⟪h+w,(max 2 ‖h‖)⁻¹ • h⟫ ≤ price ‖h‖ := by
  have eq := norm_sub_sq_real (h+w) h
  rw [add_sub_cancel_left] at eq
  have w2 : ‖w‖^2 ≤ 4 := by nlinarith [norm_nonneg w]
  rw [real_inner_smul_right, price]
  split_ifs with h2
  · rw [max_eq_left h2]
    nlinarith [sq_nonneg (‖h+w‖-2)]
  · have hp : 0 < ‖h‖ := by linarith
    rw [max_eq_right (le_of_not_ge h2)]
    field_simp
    nlinarith [sq_nonneg (‖h+w‖-‖h‖)]

theorem common (h u v : Four) (hu : ‖u‖ ≤ 2) (hv : ‖v‖ ≤ 2) :
    ∃ x : Four, ‖x‖ = 1 ∧
      ‖h+u‖ - ⟪h+u,x⟫ ≤ price ‖h‖ ∧ ‖h+v‖ - ⟪h+v,x⟫ ≤ price ‖h‖ := by
  obtain ⟨y,hy,oh,ou,ov⟩ := fourth h (h+u) (h+v)
  let a := (max 2 ‖h‖)⁻¹ • h
  have hp : (0:ℝ) < max 2 ‖h‖ := lt_max_of_lt_left (by norm_num)
  have ha : ‖a‖ ≤ 1 := by
    unfold a
    rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hp),
      ← div_eq_inv_mul]
    exact (div_le_one hp).mpr (le_max_right _ _)
  let c := Real.sqrt (1 - ‖a‖^2)
  have hc : c^2 = 1 - ‖a‖^2 := Real.sq_sqrt (by nlinarith [norm_nonneg a])
  refine ⟨a + c • y, ?_, ?_, ?_⟩
  · have o : ⟪a,y⟫ = 0 := by unfold a; rw [real_inner_smul_left, oh, mul_zero]
    have e : ‖a + c • y‖^2 = 1 := by
      rw [norm_add_sq_real, real_inner_smul_right, o, norm_smul c y, hy, Real.norm_eq_abs,
        mul_one, sq_abs, hc]
      ring
    nlinarith [norm_nonneg (a + c • y)]
  · rw [inner_add_right, real_inner_smul_right _ y c, ou, mul_zero, add_zero]
    exact loss h u hu
  · rw [inner_add_right, real_inner_smul_right _ y c, ov, mul_zero, add_zero]
    exact loss h v hv

#print axioms common
#print axioms price_le
end
end Separation
