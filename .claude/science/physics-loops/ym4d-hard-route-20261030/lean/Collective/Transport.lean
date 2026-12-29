import Wall

/-! Conditional quantile transport on a rectangular domain.
The positivity and inversion of the diagonal derivatives and
the change of variables must be supplied by the application. -/
open Finset Real MeasureTheory
namespace Collective
noncomputable section

theorem inverseLoss {a b : ℝ} (ha : 0 < a) (inv : a*b = 1) :
    (1-b) - (a-1) ≤ 0 := by
  apply le_of_mul_le_mul_left _ ha
  nlinarith [sq_nonneg (a-1)]

/-- w scales the displacement and the forcing in the same way. -/
theorem weightedPair {I : Type*} [Fintype I] (w v f : I → ℝ)
    {D L : ℝ} (hd : 0 ≤ D) (hl : 0 ≤ L)
    (disp : ∑ i, (w i*v i)^2 = D^2) (force : ∑ i, (w i*f i)^2 ≤ L^2) :
    ∑ i, (w i)^2*v i*f i ≤ L*D := by
  have e := Finset.sum_mul_sq_le_sq_mul_sq univ (fun i => w i*v i) (fun i => w i*f i)
  rw [disp] at e
  have s := e.trans (mul_le_mul_of_nonneg_left force (sq_nonneg D))
  rw [← mul_pow, mul_comm D L] at s
  rw [← sq_abs, ← sq_abs (L*D), abs_of_nonneg (mul_nonneg hl hd),
    sq_le_sq₀ (abs_nonneg _) (mul_nonneg hl hd)] at s
  refine le_trans ?_ ((le_abs_self _).trans s)
  exact le_of_eq (sum_congr rfl fun i _ => by ring)

/-- v is the displacement. z is the difference of the two gradients
at matched points. H is the Hessian of the second potential averaged
along their joining segment. -/
theorem costBound {I : Type*} [Fintype I] (H : I → I → ℝ) (w v z f : I → ℝ)
    {m c d D L : ℝ} (sym : ∀ i j, H i j = H j i)
    (lower : ∀ u : I → ℝ, m * ∑ i, (u i)^2 ≤ ∑ i, ∑ j, H i j * u i * u j)
    (rows : ∀ i, ∑ j, |H i j| ≤ c)
    (hd : 0 ≤ d) (hw : ∀ i, 0 ≤ w i)
    (ratio : ∀ i j, H i j ≠ 0 → w i ≤ (1+d)*w j)
    (eqn : ∀ i, ∑ j, H i j*v j = z i+f i)
    (hD : 0 ≤ D) (hl : 0 ≤ L)
    (disp : ∑ i, (w i*v i)^2 = D^2) (force : ∑ i, (w i*f i)^2 ≤ L^2) :
    (m-d^2*c)*D^2 ≤ (∑ i, (w i)^2*v i*z i) + L*D := by
  have b := weightedForm H w v sym lower rows hd hw ratio
  rw [disp] at b
  refine b.trans (le_trans ?_ (add_le_add le_rfl (weightedPair w v f hD hl disp force)))
  rw [← sum_add_distrib]
  refine le_of_eq (sum_congr rfl fun i _ => ?_)
  simp only [mul_assoc, ← mul_sum, eqn, mul_add]

/-- Only a mean sign is required of the transport cost Y. -/
theorem response {X : Type*} [MeasurableSpace X] (μ : Measure X) [IsProbabilityMeasure μ]
    (D Y G : X → ℝ) {κ L R : ℝ} (hk : 0 < κ) (hl : 0 < L) (hr : 0 ≤ R)
    (strong : ∀ x, κ*D x^2 ≤ Y x + L*D x)
    (test : ∀ x, |G x| ≤ R*D x)
    (iy : Integrable Y μ) (ig : Integrable G μ) (sign : (∫ x, Y x ∂μ) ≤ 0) :
    κ * |∫ x, G x ∂μ| ≤ L*R := by
  have b (x : X) : κ*|G x| ≤ L*R + (κ*R/L) * Y x := by
    refine (mul_le_mul_of_nonneg_left (test x) hk.le).trans ?_
    have s := mul_le_mul_of_nonneg_left (strong x) hk.le
    have t : κ*D x*L ≤ L^2 + κ*Y x := by nlinarith [sq_nonneg (κ*D x-L)]
    field_simp
    linarith [mul_le_mul_of_nonneg_right t hr]
  have i := integral_mono (ig.abs.const_mul κ)
    ((integrable_const (L*R)).add (iy.const_mul (κ*R/L))) b
  simp only [Pi.add_apply] at i
  rw [integral_const_mul, integral_add (integrable_const _) (iy.const_mul _),
    integral_const, probReal_univ, one_smul, integral_const_mul] at i
  have ab : |∫ x, G x ∂μ| ≤ ∫ x, |G x| ∂μ := abs_integral_le_integral_abs
  refine (mul_le_mul_of_nonneg_left ab hk.le).trans ?_
  exact i.trans (add_le_of_nonpos_right (mul_nonpos_of_nonneg_of_nonpos (by positivity) sign))

#print axioms inverseLoss
#print axioms weightedPair
#print axioms costBound
#print axioms response
end
end Collective

namespace Collective
noncomputable section

/-- Along one coordinate, u is the displacement, p the original
density, F is beta times the derivative of the potential. -/
theorem faceIBP (u u' p F : ℝ → ℝ) (a b : ℝ)
    (hu : ∀ x ∈ Set.uIcc a b, HasDerivAt u (u' x) x)
    (hp : ∀ x ∈ Set.uIcc a b, HasDerivAt p (-(F x*p x)) x)
    (iu : IntervalIntegrable u' volume a b)
    (ip : IntervalIntegrable (fun x => -(F x*p x)) volume a b)
    (left : u a = 0) (right : u b = 0) :
    (∫ x in a..b, u x * (F x*p x)) = ∫ x in a..b, u' x * p x := by
  have h := intervalIntegral.integral_mul_deriv_eq_deriv_mul hu hp iu ip
  simp only [left, right, zero_mul, sub_zero, zero_sub, mul_neg,
    intervalIntegral.integral_neg, neg_inj] at h
  exact h

/-- The identity comes from faceIBP in both directions followed
by the pushforward identity for the inverse map. -/
theorem transportSign {X I : Type*} [MeasurableSpace X] [Fintype I]
    (μ : Measure X) (w : I → ℝ) (a b : I → X → ℝ) (Y : X → ℝ)
    {β : ℝ} (hb : 0 < β) (pos : ∀ i x, 0 < a i x)
    (inv : ∀ i x, a i x*b i x = 1)
    (eqn : β*(∫ x, Y x ∂μ) =
      ∫ x, ∑ i, (w i)^2*((1-b i x)-(a i x-1)) ∂μ) :
    (∫ x, Y x ∂μ) ≤ 0 := by
  apply le_of_mul_le_mul_left _ hb
  rw [mul_zero, eqn]
  apply integral_nonpos
  intro x
  exact sum_nonpos fun i _ => mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _)
    (inverseLoss (pos i x) (inv i x))

#print axioms faceIBP
#print axioms transportSign
end
end Collective
