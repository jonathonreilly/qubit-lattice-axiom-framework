import PrepareSelection

/-! Realize the scalar limits by one bounded operator. The norm
bound survives because both inputs to the scalar test were free. -/
noncomputable section
open Filter Topology InnerProductSpace
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {M : ℝ}

theorem weak_complete {f : ℕ → H} (b : ∀ n, ‖f n‖ ≤ M)
    (h : ∀ x, CauchySeq (fun n => ⟪x,f n⟫_ℂ)) :
    ∃ y, WeakLimit f y := by
  have e (x y : H) : star ⟪x,y⟫_ℂ = ⟪y,x⟫_ℂ := inner_conj_symm _ _
  have t (x : H) : ∃ z : ℂ, Tendsto (fun n => ⟪f n,x⟫_ℂ) atTop (𝓝 z) := by
    obtain ⟨z,q⟩ := cauchySeq_tendsto_of_complete (h x)
    exact ⟨star z,by simpa only [Function.comp_def,e] using
      (continuous_star.tendsto _).comp q⟩
  choose g hg using t
  let L : H →L[ℂ] ℂ := LinearMap.mkContinuous
    (⟨⟨g,by
      intro x y
      apply tendsto_nhds_unique (hg (x+y))
      simpa only [inner_add_right] using (hg x).add (hg y)⟩,by
      intro c x
      apply tendsto_nhds_unique (hg (c • x))
      simpa only [inner_smul_right,RingHom.id_apply,smul_eq_mul] using
        (hg x).const_mul c⟩ : H →ₗ[ℂ] ℂ)
    M (fun x => le_of_tendsto (hg x).norm (.of_forall fun n =>
      (norm_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_right (b n) (norm_nonneg _))))
  refine ⟨(toDual ℂ H).symm L,fun x => ?_⟩
  rw [← e _ x,toDual_symm_apply,show L x = g x from rfl]
  simpa only [Function.comp_def,e] using
    (continuous_star.tendsto _).comp (hg x)

omit [CompleteSpace H] in
theorem weak_unique {f : ℕ → H} {x y : H} (a : WeakLimit f x) (b : WeakLimit f y) :
    x = y := ext_inner_left ℂ fun v => tendsto_nhds_unique (a v) (b v)

omit [CompleteSpace H] in
theorem weak_bound {f : ℕ → H} {y : H} (a : WeakLimit f y) (b : ∀ n, ‖f n‖ ≤ M) :
    ‖y‖ ≤ M := by
  by_cases z : y = 0
  · exact (by rw [z,norm_zero]; exact (norm_nonneg _).trans (b 0))
  have h : ‖⟪y,y⟫_ℂ‖ ≤ ‖y‖ * M := le_of_tendsto (a y).norm
    (.of_forall fun n => (norm_inner_le_norm _ _).trans
      (mul_le_mul_of_nonneg_left (b n) (norm_nonneg _)))
  rw [inner_self_eq_norm_sq_to_K,norm_pow,RCLike.norm_ofReal,abs_of_nonneg (norm_nonneg _),sq] at h
  exact le_of_mul_le_mul_left h (norm_pos_iff.mpr z)

theorem matrix_complete {A : ℕ → Op H} (b : ∀ n, ‖A n‖ ≤ M)
    (h : ∀ x y, CauchySeq (fun n => ⟪x,A n y⟫_ℂ)) :
    ∃ B, MatrixLimit A B := by
  have q (y : H) (n : ℕ) : ‖A n y‖ ≤ M * ‖y‖ :=
    ((A n).le_opNorm y).trans (mul_le_mul_of_nonneg_right (b n) (norm_nonneg _))
  choose B t using fun y => weak_complete (q y) (fun x => h x y)
  let L : Op H := LinearMap.mkContinuous
    (⟨⟨B,by
      intro x y
      apply weak_unique (t (x+y))
      intro z
      simpa only [map_add,inner_add_right] using (t x z).add (t y z)⟩,by
      intro c x
      apply weak_unique (t (c • x))
      intro y
      simpa only [map_smul,inner_smul_right,RingHom.id_apply] using (t x y).const_mul c⟩
        : H →ₗ[ℂ] H) M (fun x => weak_bound (t x) (q x))
  exact ⟨L,t⟩

#print axioms weak_complete
#print axioms weak_bound
#print axioms matrix_complete
end StressCharge.Preparation
