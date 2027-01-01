import RadiusLawSpectrum

/-! A sparse exponential bound excludes any lower energies under the constructed finite-energy law, including zero. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Real
variable (μ : Weights) (m : ℝ)

def low (x : Base) := max (m-energy x) 0

theorem low_integrable : Integrable (low m) (mass μ) := by
  refine Integrable.of_bound ((measurable_const.sub measurable_energy).max
    measurable_const).aestronglyMeasurable (max m 0) (Eventually.of_forall fun x => ?_)
  rw [low,Real.norm_of_nonneg (le_max_right _ _)]
  exact max_le_max (sub_le_self _ (nn x)) le_rfl

theorem price (t : ℝ) (p : 0 < t) :
    t * (∫ x, low m x ∂mass μ) ≤ exp (t*m) * CurlRay.heat (source μ) (log t) := by
  rw [CurlRay.heat,exp_log p,← integral_const_mul,← integral_const_mul]
  apply integral_mono ((low_integrable μ m).const_mul _) ((finite μ t p).const_mul _)
  intro x
  change t * low m x ≤ exp (t*m) * exp (-t * energy x)
  rw [low,mul_max_of_nonneg _ _ p.le,mul_zero,← exp_add,neg_mul,← sub_eq_add_neg,← mul_sub]
  exact max_le (by linarith only [add_one_le_exp (t * (m-energy x))]) (exp_pos _).le

theorem lower {C : ℝ} (h : ∃ᶠ t in atTop,
    exp (t*m) * CurlRay.heat (source μ) (log t) ≤ C) :
    ∀ᵐ x ∂mass μ, m ≤ energy x := by
  let a := ∫ x, low m x ∂mass μ
  have nonneg : 0 ≤ᵐ[mass μ] low m := Eventually.of_forall fun _ => le_max_right _ _
  have z : a = 0 := by
    apply le_antisymm _ (integral_nonneg_of_ae nonneg)
    by_contra! b
    obtain ⟨t,e,p,k⟩ := (h.and_eventually
      ((eventually_gt_atTop 0).and (eventually_gt_atTop (C/a)))).exists
    exact ((div_lt_iff₀ b).mp k).not_ge ((price μ m t p).trans e)
  have eq := (integral_eq_zero_iff_of_nonneg_ae nonneg (low_integrable μ m)).mp z
  filter_upwards [eq] with x b
  exact sub_nonpos.mp ((le_max_left (m-energy x) 0).trans b.le)

theorem upper (e : ∀ᵐ x ∂mass μ, m ≤ energy x) {t : ℝ} (p : 0 < t) :
    exp (t*m) * CurlRay.heat (source μ) (log t) ≤ ∫ _x, (1:ℝ) ∂mass μ := by
  rw [CurlRay.heat,exp_log p,← integral_const_mul]
  apply integral_mono_ae ((finite μ t p).const_mul _) (integrable_const _)
  filter_upwards [e] with x a
  rw [← exp_add,exp_le_one_iff,neg_mul,← sub_eq_add_neg,← mul_sub]
  exact mul_nonpos_of_nonneg_of_nonpos p.le (sub_nonpos.mpr a)

#print axioms low_integrable
#print axioms price
#print axioms lower
#print axioms upper
end ObliqueWilson.Time.Staple.Radius.Channel.Law
