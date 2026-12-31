import Thermal.Minorant

/-! Relative error 1/6 from a rank-one kernel gives a bound on the
full Hilbert–Schmidt square in terms of the true operator norm. -/

namespace GapChain.Thermal
open MeasureTheory Kernel
open scoped InnerProductSpace ComplexConjugate
noncomputable section

variable {X : Type*} [MeasurableSpace X] {μ : Measure X} [IsProbabilityMeasure μ]
  {p : X → ℝ} {k : X × X → ℝ}

theorem kernel_pair (hp : MemLp p 2 μ) (hk : MemLp (fun z => (k z:ℂ)) 2 (μ.prod μ)) :
    (∫ z, k z * (p z.1 * p z.2) ∂μ.prod μ) ≤ ‖operator _ hk‖ * (∫ x, p x ^ 2 ∂μ) := by
  have hq : MemLp (fun x => (p x:ℂ)) 2 μ := hp.ofReal
  let q := hq.toLp _
  have he : ⟪q,operator _ hk q⟫_ℂ = ((∫ z, k z * (p z.1 * p z.2) ∂μ.prod μ : ℝ) : ℂ) := by
    rw [pairing,← integral_complex_ofReal]
    apply integral_congr_ae
    filter_upwards [(measurePreserving_fst (μ := μ) (ν := μ)).quasiMeasurePreserving.ae
      hq.coeFn_toLp,(measurePreserving_snd (μ := μ) (ν := μ)).quasiMeasurePreserving.ae
      hq.coeFn_toLp] with z hx hy
    change q z.1 = (p z.1:ℂ) at hx
    change q z.2 = (p z.2:ℂ) at hy
    simp [hx,hy]
  have hn : ‖q‖ ^ 2 = ∫ x, p x ^ 2 ∂μ := by
    unfold q
    rw [norm_sq_toLp]
    simp
  have hu := (norm_inner_le_norm (𝕜 := ℂ) q (operator _ hk q)).trans
    (mul_le_mul_of_nonneg_left ((operator _ hk).le_opNorm q) (norm_nonneg _))
  rw [he,Complex.norm_real,Real.norm_eq_abs] at hu
  rw [← hn]
  exact ((le_abs_self _).trans hu).trans_eq (by ring)

theorem kernel_square (hp : MemLp p 2 μ) (hk : MemLp (fun z => (k z:ℂ)) 2 (μ.prod μ))
    {c : ℝ} (hc : 0 ≤ c) (h : ∀ u v, |k (u,v) - c * p u * p v| ≤ 1/6 * k (u,v)) :
    35 * ‖hk.toLp _‖^2 ≤ 36 * ‖operator _ hk‖^2 := by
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
  have he (z : X × X) : 35 * ‖(k z:ℂ)‖ ^ 2 ≤
      72*c * (k z * (p z.1 * p z.2)) - 36*c^2 * (p z.1 ^ 2 * p z.2 ^ 2) := by
    rw [Complex.norm_real,Real.norm_eq_abs,sq_abs]
    have hh := pow_le_pow_left₀ (abs_nonneg _) (h z.1 z.2) 2
    rw [sq_abs] at hh
    linarith only [hh]
  have hh := integral_mono (hk.norm.integrable_sq.const_mul 35)
    ((h₁.const_mul (72*c)).sub (h₂.const_mul (36*c^2))) he
  simp only [Pi.sub_apply] at hh
  rw [integral_const_mul,integral_sub (h₁.const_mul _) (h₂.const_mul _),
    integral_const_mul,integral_const_mul,integral_prod_mul (μ := μ) (ν := μ)
      (fun x => p x ^ 2) (fun y => p y ^ 2)] at hh
  rw [norm_sq_toLp]
  have hu := mul_le_mul_of_nonneg_left (kernel_pair hp hk) (by positivity : 0 ≤ 72*c)
  linarith only [hh,hu,sq_nonneg (‖operator _ hk‖ - c * (∫ x, p x ^ 2 ∂μ))]

#print axioms kernel_pair
#print axioms kernel_square
end
end GapChain.Thermal
