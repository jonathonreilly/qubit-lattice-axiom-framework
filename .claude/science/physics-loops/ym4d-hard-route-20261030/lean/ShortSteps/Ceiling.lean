import GapChain.Stage0

namespace GapChain.ShortSteps
open Filter
open scoped InnerProductSpace NNReal Topology
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem
noncomputable section

/-- A sequence of unbounded contraction rates on the same reconstruction
would annihilate the orthogonal complement at times tending to zero. -/
theorem ceiling {σ : TupleFunctional}
    (hrank : ∀ hp : IsPosSemidef (reflectionForm σ), 2 ≤ Module.rank ℂ (PhysicalSpace σ hp))
    {c : ℝ} (hc : 0 < c) :
    ∃ D : ℕ, 0 < D ∧ ¬ HasMassGap σ (D*c) := by
  by_contra! h
  obtain ⟨hp,hr,_⟩ := h 1 (by decide)
  let Ω := vacuum σ hp
  have hu : ‖Ω‖ = 1 := hr.1.2.1
  have hone : Module.rank ℂ (PhysicalSpace σ hp) = 1 := by
    apply rank_eq_one_iff.mpr
    refine ⟨Ω, by rw [← norm_pos_iff, hu]; norm_num, fun x => ?_⟩
    let y := x - ⟪Ω,x⟫_ℂ • Ω
    have hy : ⟪Ω,y⟫_ℂ = 0 := by
      simp [y,inner_sub_right,inner_smul_right,inner_self_eq_norm_sq_to_K,hu]
    let t (n : ℕ) := ((n:ℝ≥0))⁻¹
    have ht : Tendsto t atTop (𝓝 0) := by
      apply NNReal.tendsto_coe.mp
      simp only [t,NNReal.coe_inv,NNReal.coe_natCast,NNReal.coe_zero]
      exact tendsto_natCast_atTop_atTop.inv_tendsto_atTop
    have hcont : Continuous (fun s => timeShift σ hp s y) := hr.2.1.2.2.1 y
    have hzero : timeShift σ hp 0 y = y := by
      rw [hr.2.1.2.2.2.1.map_zero, one_apply_eq_self]
    have hle : ‖timeShift σ hp 0 y‖ ≤ Real.exp (-c) * ‖y‖ := by
      apply le_of_tendsto (hcont.norm.continuousAt.tendsto.comp ht)
      filter_upwards [eventually_ge_atTop 1] with n hn
      obtain ⟨_,_,hg⟩ := h n hn
      have eq : -(↑n*c)*((t n : ℝ≥0) : ℝ) = -c := by
        simp only [t,NNReal.coe_inv,NNReal.coe_natCast]
        field_simp [show (n : ℝ) ≠ 0 by exact_mod_cast (by omega : n ≠ 0)]
      exact (hg y hy (t n)).trans_eq (by rw [eq])
    rw [hzero] at hle
    refine ⟨⟪Ω,x⟫_ℂ,(sub_eq_zero.mp (show y = 0 from ?_)).symm⟩
    by_contra hn
    have he : Real.exp (-c) < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr hc)
    exact hle.not_gt (by simpa using mul_lt_mul_of_pos_right he (norm_pos_iff.mpr hn))
  have ht := hrank hp
  rw [hone] at ht
  exact Cardinal.one_lt_two.not_ge ht

#print axioms ceiling
end
end GapChain.ShortSteps
