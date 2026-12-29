import Mathlib

/-! Stress momentum channel. Compare a nondecreasing density tilt with
the mass-zero reference law in energy. Integrability, the separated
reference moments and the spectral representation are explicit inputs. -/

namespace TorusRedraw.Momentum
open MeasureTheory Set

-- z is spatial speed sqrt(1-s/E²), extended by zero below threshold.
def spinTwo (z : ℝ) := 20*z^3 - 12*z^5

theorem spin_order : MonotoneOn spinTwo (Icc 0 1) := by
  apply monotoneOn_of_deriv_nonneg (convex_Icc (0 : ℝ) 1)
  · unfold spinTwo
    fun_prop
  · unfold spinTwo
    fun_prop
  intro x hx
  have h : HasDerivAt spinTwo (60*x^2*(1-x^2)) x := by
    unfold spinTwo
    have d := (((hasDerivAt_id' x).pow 3).const_mul (20 : ℝ)).sub
      (((hasDerivAt_id' x).pow 5).const_mul (12 : ℝ))
    norm_num at d
    convert! d using 1
    ring
  rw [h.deriv]
  have xi := interior_subset hx
  exact mul_nonneg (by positivity) (sub_nonneg.mpr (pow_le_one₀ xi.1 xi.2))

variable {μ : Measure ℝ} [IsFiniteMeasure μ]

-- Chebyshev's integral inequality, allowing a nonnormalized reference.
theorem compare {f g : ℝ → ℝ}
    (fi : Integrable f μ) (gi : Integrable g μ) (pi : Integrable (fun x => f x * g x) μ)
    (h : ∀ᵐ y ∂μ, ∀ᵐ x ∂μ, 0 ≤ (f x - f y) * (g x - g y)) :
    (∫ x, f x ∂μ) * (∫ x, g x ∂μ) ≤ μ.real univ * ∫ x, f x * g x ∂μ := by
  have a : ∀ᵐ y ∂μ, f y * (∫ x, g x ∂μ) + g y * (∫ x, f x ∂μ) ≤
      (∫ x, f x * g x ∂μ) + μ.real univ * (f y * g y) := by
    filter_upwards [h] with y hy
    have e := integral_mono_ae
      ((gi.const_mul (f y)).add (fi.const_mul (g y)))
      (pi.add (integrable_const (f y * g y))) (by
        filter_upwards [hy] with x hx
        change f y * g x + g y * f x ≤ f x * g x + f y * g y
        linarith)
    simp only [Pi.add_apply, integral_add (gi.const_mul _) (fi.const_mul _),
      integral_add pi (integrable_const _), integral_const_mul, integral_const, smul_eq_mul] at e
    linarith only [e]
  have e := integral_mono_ae ((fi.mul_const (∫ x, g x ∂μ)).add (gi.mul_const (∫ x, f x ∂μ)))
    ((integrable_const (∫ x, f x * g x ∂μ)).add (pi.const_mul (μ.real univ))) a
  simp only [Pi.add_apply, integral_add (fi.mul_const _) (gi.mul_const _),
    integral_add (integrable_const _) (pi.const_mul _), integral_mul_const,
    integral_const_mul, integral_const, smul_eq_mul] at e
  linarith

/-! x is the transfer variable exp(-2E). The density is antitone in x.
At the base age k take μ proportional to E^5 exp(-2(k+1)E) dE.
The result is homogeneous in μ. -/

variable (unit : ∀ᵐ x ∂μ, x ∈ Ioc (0 : ℝ) 1)
include unit

private theorem mono_compare {h g : ℝ → ℝ}
    (hi : Integrable h μ) (gi : Integrable g μ) (pi : Integrable (fun x => h x * g x) μ)
    (dec : AntitoneOn h (Ioc 0 1)) (gdec : AntitoneOn g (Ioc 0 1)) :
    (∫ x, h x ∂μ) * (∫ x, g x ∂μ) ≤ μ.real univ * ∫ x, h x * g x ∂μ := by
  refine compare hi gi pi ?_
  filter_upwards [unit] with y hy
  filter_upwards [unit] with x hx
  rcases le_total x y with a | a
  · exact mul_nonneg (sub_nonneg.mpr (dec hx hy a)) (sub_nonneg.mpr (gdec hx hy a))
  · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr (dec hy hx a))
      (sub_nonpos.mpr (gdec hy hx a))

theorem floor_bound {h : ℝ → ℝ} {R : ℝ}
    (hi : Integrable h μ) (dec : AntitoneOn h (Ioc 0 1))
    (lo : (∫ x, h x * (1-x)^3 ∂μ) ≤ R) :
    (∫ x, h x ∂μ) * (∫ x, (1-x)^3 ∂μ) ≤ μ.real univ * R := by
  have gb : ∀ᵐ x ∂μ, ‖(1-x)^3‖ ≤ (1 : ℝ) := by
    filter_upwards [unit] with x hx
    rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg (sub_nonneg.mpr hx.2) 3)]
    exact pow_le_one₀ (sub_nonneg.mpr hx.2) (sub_le_self _ hx.1.le)
  have gi : Integrable (fun x => (1-x)^3) μ :=
    (integrable_const (1 : ℝ)).mono' (by fun_prop) gb
  have pi : Integrable (fun x => h x * (1-x)^3) μ := by
    refine hi.mono (hi.aestronglyMeasurable.mul gi.aestronglyMeasurable) ?_
    filter_upwards [gb] with x hx
    rw [norm_mul]
    exact mul_le_of_le_one_right (norm_nonneg _) hx
  refine le_trans (mono_compare unit hi gi pi dec ?_)
    (mul_le_mul_of_nonneg_left lo ENNReal.toReal_nonneg)
  intro x hx y hy hxy
  exact pow_le_pow_left₀ (sub_nonneg.mpr hy.2) (sub_le_sub_left hxy 1) 3

theorem earlier {h : ℝ → ℝ} (hi : Integrable h μ) (dec : AntitoneOn h (Ioc 0 1))
    (l : ℕ) :
    μ.real univ * (∫ x, h x * x^l ∂μ) ≤ (∫ x, h x ∂μ) * (∫ x, x^l ∂μ) := by
  have gb : ∀ᵐ x ∂μ, ‖x^l‖ ≤ (1 : ℝ) := by
    filter_upwards [unit] with x hx
    rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg hx.1.le l)]
    exact pow_le_one₀ hx.1.le hx.2
  have gi : Integrable (fun x => x^l) μ :=
    (integrable_const (1 : ℝ)).mono' (by fun_prop) gb
  have pi : Integrable (fun x => h x * -(x^l)) μ := by
    refine hi.mono (hi.aestronglyMeasurable.mul gi.neg.aestronglyMeasurable) ?_
    filter_upwards [gb] with x hx
    rw [norm_mul, norm_neg]
    exact mul_le_of_le_one_right (norm_nonneg _) hx
  have hle := mono_compare unit hi (g := fun x => -(x^l)) gi.neg pi dec
    (fun x hx _ _ hxy => neg_le_neg (pow_le_pow_left₀ hx.1.le hxy l))
  simpa only [mul_neg, integral_neg, neg_le_neg_iff] using hle


-- Use a probability reference. Its first three moments suffice here.
noncomputable def reference (t : ℝ) (i : ℕ) := (t/(t+i))^6

theorem explicit_floor {h : ℝ → ℝ} {R t : ℝ}
    (hi : Integrable h μ) (dec : AntitoneOn h (Ioc 0 1))
    (lo : (∫ x, h x * (1-x)^3 ∂μ) ≤ R)
    (mass : μ.real univ = 1)
    (ref : ∀ i : ℕ, 1 ≤ i → i ≤ 3 → (∫ x, x^i ∂μ) = reference t i) :
    (∫ x, h x ∂μ) *
      (1 - 3 * reference t 1 + 3 * reference t 2 - reference t 3) ≤ R := by
  have ip (i : ℕ) : Integrable (fun x => x^i) μ := by
    refine (integrable_const (μ := μ) (1 : ℝ)).mono' (by fun_prop) ?_
    filter_upwards [unit] with x hx
    rw [Real.norm_eq_abs, abs_of_nonneg (pow_nonneg hx.1.le i)]
    exact pow_le_one₀ hx.1.le hx.2
  have i1 : Integrable (fun x => 1 - 3*x^1) μ :=
    (integrable_const (1 : ℝ)).sub ((ip 1).const_mul 3)
  have i2 : Integrable (fun x => 1 - 3*x^1 + 3*x^2) μ :=
    i1.add ((ip 2).const_mul 3)
  have hf := floor_bound unit hi dec lo
  rw [show (fun x : ℝ => (1-x)^3) = fun x => 1 - 3*x^1 + 3*x^2 - x^3 by
        funext x; ring,
      integral_sub i2 (ip 3), integral_add i1 ((ip 2).const_mul 3),
      integral_sub (integrable_const _) ((ip 1).const_mul 3),
      integral_const_mul, integral_const_mul, integral_const, smul_eq_mul,
      mass, one_mul, one_mul, ref 1 (by decide) (by decide),
      ref 2 (by decide) (by decide), ref 3 (by decide) (by decide)] at hf
  exact hf

#print axioms explicit_floor
#print axioms spin_order
#print axioms floor_bound
#print axioms earlier

end TorusRedraw.Momentum
