import RadiusLawWhole

/-! Transfer positive integrals through a nonnegative finite density. No bound on its total mass is imposed. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Real

def weight (μ : Measure Base) (f : Base → ℝ) := μ.withDensity fun x => ENNReal.ofReal (f x)

variable (μ : Measure Base) {f : Base → ℝ} (a : Measurable f) (b : ∀ x, 0 ≤ f x)
include a b

theorem weighted (g : Base → ℝ) :
    (∫ x, g x ∂weight μ f) = ∫ x, f x * g x ∂μ := by
  rw [weight,integral_withDensity_eq_integral_toReal_smul a.ennreal_ofReal
    (Eventually.of_forall fun _ => ENNReal.ofReal_lt_top)]
  exact integral_congr_ae (Eventually.of_forall fun x => by
    simp only [ENNReal.toReal_ofReal (b x),smul_eq_mul])

theorem integrable (g : Base → ℝ) :
    Integrable g (weight μ f) ↔ Integrable (fun x => f x*g x) μ := by
  rw [weight,integrable_withDensity_iff_integrable_smul' a.ennreal_ofReal
    (Eventually.of_forall fun _ => ENNReal.ofReal_lt_top)]
  simp only [ENNReal.toReal_ofReal (b _),smul_eq_mul]

omit a in
theorem probability (h : Integrable f μ) (e : (∫ x, f x ∂μ) = 1) :
    IsProbabilityMeasure (weight μ f) := by
  rw [isProbabilityMeasure_iff,weight,withDensity_apply _ MeasurableSet.univ,
    Measure.restrict_univ,← ofReal_integral_eq_lintegral_ofReal h
      (Eventually.of_forall b),e,ENNReal.ofReal_one]

#print axioms weighted
#print axioms integrable
#print axioms probability
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
