import Mathlib

/-! A dimension estimate for a quadratic form from the sum of squares
of its entries. There is no positivity assumption on the error. -/

open Filter Module
open scoped Topology InnerProductSpace ComplexConjugate

namespace SpatialRank
noncomputable section

abbrev Vec (ι : Type) := EuclideanSpace ℂ ι

variable {ι : Type} [Fintype ι]

def quad (a : ι → ι → ℂ) (z : Vec ι) : ℝ :=
  (∑ i, ∑ j, conj (z i) * (z j * a i j)).re

def total (a : ι → ι → ℂ) := ∑ i, ∑ j, ‖a i j‖^2

theorem bessel (a : ι → ι → ℂ) {n : ℕ} {v : Fin n → Vec ι}
    (h : Orthonormal ℂ v) :
    ∑ t, (quad a (v t))^2 ≤ total a := by
  let col (j : ι) : Vec ι := WithLp.toLp 2 fun i => a i j
  let y (t : Fin n) : Vec ι := WithLp.toLp 2 fun j => conj ⟪v t,col j⟫_ℂ
  have eq (t) : quad a (v t) = (⟪y t,v t⟫_ℂ).re := by
    rw [quad,Finset.sum_comm]
    simp only [PiLp.inner_apply,y,col,RCLike.inner_apply,
      starRingEnd_apply,star_star,Finset.mul_sum]
    congr 1
    refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
    ring
  calc
    _ ≤ ∑ t, ‖y t‖^2 := by
      apply Finset.sum_le_sum
      intro t _
      rw [eq,← sq_abs]
      apply pow_le_pow_left₀ (abs_nonneg _)
      simpa only [h.norm_eq_one,mul_one] using (Complex.abs_re_le_norm _).trans
        (norm_inner_le_norm (𝕜 := ℂ) (y t) (v t))
    _ = ∑ j, ∑ t, ‖⟪v t,col j⟫_ℂ‖^2 := by
      simp only [EuclideanSpace.norm_sq_eq,y,Complex.norm_conj]
      exact Finset.sum_comm
    _ ≤ ∑ j, ‖col j‖^2 :=
      Finset.sum_le_sum fun j _ => h.sum_inner_products_le (col j)
    _ = total a := by
      simp only [EuclideanSpace.norm_sq_eq,col,total]
      exact Finset.sum_comm

theorem extend {n : ℕ} {v : Fin n → Vec ι} (hv : Orthonormal ℂ v)
    {x : Vec ι} (hx : x ∈ (Submodule.span ℂ (Set.range v))ᗮ) (hu : ‖x‖ = 1) :
    Orthonormal ℂ (Fin.cons x v : Fin (n+1) → Vec ι) := by
  have he (i) : ⟪v i,x⟫_ℂ = 0 :=
    (Submodule.mem_orthogonal _ _).mp hx _ (Submodule.subset_span (Set.mem_range_self i))
  apply orthonormal_iff_ite.mpr
  intro i j
  cases i using Fin.cases <;> cases j using Fin.cases
  · simp [inner_self_eq_norm_sq_to_K,hu]
  · simp [← inner_conj_symm x (v _), he,Ne.symm (Fin.succ_ne_zero _)]
  · simp [he]
  · simp [orthonormal_iff_ite.mp hv]

def Large (ε : ℝ) (V : Submodule ℂ (Vec ι)) :=
  (1 - ε) * Fintype.card ι ≤ (finrank ℂ V : ℝ)

theorem choose_space (P : Vec ι → Prop) {ε : ℝ}
    (hb : ∀ (n : ℕ) (v : Fin n → Vec ι), Orthonormal ℂ v → (∀ t, ¬P (v t)) →
      (n:ℝ) ≤ ε * Fintype.card ι) :
    ∃ V : Submodule ℂ (Vec ι), Large ε V ∧ ∀ x ∈ V, ‖x‖ = 1 → P x := by
  classical
  let Q (n : ℕ) := ∃ v : Fin n → Vec ι, Orthonormal ℂ v ∧ ∀ t, ¬P (v t)
  have hz : Q 0 := ⟨Fin.elim0,orthonormal_iff_ite.mpr (fun i => Fin.elim0 i),fun i => Fin.elim0 i⟩
  let m := Nat.findGreatest Q (finrank ℂ (Vec ι))
  obtain ⟨v,hv,hbad⟩ := show Q m from Nat.findGreatest_spec (Nat.zero_le _) hz
  let U := Submodule.span ℂ (Set.range v)
  refine ⟨Uᗮ,?_,fun x hx hu => ?_⟩
  · have ha := U.finrank_add_finrank_orthogonal
    have hd : finrank ℂ U = m := (finrank_span_eq_card hv.linearIndependent).trans (Fintype.card_fin _)
    rw [hd,finrank_euclideanSpace] at ha
    have he : (m:ℝ) + finrank ℂ Uᗮ = Fintype.card ι := by exact_mod_cast ha
    unfold Large
    linarith only [he,hb m v hv hbad]
  · by_contra h
    have he := extend hv hx hu
    have hle := he.linearIndependent.fintype_card_le_finrank
    rw [Fintype.card_fin] at hle
    apply Nat.findGreatest_is_greatest (Nat.lt_succ_self m) hle
    exact ⟨_,he,by intro i; cases i using Fin.cases <;> simp [h,hbad]⟩

theorem concentrate (a : ι → ι → ℂ) {ε δ : ℝ} (hδ : 0 < δ)
    (ht : total a ≤ ε * Fintype.card ι * δ^2) :
    ∃ V : Submodule ℂ (Vec ι), Large ε V ∧
      ∀ x ∈ V, ‖x‖ = 1 → |quad a x| < δ := by
  apply choose_space
  intro n v hv hb
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos hδ)
  calc
    _ = ∑ _ : Fin n, δ^2 := by simp
    _ ≤ ∑ i, (quad a (v i))^2 := by
      apply Finset.sum_le_sum
      intro i _
      rw [← sq_abs (quad _ _)]
      exact pow_le_pow_left₀ hδ.le (le_of_not_gt (hb i)) _
    _ ≤ _ := (bessel a hv).trans ht

#print axioms bessel
#print axioms extend
#print axioms choose_space
#print axioms concentrate
end
end SpatialRank
