import RadiusOriginWeight

/-! Two overlapping probability laws related by a scalar multiple and a time translation have a specified density relative to one another. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Real
variable {μ ν : Weights} {C b : ℝ} (q : 0 < C) (p : 0 < b)

def test (C b : ℝ) (x : Base) := C * kernel b x

theorem measurable_test (C b : ℝ) : Measurable (test C b) :=
  measurable_const.mul (kernel b).continuous.measurable

theorem test_nn (q : 0 < C) (p : 0 < b) (x : Base) : 0 ≤ test C b x := by
  rw [test,kernel_at p.le]
  exact mul_nonneg q.le (rpow_nonneg x.property.1 _)

theorem test_integral (C b : ℝ) (ν : Weights) :
    (∫ x, test C b x ∂(ν : Measure Base)) = C * moments ν b := integral_const_mul _ _

variable (e : ∀ t, 0 ≤ t → moments μ t = C * moments ν (b+t))
include q p e

theorem density : (μ : Measure Base) = weight (ν : Measure Base) (test C b) := by
  have one : (∫ x, test C b x ∂(ν : Measure Base)) = 1 := by
    rw [test_integral,← add_zero b,← e 0 le_rfl]
    simp [moments,kernel_at (le_refl (0:ℝ))]
  have pr := probability (ν : Measure Base) (test_nn q p)
    (((kernel b).integrable _).const_mul C) one
  let η : Weights := ⟨_,pr⟩
  suffices μ = η by rw [this]; rfl
  apply by_integer
  intro n _
  rw [e _ (Nat.cast_nonneg n)]
  change C * moments ν (b+n) = ∫ x, kernel n x ∂weight (ν : Measure Base) (test C b)
  rw [weighted _ (measurable_test _ _) (test_nn q p),moments,← integral_const_mul]
  apply integral_congr_ae
  refine Eventually.of_forall fun x => ?_
  simp only [test,kernel_at p.le,kernel_at (Nat.cast_nonneg n),
    kernel_at (add_nonneg p.le (Nat.cast_nonneg n)),
    rpow_add_of_nonneg x.property.1 p.le (Nat.cast_nonneg n),mul_assoc]

#print axioms measurable_test
#print axioms test_nn
#print axioms test_integral
#print axioms density
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
