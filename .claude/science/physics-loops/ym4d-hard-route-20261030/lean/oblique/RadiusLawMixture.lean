import RadiusLawHull

/-! Weak compactness and convexity of the set of mixtures of powers on the closed unit interval. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

abbrev Base := Set.Icc (0:ℝ) 1
abbrev Weights := ProbabilityMeasure Base

def kernel (t : ℝ) : BoundedContinuousFunction Base ℝ :=
  if h : 0 ≤ t then BoundedContinuousFunction.mkOfCompact
    ⟨fun x => (x.val : ℝ)^t,continuous_subtype_val.rpow_const (fun _ => Or.inr h)⟩
  else 0

theorem kernel_at {t : ℝ} (h : 0 ≤ t) (x : Base) : kernel t x = x.val ^ t := by
  rw [kernel,dif_pos h]
  rfl

def moments (μ : Weights) (t : ℝ) : ℝ := ∫ x, kernel t x ∂(μ : Measure Base)

theorem closed_moments : IsClosed (Set.range moments) := by
  have c : Continuous moments := continuous_pi fun t =>
    ProbabilityMeasure.continuous_integral_boundedContinuousFunction (kernel t)
  exact (isCompact_range c).isClosed

theorem convex_moments : Convex ℝ (Set.range moments) := by
  rintro _ ⟨μ,rfl⟩ _ ⟨ν,rfl⟩ a b p q r
  let σ := ENNReal.ofReal a • (μ : Measure Base) + ENNReal.ofReal b • (ν : Measure Base)
  have u : IsProbabilityMeasure σ := by
    rw [isProbabilityMeasure_iff]
    simp only [σ,Measure.add_apply,Measure.smul_apply,smul_eq_mul,measure_univ,mul_one,
      ← ENNReal.ofReal_add p q,r,ENNReal.ofReal_one]
  refine ⟨⟨σ,u⟩,?_⟩
  funext t
  change (∫ x, kernel t x ∂σ) = a * moments μ t + b * moments ν t
  unfold σ moments
  rw [integral_add_measure (((kernel t).integrable _).smul_measure ENNReal.ofReal_ne_top)
    (((kernel t).integrable _).smul_measure ENNReal.ofReal_ne_top),integral_smul_measure,
    integral_smul_measure,ENNReal.toReal_ofReal p,ENNReal.toReal_ofReal q,smul_eq_mul,smul_eq_mul]

#print axioms kernel_at
#print axioms closed_moments
#print axioms convex_moments
end ObliqueWilson.Time.Staple.Radius.Channel.Law
