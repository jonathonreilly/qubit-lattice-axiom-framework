import Mathlib

/-! A single nonzero longitudinal momentum of the energy density.
The positive shell representation and the vacuum threshold implication
are hypotheses. No assumption on the presence of a one-particle pole. -/

open MeasureTheory Set
namespace Separation
noncomputable section

/-- B is the energy at zero transverse momentum. The polynomial comes
from the two unrestricted transverse directions of the 00,00 pair. -/
def poly (p B z : ℝ) : ℝ :=
  p^4 + 4*p^2*B*z + (4*p^2 + 8*B^2)*z^2 + 24*B*z^3 + 24*z^4

def kernel (p t s : ℝ) : ℝ :=
  Real.exp (-t * Real.sqrt (p^2+s)) * poly p (Real.sqrt (p^2+s)) (1/t)

/-- The radial integral evaluated by an antiderivative. The constant
satisfies B² = p²+s. The factor π from polar integration is external. -/
theorem primitive {B p s t : ℝ} (h : B^2 = p^2+s) (ht : 0 < t) (x : ℝ) :
    HasDerivAt (fun y : ℝ => -Real.exp (-t*y) *
      ((y^2-s)^2/t + 4*y*(y^2-s)/t^2 + (12*y^2-4*s)/t^3 +
        24*y/t^4 + 24/t^5)) (Real.exp (-t*x) * (x^2-s)^2) x ∧
    -Real.exp (-t*B) *
      ((B^2-s)^2/t + 4*B*(B^2-s)/t^2 + (12*B^2-4*s)/t^3 +
        24*B/t^4 + 24/t^5) = -Real.exp (-t*B) * poly p B (1/t) / t := by
  constructor
  · have y := hasDerivAt_id' x
    have q := (y.pow 2).sub_const s
    have a := (q.pow 2).div_const t
    have b := ((y.const_mul 4).mul q).div_const (t^2)
    have c := (((y.pow 2).const_mul 12).sub_const (4*s)).div_const (t^3)
    have d := (y.const_mul 24).div_const (t^4)
    have e := ((y.const_mul (-t)).exp).neg
    convert e.mul ((((a.add b).add c).add d).add_const (24/t^5)) using 1
    all_goals
      first
      | rfl
      | simp only [Pi.pow_apply, Pi.mul_apply, Pi.add_apply, Pi.neg_apply]
        field_simp
        ring
  · rw [show s = B^2 - p^2 by linarith]
    unfold poly
    field_simp
    ring

theorem low {p t s : ℝ} (hp : 1 ≤ p) (ht : 0 < t) (hs : 0 ≤ s) (hst : t*s ≤ 1) :
    p^4 ≤ Real.exp (1+t*p) * kernel p t s := by
  have hp0 : 0 < p := by linarith
  have b : Real.sqrt (p^2+s) ≤ p+s := by
    apply Real.sqrt_le_iff.mpr
    exact ⟨by positivity, by nlinarith⟩
  have a : 1 ≤ Real.exp (1+t*p) * Real.exp (-t * Real.sqrt (p^2+s)) := by
    rw [← Real.exp_add, Real.one_le_exp_iff]
    nlinarith
  have c : p^4 ≤ poly p (Real.sqrt (p^2+s)) (1/t) := by
    unfold poly
    apply le_trans _ (le_add_of_nonneg_right (by positivity))
    apply le_trans _ (le_add_of_nonneg_right (by positivity))
    apply le_trans _ (le_add_of_nonneg_right (by positivity))
    exact le_add_of_nonneg_right (by positivity)
  unfold kernel
  rw [← mul_assoc]
  exact c.trans (le_mul_of_one_le_left ((by positivity : 0 ≤ p^4).trans c) a)

def light (μ : Measure ℝ) (u : ℝ) : ℝ := μ.real (Icc 0 (u^2))

theorem aliasBound (μ : Measure ℝ) [IsLocallyFiniteMeasure μ]
    {p t u D : ℝ} (hp : 1 ≤ p) (ht : 0 < t) (hs : t*u^2 ≤ 1)
    (hi : Integrable (kernel p t) μ)
    (primary : (∫ s, kernel p t s ∂μ) ≤ t*D) :
    p^4 * light μ u ≤ Real.exp (1+t*p) * (t*D) := by
  let A := Icc 0 (u^2)
  have hA : μ A < ⊤ := isCompact_Icc.measure_lt_top
  have hc : IntegrableOn (fun _ : ℝ => p^4) A μ := integrableOn_const hA.ne
  have a : 0 < p := by linarith
  have pos : 0 ≤ᵐ[μ] kernel p t := Filter.Eventually.of_forall fun s => by
    unfold kernel poly
    positivity
  calc
    p^4 * light μ u = ∫ _ in A, p^4 ∂μ := by rw [setIntegral_const, smul_eq_mul, mul_comm]; rfl
    _ ≤ ∫ s in A, Real.exp (1+t*p) * kernel p t s ∂μ := by
      refine integral_mono_ae hc ((hi.const_mul _).integrableOn) ?_
      filter_upwards [ae_restrict_mem (μ := μ) (show MeasurableSet A from measurableSet_Icc)]
        with s h
      exact low hp ht h.1 ((mul_le_mul_of_nonneg_left h.2 ht.le).trans hs)
    _ ≤ _ := by
      rw [integral_const_mul]
      exact mul_le_mul_of_nonneg_left ((setIntegral_le_integral hi pos).trans primary)
        (Real.exp_pos _).le

#print axioms primitive
#print axioms aliasBound
end
end Separation
