import Mathlib

/-! Heat score on the round three-sphere. Integrate out azimuth
and write t = r cos θ for the field paired with the spin. -/
open Real MeasureTheory
namespace Collective
noncomputable section

def tilt (r θ : ℝ) := sin θ ^ 2 * exp (r * cos θ)
def score (r θ : ℝ) := r^2 - (r * cos θ)^2 - 3*(r * cos θ)
def flux (r θ : ℝ) := -r * sin θ ^ 3 * exp (r * cos θ)

theorem fluxD (r θ : ℝ) :
    HasDerivAt (flux r) (tilt r θ * score r θ) θ := by
  have d := (((hasDerivAt_sin θ).pow 3).const_mul (-r)).mul
    (((hasDerivAt_cos θ).const_mul r).exp)
  unfold flux tilt score
  convert d using 1 <;> try rfl
  simp only [Pi.pow_apply]
  have h := sin_sq_add_cos_sq θ
  linear_combination -r^2 * sin θ ^ 2 * exp (r * cos θ) * h

theorem fluxSquareD (r θ : ℝ) :
    HasDerivAt (fun x => flux r x * (r^2 - (r*cos x)^2 - r*cos x))
      (tilt r θ * (score r θ ^ 2 - (r^2 + 5*(r*cos θ)^2))) θ := by
  have c := (hasDerivAt_cos θ).const_mul r
  have d := (fluxD r θ).mul (((hasDerivAt_const θ (r^2)).sub (c.pow 2)).sub c)
  convert d using 1 <;> try rfl
  unfold flux tilt score
  simp only [Pi.sub_apply, Pi.pow_apply]
  linear_combination r^2 * sin θ ^ 2 * exp (r*cos θ) * (2*r*cos θ+1) *
    (sin_sq_add_cos_sq θ)

theorem sphereCenter (r : ℝ) :
    (∫ θ in 0..π, tilt r θ * score r θ) = 0 := by
  have c : Continuous (fun θ => tilt r θ * score r θ) := by unfold tilt score; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun x _ => fluxD r x) (c.intervalIntegrable _ _)]
  simp [flux]

theorem sphereMoment (r : ℝ) :
    (∫ θ in 0..π, tilt r θ * score r θ ^ 2) ≤
      6*r^2 * (∫ θ in 0..π, tilt r θ) := by
  have c : Continuous (fun θ => tilt r θ * score r θ ^ 2) := by unfold tilt score; fun_prop
  have d : Continuous (fun θ => tilt r θ * (r^2 + 5*(r*cos θ)^2)) := by unfold tilt; fun_prop
  have e : (∫ θ in 0..π, tilt r θ * (score r θ ^ 2 - (r^2+5*(r*cos θ)^2))) = 0 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
      (fun x _ => fluxSquareD r x) (by
        apply Continuous.intervalIntegrable
        unfold tilt score
        fun_prop)]
    simp [flux]
  simp only [mul_sub] at e
  rw [intervalIntegral.integral_sub (c.intervalIntegrable _ _) (d.intervalIntegrable _ _),
    sub_eq_zero] at e
  rw [e, ← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_mono_on pi_pos.le (d.intervalIntegrable _ _)
    (by apply Continuous.intervalIntegrable; unfold tilt; fun_prop)
  intro θ _
  rw [mul_comm (6*_)]
  apply mul_le_mul_of_nonneg_left _ (by unfold tilt; positivity)
  have h := mul_le_mul_of_nonneg_left (cos_sq_le_one θ) (sq_nonneg r)
  nlinarith

#print axioms fluxD
#print axioms fluxSquareD
#print axioms sphereCenter
#print axioms sphereMoment
end
end Collective
