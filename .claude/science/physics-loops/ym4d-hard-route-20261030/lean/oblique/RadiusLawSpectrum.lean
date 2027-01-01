import RadiusLawProfile

/-! Separate the possible atom at base zero before passing to finite energies. Base one, which corresponds to zero energy, is retained. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

open Real

def energy (x : Base) := -log x.val
def kept := {x : Base | 0 < x.val}

theorem nn (x : Base) : 0 ≤ energy x :=
  neg_nonneg.mpr (log_nonpos x.property.1 x.property.2)

theorem measurable_energy : Measurable energy := measurable_subtype_coe.log.neg

variable (μ : Weights)

def mass := (μ : Measure Base).restrict kept

instance : IsFiniteMeasure (mass μ) := by unfold mass; infer_instance

theorem finite (t : ℝ) (p : 0 < t) :
    Integrable (fun x => exp (-t * energy x)) (mass μ) := by
  refine Integrable.of_bound (measurable_const.mul measurable_energy).exp.aestronglyMeasurable
    1 (Eventually.of_forall fun x => ?_)
  rw [Real.norm_of_nonneg (exp_pos _).le,exp_le_one_iff]
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr p.le) (nn x)

theorem first_finite (t : ℝ) (p : 0 < t) :
    Integrable (fun x => energy x * exp (-t * energy x)) (mass μ) := by
  refine Integrable.of_bound (measurable_energy.mul
    (measurable_const.mul measurable_energy).exp).aestronglyMeasurable
    (1/t) (Eventually.of_forall fun x => ?_)
  rw [Real.norm_of_nonneg (mul_nonneg (nn x) (exp_pos _).le),neg_mul,exp_neg,
    ← div_eq_mul_inv,div_le_div_iff₀ (exp_pos _) p,one_mul,mul_comm (energy x)]
  exact le_trans (by linarith : t * energy x ≤ t * energy x+1) (add_one_le_exp _)

def source : CurlRay.Spectrum Base where
  μ := mass μ
  E := energy
  positive := nn
  finite := finite μ
  first := first_finite μ

theorem heat {t : ℝ} (p : 0 < t) :
    CurlRay.heat (source μ) (log t) = ∫ x : Base, x.val ^ t ∂(μ : Measure Base) := by
  rw [CurlRay.heat,exp_log p]
  change (∫ x in kept, exp (-t * energy x) ∂(μ : Measure Base)) = _
  have h : MeasurableSet kept := measurableSet_lt measurable_const measurable_subtype_coe
  rw [← integral_indicator h]
  apply integral_congr_ae
  refine Eventually.of_forall fun x => ?_
  dsimp only
  rcases x.property.1.eq_or_lt with b|b
  · rw [Set.indicator_of_notMem (show x ∉ kept from fun e => (ne_of_lt e) b),
      ← b,Real.zero_rpow p.ne']
  rw [Set.indicator_of_mem (show x ∈ kept from b),energy,neg_mul_neg,Real.rpow_def_of_pos b,
    mul_comm t]

#print axioms nn
#print axioms measurable_energy
#print axioms finite
#print axioms first_finite
#print axioms heat
end ObliqueWilson.Time.Staple.Radius.Channel.Law
