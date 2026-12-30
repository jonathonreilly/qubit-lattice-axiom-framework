import Cubes

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {I J K L : Type} [Fintype I] [Fintype J] [Fintype K] [Fintype L]

/-- Coefficients in a fine box obtained by convolving with a fixed stencil. -/
def plant [DecidableEq K] (f : J → I → K) (z : Vec I) : Vec J →ₗ[ℂ] Vec K where
  toFun w := WithLp.toLp 2 fun k => ∑ j, ∑ i, if f j i = k then w j * z i else 0
  map_add' := by
    intro u v
    ext k
    simp only [PiLp.add_apply,add_mul,← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => by split <;> simp
  map_smul' := by
    intro c v
    ext k
    simp only [PiLp.smul_apply,RingHom.id_apply,smul_eq_mul,mul_assoc,
      Finset.mul_sum,mul_ite,mul_zero]

omit [Fintype K] in
theorem plant_at [DecidableEq K] (f : J → I → K) (z : Vec I) (w : Vec J) (k : K) :
    plant f z w k = ∑ j, ∑ i, if f j i = k then w j * z i else 0 := rfl

theorem plant_sum [DecidableEq K] (f : J → I → K) (z : Vec I) (w : Vec J)
    {E : Type*} [AddCommMonoid E] [Module ℂ E] (p : K → E) :
    ∑ k, (plant f z w k : ℂ) • p k = ∑ j, (w j : ℂ) • ∑ i, (z i : ℂ) • p (f j i) := by
  simp only [plant_at,Finset.sum_smul]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Finset.sum_comm,Finset.smul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [ite_smul,mul_smul]

theorem extreme {z : Vec I} (hz : z ≠ 0) {s : I → Site} (hs : Function.Injective s) :
    ∃ i, z i ≠ 0 ∧ ∀ j, z j ≠ 0 → j ≠ i → toLex (s j) < toLex (s i) := by
  classical
  let S := Finset.univ.filter (fun i => z i ≠ 0)
  have hn : S.Nonempty := by
    by_contra h
    apply hz
    ext i
    by_contra h'
    exact h ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_univ _,h'⟩⟩
  obtain ⟨i,hi,h⟩ := Finset.exists_max_image S (fun j => toLex (s j)) hn
  refine ⟨i,(Finset.mem_filter.mp hi).2,fun j hj he => ?_⟩
  exact lt_of_le_of_ne (h j (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hj⟩))
    (fun hh => he (hs (toLex.injective hh)))

omit [Fintype K] in
theorem no_cancellation [DecidableEq K] {s : I → Site} {t : J → Site}
    (hs : Function.Injective s) (ht : Function.Injective t)
    {p : K → Site} {f : J → I → K} (hf : ∀ j i, p (f j i) = t j + s i)
    {z : Vec I} (hz : z ≠ 0) : Function.Injective (plant f z) := by
  classical
  have main (w : Vec J) (hw : w ≠ 0) : plant f z w ≠ 0 := by
    obtain ⟨i,hi,h₁⟩ := extreme hz hs
    obtain ⟨j,hj,h₂⟩ := extreme hw ht
    intro bad
    have he := plant_at f z w (f j i)
    rw [bad,PiLp.zero_apply,Finset.sum_eq_single j,Finset.sum_eq_single i,if_pos rfl] at he
    · exact mul_ne_zero hj hi he.symm
    · intro b _ hb
      by_cases h : f j b = f j i
      · have hh := congrArg p h
        rw [hf,hf] at hh
        exact (hb (hs (add_left_cancel hh))).elim
      exact if_neg h
    · simp
    · intro a _ ha
      refine Finset.sum_eq_zero fun b _ => ?_
      split
      next h =>
        by_cases hw' : w a = 0
        · rw [hw',zero_mul]
        by_cases hz' : z b = 0
        · rw [hz',mul_zero]
        have hle : toLex (s b) ≤ toLex (s i) :=
          if hb : b = i then by rw [hb] else (h₁ b hz' hb).le
        have hlt : toLex (t a + s b) < toLex (t j + s i) :=
          add_lt_add_of_lt_of_le (h₂ a hw' ha) hle
        rw [← hf,← hf,h] at hlt
        exact (lt_irrefl _ hlt).elim
      next => rfl
    · simp
  intro u v h
  exact sub_eq_zero.mp (by
    by_contra hh
    exact main _ hh (by rw [map_sub,h,sub_self]))

/-- A linear combination of the translated stencil matches a unit slow vector. -/
theorem collision (P : Vec J →ₗ[ℂ] Vec K) (Q : Vec L →ₗ[ℂ] Vec K)
    (hP : Function.Injective P) {V : Submodule ℂ (Vec L)} (hV : Large (1/2) V)
    (hc : 2 * Fintype.card K < 2 * Fintype.card J + Fintype.card L) :
    ∃ (w : Vec J) (v : Vec L), v ∈ V ∧ ‖v‖ = 1 ∧ P w = Q v := by
  let B : Vec J × V →ₗ[ℂ] Vec K := P.coprod (Q.comp V.subtype)
  have hn : ¬Function.Injective B := by
    intro h
    have hd := LinearMap.finrank_le_finrank_of_injective h
    rw [finrank_prod,finrank_euclideanSpace,finrank_euclideanSpace] at hd
    have hd' : (Fintype.card J : ℝ) + finrank ℂ V ≤ Fintype.card K := by exact_mod_cast hd
    have hc' : 2 * (Fintype.card K : ℝ) < 2 * Fintype.card J + Fintype.card L := by
      exact_mod_cast hc
    unfold Large at hV
    linarith only [hd',hc',hV]
  have hm : ∃ x, B x = 0 ∧ x ≠ 0 := by
    by_contra! h
    exact hn (fun x y he => sub_eq_zero.mp (h (x-y) (by rw [map_sub,he,sub_self])))
  obtain ⟨⟨w,v⟩,he,hne⟩ := hm
  change P w + Q v.val = 0 at he
  have hv : v.val ≠ 0 := by
    intro h
    rw [h,map_zero,add_zero] at he
    exact hne (Prod.ext (hP (he.trans (map_zero P).symm)) (Subtype.ext h))
  let c : ℂ := (‖v.val‖ : ℂ)⁻¹
  refine ⟨c • (-w),c • v.val,V.smul_mem c v.property,?_,?_⟩
  · exact norm_smul_inv_norm (𝕜 := ℂ) hv
  · rw [map_smul,map_smul,map_neg,eq_neg_of_add_eq_zero_left he,neg_neg]

#print axioms plant_at
#print axioms plant_sum
#print axioms extreme
#print axioms no_cancellation
#print axioms collision
end
end Paired
