import Mathlib

open MeasureTheory Real
namespace Collective
noncomputable section

/-- Pass a two-configuration comparison to averages against different
measures. Both integrals can include any common weight on their own side. -/
theorem pairAverage {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ : Measure X) (ν : Measure Y) {a b : X → ℝ} {c d : Y → ℝ} {C : ℝ}
    (ia : Integrable a μ) (ib : Integrable b μ)
    (ic : Integrable c ν) (id : Integrable d ν)
    (h : ∀ x y, a x * c y ≤ C * b x * d y) :
    (∫ x, a x ∂μ) * (∫ y, c y ∂ν) ≤ C * (∫ x, b x ∂μ) * (∫ y, d y ∂ν) := by
  have bound (x : X) : a x * (∫ y, c y ∂ν) ≤ C * b x * (∫ y, d y ∂ν) := by
    rw [← integral_const_mul, ← integral_const_mul]
    exact integral_mono (ic.const_mul _) (id.const_mul _) (h x)
  have e := integral_mono (ia.mul_const (∫ y, c y ∂ν))
    ((ib.const_mul C).mul_const (∫ y, d y ∂ν)) bound
  rw [integral_mul_const, integral_mul_const, integral_const_mul] at e
  exact e

/-- Probability bound for a local replacement. μ is the original
reference probability. ν is the reference conditioned to the refill cap.
Its normalizing price enters through 'cap'. -/
theorem localTail {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ : Measure X) (ν : Measure Y) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    {a : X → ℝ} {r : Y → ℝ} {β δ price Z : ℝ}
    (ha : Integrable a μ) (hr : Integrable (fun y => exp (-(β/2) * r y)) ν)
    (hβ : 0 ≤ β)
    (prices : ∀ x y, a x = 0 ∨
      ∃ D : ℝ, a x = exp (-(β/2) * D) ∧ r y + δ ≤ D)
    (cap : (∫ y, exp (-(β/2) * r y) ∂ν) ≤ price * Z) :
    (∫ x, a x ∂μ) ≤ exp (-(β/2)*δ) * price * Z := by
  have e : ∀ x y, a x * 1 ≤ exp (-(β/2)*δ) * 1 * exp (-(β/2) * r y) := by
    intro x y
    rcases prices x y with h | ⟨D,h,b⟩
    · rw [h, zero_mul]
      positivity
    · rw [h, mul_one, mul_one, ← exp_add, exp_le_exp]
      nlinarith
  have h := pairAverage μ ν ha (integrable_const 1) (integrable_const 1) hr e
  simp only [integral_const, probReal_univ, one_smul, mul_one] at h
  rw [mul_assoc]
  exact h.trans (mul_le_mul_of_nonneg_left cap (exp_pos _).le)

/-- Relative four-end error. This convention needs nonnegative entries. -/
def Cross {X Y : Type*} (K : X → Y → ℝ) (ε : ℝ) : Prop :=
  ∀ x u y v, K x y * K u v ≤ (1+ε) * K x v * K u y

theorem Cross.swap {X Y : Type*} {K : X → Y → ℝ} {ε : ℝ} (h : Cross K ε) :
    Cross (fun y x => K x y) ε := by
  intro y v x u
  simpa only [mul_assoc, mul_comm, mul_left_comm] using h x u y v

/-- Average rows, allowing a different measure at each new row. -/
theorem Cross.rows {X Y Z : Type*} [MeasurableSpace X]
    {K : X → Y → ℝ} {ε : ℝ} (h : Cross K ε)
    (μ : Z → Measure X) (hint : ∀ z y, Integrable (fun x => K x y) (μ z)) :
    Cross (fun z y => ∫ x, K x y ∂μ z) ε := by
  intro z w y v
  exact pairAverage (μ z) (μ w) (hint z y) (hint z v) (hint w v) (hint w y)
    (fun x u => h x u y v)

/-- Restore the paths removed at both cuts. The estimate of their
weight must hold separately for every pair of outer endpoints. -/
theorem Cross.restore {X Y : Type*} {K L : X → Y → ℝ} {ε p : ℝ}
    (h : Cross L ε) (he : 0 ≤ ε) (hp : p < 1)
    (pos : ∀ x y, 0 ≤ K x y)
    (cut : ∀ x y, (1-p)*K x y ≤ L x y ∧ L x y ≤ K x y) :
    Cross K ((1+ε)/(1-p)^2-1) := by
  intro x u y v
  have b : 0 < 1-p := by linarith
  have l (i j) := (mul_nonneg b.le (pos i j)).trans (cut i j).1
  have lo := mul_le_mul (cut x y).1 (cut u v).1 (mul_nonneg b.le (pos u v)) (l x y)
  have hi := mul_le_mul_of_nonneg_left
    (mul_le_mul (cut x v).2 (cut u y).2 (l u y) (pos x v))
    (by linarith : 0 ≤ 1+ε)
  rw [show 1+((1+ε)/(1-p)^2-1) = (1+ε)/(1-p)^2 by ring,
    div_mul_eq_mul_div, div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
  linarith only [lo, h x u y v, hi]

#print axioms pairAverage
#print axioms localTail
#print axioms Cross.rows
#print axioms Cross.swap
#print axioms Cross.restore
end
end Collective
