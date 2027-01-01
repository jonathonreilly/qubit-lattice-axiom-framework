import Thermal.Square

/-! Keep a variable relative error in the comparison with a rank one kernel. -/

namespace GapChain.Thermal
open MeasureTheory Kernel
open scoped InnerProductSpace ComplexConjugate
noncomputable section

variable {X : Type*} [MeasurableSpace X] {μ : Measure X} [IsProbabilityMeasure μ]
  {p : X → ℝ} {k : X × X → ℝ}

theorem relative_square (hp : MemLp p 2 μ) (hk : MemLp (fun z => (k z:ℂ)) 2 (μ.prod μ))
    {c r : ℝ} (hr₀ : 0 ≤ r) (hr : r ≤ 1/6) (hc : 0 ≤ c) (h : ∀ u v, |k (u,v) - c * p u * p v| ≤ r * k (u,v)) :
    ‖hk.toLp _‖^2 ≤ (1+(36/35)*r^2) * ‖operator _ hk‖^2 := by
  have h₁ : Integrable (fun z : X × X => k z * (p z.1 * p z.2)) (μ.prod μ) := by
    have hq : MemLp (fun x => (p x:ℂ)) 2 μ := hp.ofReal
    let q := hq.toLp _
    have hi := (hk.integrable_mul (outer_memLp q q)).re
    refine hi.congr ?_
    filter_upwards [(measurePreserving_fst (μ := μ) (ν := μ)).quasiMeasurePreserving.ae
      hq.coeFn_toLp,(measurePreserving_snd (μ := μ) (ν := μ)).quasiMeasurePreserving.ae
      hq.coeFn_toLp] with z hx hy
    change q z.1 = (p z.1:ℂ) at hx
    change q z.2 = (p z.2:ℂ) at hy
    change ((k z:ℂ) * (conj (q z.1) * q z.2)).re = _
    simp [hx,hy]
  have h₂ : Integrable (fun z : X × X => p z.1 ^ 2 * p z.2 ^ 2) (μ.prod μ) :=
    hp.integrable_sq.mul_prod hp.integrable_sq
  have he (z : X × X) : (1-r^2) * ‖(k z:ℂ)‖ ^ 2 ≤
      2*c * (k z * (p z.1 * p z.2)) - c^2 * (p z.1 ^ 2 * p z.2 ^ 2) := by
    rw [Complex.norm_real,Real.norm_eq_abs,sq_abs]
    have hh := pow_le_pow_left₀ (abs_nonneg _) (h z.1 z.2) 2
    rw [sq_abs] at hh
    linarith only [hh]
  have hh := integral_mono (hk.norm.integrable_sq.const_mul (1-r^2))
    ((h₁.const_mul (2*c)).sub (h₂.const_mul (c^2))) he
  simp only [Pi.sub_apply] at hh
  rw [integral_const_mul,integral_sub (h₁.const_mul _) (h₂.const_mul _),
    integral_const_mul,integral_const_mul,integral_prod_mul (μ := μ) (ν := μ)
      (fun x => p x ^ 2) (fun y => p y ^ 2)] at hh
  rw [norm_sq_toLp]
  have hu := mul_le_mul_of_nonneg_left (kernel_pair hp hk) (by positivity : 0 ≤ 2*c)
  have hd : (1-r^2) * (∫ z, ‖(k z:ℂ)‖^2 ∂μ.prod μ) ≤ ‖operator _ hk‖^2 := by
    linarith only [hh,hu,sq_nonneg (‖operator _ hk‖ - c * (∫ x, p x ^ 2 ∂μ))]
  have hl : 1 ≤ (1+(36/35)*r^2)*(1-r^2) := by
    have hx := pow_le_pow_left₀ hr₀ hr 2
    nlinarith only [mul_le_mul_of_nonneg_left hx (sq_nonneg r),sq_nonneg r]
  apply le_trans _ (mul_le_mul_of_nonneg_left hd (by positivity : 0 ≤ 1+(36/35)*r^2))
  rw [← mul_assoc]
  exact le_mul_of_one_le_left (integral_nonneg fun _ => sq_nonneg _) hl

#print axioms relative_square
end
end GapChain.Thermal
