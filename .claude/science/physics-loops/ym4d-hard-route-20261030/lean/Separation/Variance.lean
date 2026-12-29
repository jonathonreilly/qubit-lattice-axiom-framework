import Mathlib

/-! From any overlap lower bound to a variance comparison, by a
two-point estimate followed by averaging. -/
open MeasureTheory
namespace Separation
noncomputable section

variable {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]

def errorTerm (p f : X → ℝ) (c : ℝ) (x : X) := p x * (f x - c)^2

theorem pairRisk (σ : Measure X) {p q f : X → ℝ} {a b δ : ℝ}
    (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hi : Integrable (fun x => min (p x) (q x)) σ)
    (ha : Integrable (errorTerm p f a) σ) (hb : Integrable (errorTerm q f b) σ)
    (ho : δ ≤ ∫ x, min (p x) (q x) ∂σ) :
    δ * (a-b)^2 ≤ 2 * ((∫ x, errorTerm p f a x ∂σ) +
      ∫ x, errorTerm q f b x ∂σ) := by
  calc
    _ ≤ (∫ x, min (p x) (q x) ∂σ) * (a-b)^2 := mul_le_mul_of_nonneg_right ho (sq_nonneg _)
    _ = ∫ x, min (p x) (q x) * (a-b)^2 ∂σ := (integral_mul_const _ _).symm
    _ ≤ ∫ x, 2 * (errorTerm p f a x + errorTerm q f b x) ∂σ := by
      refine integral_mono (hi.mul_const _) ((ha.add hb).const_mul _) fun x => ?_
      let w := min (p x) (q x)
      have nw : 0 ≤ w := le_min (hp x) (hq x)
      have u := mul_le_mul_of_nonneg_right (show w ≤ p x from min_le_left _ _) (sq_nonneg (f x-a))
      have v := mul_le_mul_of_nonneg_right (show w ≤ q x from min_le_right _ _) (sq_nonneg (f x-b))
      change w * (a-b)^2 ≤ 2 * (p x * (f x-a)^2 + q x * (f x-b)^2)
      linarith [mul_nonneg nw (sq_nonneg (2*f x-a-b))]
    _ = _ := by rw [integral_const_mul, integral_add ha hb]

/-- q is the conditional mean after centering by its global mean.
d is the conditional variance. The target in parentheses is the
variance before revealing the observations. -/
theorem averageRisk (ν : Measure Y) [IsProbabilityMeasure ν]
    {q d : Y → ℝ} {δ : ℝ}
    (iq : Integrable q ν) (isq : Integrable (fun y => (q y)^2) ν)
    (id : Integrable d ν) (hq : (∫ y, q y ∂ν) = 0)
    (pair : ∀ y z, δ * (q y - q z)^2 ≤ 2 * (d y + d z)) :
    δ * ((∫ y, d y ∂ν) + ∫ y, (q y)^2 ∂ν) ≤ (2+δ) * ∫ y, d y ∂ν := by
  let Q := ∫ y, (q y)^2 ∂ν
  let D := ∫ y, d y ∂ν
  have one (z : Y) : δ * (Q + (q z)^2) ≤ 2 * (D + d z) := by
    have h : (∫ y, δ * ((q y)^2 - q y * (2*q z) + (q z)^2) ∂ν) ≤
        (∫ y, 2 * (d y + d z) ∂ν) := by
      refine integral_mono (((isq.sub (iq.mul_const _)).add (integrable_const _)).const_mul _)
        ((id.add (integrable_const _)).const_mul _) fun y => ?_
      rw [show (q y)^2 - q y * (2*q z) + (q z)^2 = (q y-q z)^2 by ring]
      exact pair y z
    have int : Integrable (fun y => (q y)^2 - q y * (2*q z)) ν :=
      isq.sub (iq.mul_const _)
    rw [integral_const_mul, integral_add int (integrable_const _),
      integral_sub isq (iq.mul_const _), integral_mul_const, hq,
      integral_const_mul, integral_add id (integrable_const _)] at h
    simpa [Q,D] using h
  have h : (∫ z, δ * (Q + (q z)^2) ∂ν) ≤ (∫ z, 2 * (D + d z) ∂ν) :=
    integral_mono (((integrable_const Q).add isq).const_mul _)
      (((integrable_const D).add id).const_mul _) one
  rw [integral_const_mul, integral_add (integrable_const _) isq, integral_const_mul,
    integral_add (integrable_const _) id] at h
  simp [Q,D] at h
  linarith

#print axioms pairRisk
#print axioms averageRisk
end
end Separation
