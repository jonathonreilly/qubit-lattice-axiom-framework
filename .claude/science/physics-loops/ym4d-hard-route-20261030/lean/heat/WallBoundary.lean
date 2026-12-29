import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Linarith

/-!
Couplings of two copies of a single box. The tilt depends on
the two boundary predictions only. It leaves each marginal
and the conditional interior kernels unchanged. No assertion
that such a coupling is the periodic joint law.
-/
noncomputable section
open MeasureTheory
namespace WallBoundary

variable {Ω : Type*} [MeasurableSpace Ω]
  {μ : Measure Ω} [IsProbabilityMeasure μ]

def tilt (H : Ω → ℝ) (s : ℝ) (x y : Ω) := 1+s*H x*H y

omit [MeasurableSpace Ω] in
theorem positive (H : Ω → ℝ) (s : ℝ) (hs : |s| < 1/16)
    (b : ∀ x, |H x| ≤ 4) (x y : Ω) : 0 < tilt H s x y ∧ tilt H s x y < 2 := by
  have z : |s*H x*H y| < 1 := by
    rw [abs_mul,abs_mul]
    calc
      _ ≤ |s| * 4 * 4 := by gcongr <;> apply b
      _ < 1 := by linarith
  unfold tilt
  constructor <;> linarith [(abs_lt.mp z).1,(abs_lt.mp z).2]

theorem marginal {H : Ω → ℝ} (s : ℝ) (hh : Integrable H μ)
    (h : ∫ x, H x ∂μ = 0) (x : Ω) : ∫ y, tilt H s x y ∂μ = 1 := by
  unfold tilt
  rw [integral_add (integrable_const _) (hh.const_mul _),integral_const_mul,h]
  simp

omit [IsProbabilityMeasure μ] in
theorem product {F H : Ω → ℝ} (s : ℝ) (hf : Integrable F μ)
    (hi : Integrable (fun x => F x * H x) μ)
    (m : ∫ x, F x ∂μ = 0) :
    ∫ x, ∫ y, F x * F y * tilt H s x y ∂μ ∂μ =
      s * (∫ x, F x * H x ∂μ)^2 := by
  have inner (x : Ω) : ∫ y, F x * F y * tilt H s x y ∂μ =
      (s * ∫ y, F y * H y ∂μ) * (F x * H x) := by
    have eq (y : Ω) : F x * F y * tilt H s x y =
        F x * F y + (s * F x * H x) * (F y * H y) := by unfold tilt; ring
    simp_rw [eq]
    rw [integral_add (hf.const_mul _) (hi.const_mul _),
      integral_const_mul, integral_const_mul,m]
    ring
  simp_rw [inner]
  rw [integral_const_mul]
  ring

omit [IsProbabilityMeasure μ] in
/-- If the prediction has positive second moment, both weak
tilts have a nonzero response with the indicated sign. -/
theorem signs {F H : Ω → ℝ} (hf : Integrable F μ)
    (hi : Integrable (fun x => F x * H x) μ)
    (m : ∫ x, F x ∂μ = 0)
    (projection : ∫ x, F x * H x ∂μ = ∫ x, (H x)^2 ∂μ)
    (nonzero : 0 < ∫ x, (H x)^2 ∂μ)
    {s : ℝ} (h : 0 < s) :
    (0 < ∫ x, ∫ y, F x * F y * tilt H s x y ∂μ ∂μ) ∧
    (∫ x, ∫ y, F x * F y * tilt H (-s) x y ∂μ ∂μ < 0) := by
  rw [product s hf hi m,product (-s) hf hi m,projection,neg_mul]
  have t := mul_pos h (pow_pos nonzero 2)
  exact ⟨t, neg_neg_of_pos t⟩

#print axioms positive
#print axioms marginal
#print axioms signs
end WallBoundary
