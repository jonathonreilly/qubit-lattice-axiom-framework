import RadiusOriginDensity

/-! Remove the time-one heat factor. An earlier law makes the resulting integral finite even before time one. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin

open Real
variable {μ ν : Weights} {C b : ℝ} (q : 0 < C) (p : 0 < b)

def original (μ : Weights) := weight (μ : Measure Base) (fun x => exp (energy x))

def signal (μ : Weights) (t : ℝ) := ∫ x, exp (-t*energy x) ∂original μ

theorem undo {t : ℝ} (p : 0 < b) (a : 0 < b+t-1) (C : ℝ) :
    (fun x => test C b x * (exp (energy x) * exp (-t*energy x))) =
    (fun x => C * kernel (b+t-1) x) := by
  funext x
  rw [test,kernel_at p.le,kernel_at a.le]
  rcases x.property.1.eq_or_lt with d|d
  · rw [← d,zero_rpow p.ne',zero_rpow a.ne',mul_zero,zero_mul]
  rw [energy,rpow_def_of_pos d,rpow_def_of_pos d,mul_assoc C,← exp_add,← exp_add]
  congr 2
  ring

variable (e : ∀ t, 0 ≤ t → moments μ t = C * moments ν (b+t))
include q p e

variable {t : ℝ} (a : 0 < b+t-1)
include a

theorem finite_at : Integrable (fun x => exp (-t*energy x)) (original μ) := by
  rw [original,integrable _ measurable_energy.exp (fun x => (exp_pos _).le),density q p e,
    integrable _ (measurable_test _ _) (test_nn q p),undo p a]
  exact ((kernel _).integrable _).const_mul _

theorem earlier : signal μ t = C * moments ν (b+t-1) := by
  rw [signal,original,weighted _ measurable_energy.exp (fun x => (exp_pos _).le),
    density q p e,weighted _ (measurable_test _ _) (test_nn q p),undo p a]
  exact integral_const_mul _ _

#print axioms undo
#print axioms finite_at
#print axioms earlier
end ObliqueWilson.Time.Staple.Radius.Channel.Law.Origin
