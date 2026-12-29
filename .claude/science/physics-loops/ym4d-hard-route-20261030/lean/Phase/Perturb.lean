import Quartic

/-! The perturbation costs arbitrarily little in all components
and exceeds the target by a uniform margin at the chosen time. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily} {q r : ℝ}

theorem small (ha : A.IsCanonical (centredOf S)) (hs : ∀ ξ, HasUniqueVacuum (A.comp ξ))
    {C : SystemsWithFiveBounds.LimitConstants}
    (hx : ∀ ξ, SystemsWithFiveBounds.InverseSquareClustering C (A.comp ξ))
    {δ : ℝ} (hd : 0 < δ) {Z : PositiveSpan} (hz : ∀ ξ, δ ≤ defect (A.comp ξ) r Z 0)
    {ε : ℝ} (he : 0 < ε) :
    ∃ (Y : PositiveSpan) (d : ℝ), 0 < d ∧ Weighted A Y ε ∧
      ∀ ξ, d ≤ defect (A.comp ξ) r Y 0 := by
  obtain ⟨M,hm,hM⟩ := bounded ha hs hx Z
  let B := M + 1
  have hb : 0 < B := add_pos_of_nonneg_of_pos hm zero_lt_one
  let c := ε / B
  have hc : 0 < c := div_pos he hb
  let Y := (c:ℂ) • Z
  have sc (ξ k) : sizeAt (A.comp ξ) Y k = c * sizeAt (A.comp ξ) Z k := by
    obtain ⟨_,hr,_⟩ := hs ξ
    simp only [Y,size_eq hr,pulse,map_smul,norm_smul,Complex.norm_real,Real.norm_eq_abs,
      abs_of_pos hc]
  have so (ξ k) : obs (A.comp ξ) Y k = c^2 * obs (A.comp ξ) Z k := by
    rw [← square (hs ξ),← square (hs ξ),sc,mul_pow]
  refine ⟨Y,c^2 * δ,mul_pos (pow_pos hc _) hd,?_,fun ξ => ?_⟩
  · intro ξ k
    rw [sc,mul_left_comm]
    have hu : ((k:ℝ)+1)^2 * sizeAt (A.comp ξ) Z k ≤ B := (hM ξ k).trans
      (le_add_of_nonneg_right zero_le_one)
    exact (mul_le_mul_of_nonneg_left hu hc.le).trans_eq (div_mul_cancel₀ ε hb.ne')
  · have hl := mul_le_mul_of_nonneg_left (hz ξ) (sq_nonneg c)
    unfold defect at hl ⊢
    rw [so,so]
    linarith only [hl]

theorem perturb (h : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Best A q)
    (hr : 0 < r) (hu : r < q) (X : PositiveSpan) {ε B : ℝ} (he : 0 < ε) (hb : 0 < B) :
    ∃ (W : PositiveSpan) (k : ℕ), Weighted A W ε ∧
      ∀ ξ, 2 * Real.sqrt (B * r^k) < sizeAt (A.comp ξ) (X+W) k := by
  have hs := Excitation.unique h A ha
  obtain ⟨_,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  obtain ⟨Z,δ,hδ,hZ⟩ := below h ha hq hr hu
  obtain ⟨Y,d,hd,hy,hY⟩ := small ha hs (fun ξ => (hp A ha ξ).clustering) hδ hZ he
  obtain ⟨k,hk⟩ := exists_nat_gt (r * (5 * B) / d)
  have hp' : 0 < B * r^k := mul_pos hb (pow_pos hr _)
  obtain ⟨W,hW,hk'⟩ := join hs (fun ξ => (hp A ha ξ).clustering) X Y k hp'
  refine ⟨W,k,fun ξ j => by rw [hW]; exact hy ξ j,fun ξ => ?_⟩
  have hl := (grow (hs ξ) hr (hY ξ) ((div_lt_iff₀ hd).mp hk)).trans (hk' ξ)
  apply lt_of_pow_lt_pow_left₀ 2 (show 0 ≤ sizeAt (A.comp ξ) (X+W) k from Real.sqrt_nonneg _)
  rw [mul_pow,Real.sq_sqrt hp'.le,square (hs ξ)]
  linarith only [hl]

#print axioms small
#print axioms perturb
end
end Phase
