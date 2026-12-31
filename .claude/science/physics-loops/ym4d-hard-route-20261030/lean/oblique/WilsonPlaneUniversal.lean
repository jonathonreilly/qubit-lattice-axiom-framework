import WilsonPlaneCoefficients

/-! The approximation is uniform simultaneously over SU(2) and
a compact parameter space. The shifts do not depend on the parameter. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

variable {P : Type} [TopologicalSpace P] [CompactSpace P] [T2Space P]

theorem universal (β : ℝ) (bp : 0 < β) (f : C(P × SU,ℝ)) {ε : ℝ} (ep : 0 < ε) :
    ∃ (ι : Type) (_ : Fintype ι) (r : ι → SU) (c : ι → C(P,ℝ)),
      ∀ p t, |f (p,t) - ∑ i, c i p * shifted β (r i) t| ≤ ε := by
  let g : C(P × SU,ℝ) := ⟨fun z => f z * Real.exp (β * τ z.2),
    f.continuous.mul (Real.continuous_exp.comp
      (continuous_const.mul (ct.comp continuous_snd)))⟩
  obtain ⟨ι,a,v,c,h⟩ := fit_kernel β bp g (mul_pos ep (Real.exp_pos (-β)))
  refine ⟨ι,a,fun i => (v i)⁻¹,c,fun p t => ?_⟩
  have b : Real.exp (-β) ≤ Real.exp (β*τ t) := by
    apply Real.exp_monotone
    have d : -1 ≤ τ t := (abs_le.mp (su_bound 2 (by decide) t)).1
    linarith only [mul_le_mul_of_nonneg_left d bp.le]
  have e : (∑ i, c i p * shifted β (v i)⁻¹ t) =
      (∑ i, c i p * kernel β (v i) t) / Real.exp (β*τ t) := by
    simp only [shifted,mul_sub,Real.exp_sub,kernel,inner,sum_div,mul_div_assoc]
  rw [e]
  nth_rw 1 [← mul_div_cancel_right₀ (f (p,t)) (Real.exp_pos (β*τ t)).ne']
  rw [← sub_div,abs_div,abs_of_pos (Real.exp_pos _),div_le_iff₀ (Real.exp_pos _)]
  exact (h p t).trans (mul_le_mul_of_nonneg_left b ep.le)

#print axioms universal
end ObliqueWilson.Time.TraceApprox
