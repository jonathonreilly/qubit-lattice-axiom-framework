import Fourier

/-! A continuous lower density at just the selected frequency suffices.
There is no inversion or summability assumption. -/

open Filter Topology MeasureTheory Set
namespace Separation
noncomputable section

theorem window_small {P : ℝ → Prop} (h : ∀ᶠ x in 𝓝 (0:ℝ), P x) :
    ∀ᶠ n in atTop, ∀ x ∈ window n, P x := by
  obtain ⟨ε,he,hm⟩ := Metric.eventually_nhds_iff.mp h
  obtain ⟨k,hk⟩ := exists_nat_gt (1/ε)
  filter_upwards [eventually_ge_atTop k, eventually_gt_atTop 0] with n hn nn
  intro x hx
  apply hm
  rw [Real.dist_eq, sub_zero]
  have a := (div_lt_iff₀ he).mp (hk.trans_le (by exact_mod_cast hn : (k:ℝ) ≤ n))
  exact lt_of_le_of_lt (abs_le.mpr hx) ((div_lt_iff₀ (by positivity : 0 < 2*(n:ℝ))).mpr
    (by linarith))

theorem window_const (b : ℝ) {n : ℕ} (hn : 0 < n) :
    (∫ _ in window n, b) * (n:ℝ) = b := by
  have h : 0 ≤ 1/(2*(n:ℝ)) - -(1/(2*(n:ℝ))) := by rw [sub_neg_eq_add]; positivity
  rw [setIntegral_const, smul_eq_mul, window, Measure.real, Real.volume_Icc,
    ENNReal.toReal_ofReal h]
  field_simp
  ring

variable (ν : Measure ℝ) [IsFiniteMeasure ν]

/-- The measure need only dominate a continuous contribution near zero.
The hypothesis can be verified on the shrinking intervals alone. -/
theorem local_lower {f : ℕ → ℝ} {g : ℝ → ℝ} {a D : ℝ}
    (s : Samples ν f a) (hl : Tendsto (axial f) atTop (𝓝 D))
    (hc : ContinuousAt g 0)
    (hm : ∀ᶠ n in atTop, IntegrableOn g (window n) ∧
      (∫ x in window n, g x) ≤ ν.real (window n)) :
    g 0 ≤ D := by
  by_contra! h
  obtain ⟨b,db,bg⟩ := exists_between h
  apply db.not_ge
  apply density_le ν s hl
  have low : ∀ᶠ x in 𝓝 (0:ℝ), b < g x := (tendsto_order.1 hc).1 b bg
  filter_upwards [window_small low, hm, eventually_gt_atTop 0] with n hn hμ nn
  have hf : volume (window n) < ⊤ := isCompact_Icc.measure_lt_top
  have a : (∫ _ in window n, b) ≤ ∫ x in window n, g x := by
    refine integral_mono_ae (integrableOn_const hf.ne) hμ.1 ?_
    filter_upwards [ae_restrict_mem (μ := volume)
      (show MeasurableSet (window n) from measurableSet_Icc)] with x hx
    exact (hn x hx).le
  exact (window_const b nn).symm.trans_le
    (mul_le_mul_of_nonneg_right (a.trans hμ.2) (Nat.cast_nonneg _))

#print axioms local_lower
end
end Separation
