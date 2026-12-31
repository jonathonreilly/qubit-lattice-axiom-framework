import Thermal.SeparateTop

/-! Pointwise comparison with a positive rank-one kernel. Subtract
a multiple of it on the subspace annihilated by that kernel, bounding
the remainder relative to the original operator on absolute values. -/

namespace GapChain.Thermal
open MeasureTheory Kernel Filter
open scoped InnerProductSpace
noncomputable section

variable {X : Type*} [MeasurableSpace X] {μ : Measure X}

theorem row_subtract {p k : X → ℝ} (hp : MemLp p 2 μ) (hk : MemLp k 2 μ)
    {c θ : ℝ} (h : ∀ y, |k y - c * p y| ≤ θ * k y)
    (f : Space μ) (hz : (∫ y, (p y:ℂ) * f y ∂μ) = 0) :
    ‖∫ y, (k y:ℂ) * f y ∂μ‖ ≤ θ * ∫ y, k y * ‖f y‖ ∂μ := by
  have h₁ : Integrable (fun y => (k y:ℂ) * f y) μ :=
    hk.ofReal.integrable_mul (Lp.memLp f)
  have h₂ : Integrable (fun y => (p y:ℂ) * f y) μ :=
    hp.ofReal.integrable_mul (Lp.memLp f)
  have h₃ : Integrable (fun y => k y * ‖f y‖) μ :=
    hk.integrable_mul (Lp.memLp f).norm
  have he : (∫ y, (k y:ℂ) * f y - c * ((p y:ℂ) * f y) ∂μ) =
      ∫ y, (k y:ℂ) * f y ∂μ := by
    rw [integral_sub h₁ (h₂.const_mul _),integral_const_mul,hz,mul_zero,sub_zero]
  rw [← he,← integral_const_mul]
  apply norm_integral_le_of_norm_le (h₃.const_mul θ)
  filter_upwards with y
  rw [← mul_assoc,← sub_mul,norm_mul,← Complex.ofReal_mul,← Complex.ofReal_sub,
    Complex.norm_real,Real.norm_eq_abs,← mul_assoc]
  exact mul_le_mul_of_nonneg_right (h y) (norm_nonneg _)

theorem abs_space (f : Space μ) :
    ∃ g : Space μ, (⇑g =ᵐ[μ] fun y => (‖f y‖:ℂ)) ∧ ‖g‖ = ‖f‖ := by
  have hg : MemLp (fun y => (‖f y‖:ℂ)) 2 μ := (Lp.memLp f).norm.ofReal
  refine ⟨hg.toLp _,hg.coeFn_toLp,?_⟩
  apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
  rw [norm_sq_toLp,norm_sq]
  simp

theorem hyperplane [IsProbabilityMeasure μ] {p : X → ℝ} {k : X × X → ℝ}
    (hp : MemLp p 2 μ) (hk : MemLp (fun z => (k z:ℂ)) 2 (μ.prod μ))
    (hn : ∀ z, 0 ≤ k z) {c θ : ℝ} (hθ : 0 ≤ θ)
    (h : ∀ x y, |k (x,y) - c * p x * p y| ≤ θ * k (x,y))
    (T : Space μ →L[ℂ] Space μ)
    (ha : ∀ f, ⇑(T f) =ᵐ[μ] fun x => ∫ y, (k (x,y):ℂ) * f y ∂μ) :
    ∃ Q : Space μ, ∀ f, ⟪Q,f⟫_ℂ = 0 → ‖T f‖ ≤ θ * ‖T‖ * ‖f‖ := by
  have hq : MemLp (fun y => (p y:ℂ)) 2 μ := hp.ofReal
  refine ⟨hq.toLp _,fun f hf => ?_⟩
  have hz : (∫ y, (p y:ℂ) * f y ∂μ) = 0 := by
    rw [L2.inner_def] at hf
    refine Eq.trans (integral_congr_ae ?_) hf
    filter_upwards [hq.coeFn_toLp] with y hy
    simp [hy,mul_comm]
  obtain ⟨g,hg,hgf⟩ := abs_space f
  have hu : ‖T f‖ ≤ ‖(θ:ℂ) • T g‖ := by
    apply Lp.norm_le_norm_of_ae_le
    filter_upwards [ha f,ha g,sections hk,Lp.coeFn_smul (θ:ℂ) (T g)] with x hx hy hr hs
    have hk' : MemLp (fun y => k (x,y)) 2 μ := by
      have he' : (fun y => k (x,y)) = (fun y => ‖(k (x,y):ℂ)‖) := by
        funext y
        rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (hn _)]
      rw [he']
      exact hr.norm
    have he : T g x = ((∫ y, k (x,y) * ‖f y‖ ∂μ : ℝ) : ℂ) := by
      rw [hy,← integral_complex_ofReal]
      apply integral_congr_ae
      filter_upwards [hg] with y he'
      simp [he']
    rw [hs,Pi.smul_apply,norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hθ,
      hx,he,Complex.norm_real,Real.norm_eq_abs]
    exact (row_subtract hp hk' (h x) f hz).trans
      (mul_le_mul_of_nonneg_left (le_abs_self _) hθ)
  rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hθ] at hu
  rw [mul_assoc,← hgf]
  exact hu.trans (mul_le_mul_of_nonneg_left (T.le_opNorm _) hθ)

#print axioms row_subtract
#print axioms abs_space
#print axioms hyperplane
end
end GapChain.Thermal
