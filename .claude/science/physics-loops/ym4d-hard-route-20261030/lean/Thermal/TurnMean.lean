import Thermal.Cylinder

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

theorem mean_mid {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [MeasurableSpace X] [OpensMeasurableSpace X] {μ : Measure X} [IsProbabilityMeasure μ]
    {f l r : X → ℝ} {c : ℝ} (hf : Continuous f) (hl : Continuous l) (hr : Continuous r)
    (hp : ∀ x, 0 < l x) (h : ∀ x, f x ^ 2 ≤ c * l x * r x) :
    (∫ x, f x ∂μ)^2 ≤ c * (∫ x, l x ∂μ) * (∫ x, r x ∂μ) := by
  let L := ∫ x, l x ∂μ
  let F := ∫ x, f x ∂μ
  have hi := hl.integrable_of_hasCompactSupport (μ := μ) (HasCompactSupport.of_compactSpace _)
  have hh : 0 < ∫ x, l x ∂μ := by
    rw [integral_pos_iff_support_of_nonneg (fun x => (hp x).le) hi,
      show Function.support l = Set.univ from Set.eq_univ_iff_forall.mpr (fun x => (hp x).ne')]
    simp
  have h₁ (x) : 2*F*L*f x ≤ c*L^2*r x + F^2*l x := by
    apply le_of_mul_le_mul_left _ (hp x)
    linarith only [mul_le_mul_of_nonneg_left (h x) (sq_nonneg L),
      sq_nonneg (L*f x - F*l x)]
  have hj := (hr.integrable_of_hasCompactSupport (μ := μ) (HasCompactSupport.of_compactSpace _)).const_mul
    (c*L^2)
  have hk := integral_mono ((hf.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)).const_mul (2*F*L)) (hj.add (hi.const_mul (F^2))) h₁
  simp only [Pi.add_apply] at hk
  rw [integral_add hj (hi.const_mul (F^2)),integral_const_mul,integral_const_mul,integral_const_mul] at hk
  apply le_of_mul_le_mul_left _ hh
  unfold L F at hk
  linarith only [hk]

#print axioms mean_mid
end
end GapChain.Thermal
