import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The one-link integral, the path comparison and the cost of rotating
a pair of links. The geometry and partition estimates are separate. -/
noncomputable section
open MeasureTheory Real
namespace FaceLink

variable {Ω : Type*} [MeasurableSpace Ω]

/-- On the sphere take g(u) = u · T and f(u) = u · Δ. Negating the component
perpendicular to T preserves g and reverses
the transverse part of f. -/
theorem average (μ : Measure Ω) (R : Ω ≃ᵐ Ω) (inv : MeasurePreserving R μ μ)
    (f g : Ω → ℝ) (a β : ℝ) (fix : ∀ u, g (R u) = g u)
    (rev : ∀ u, f (R u) = 2*a*g u - f u)
    (hf : Integrable (fun u => f u * exp (β*g u)) μ)
    (hg : Integrable (fun u => g u * exp (β*g u)) μ) :
    (∫ u, f u * exp (β*g u) ∂μ) = a * ∫ u, g u * exp (β*g u) ∂μ := by
  let F := fun u => f u * exp (β*g u)
  have e : F ∘ R = (fun u => 2*a * (g u * exp (β*g u))) - F := by
    ext u
    simp only [Function.comp_apply, Pi.sub_apply, F, fix, rev]
    ring
  have b : ∫ u, (F ∘ R) u ∂μ = ∫ u, F u ∂μ := inv.integral_comp' F
  rw [e] at b
  simp only [Pi.sub_apply, F] at b
  rw [integral_sub (hg.const_mul _) hf, integral_const_mul] at b
  linarith

/-- If g = u · T, r = |T|, the covered cap has g ≥ 3r/4.
Outside the smaller requirement g ≥ 5r/8 the possible negative coefficient has magnitude at most 2r.
The exponential gap between these two levels pays the loss. -/
theorem cap (r β g : ℝ) (hr : 0 ≤ r) (hg : -r ≤ g) (hp : 0 ≤ β) :
    r/4 * exp (β*(3*r/4)) * (if 3*r/4 ≤ g then 1 else 0) ≤
      (g-r/2) * exp (β*g) + 2*r * exp (β*(5*r/8)) := by
  split
  next h =>
    rw [mul_one]
    have e := exp_monotone (mul_le_mul_of_nonneg_left h hp)
    exact le_add_of_le_of_nonneg (mul_le_mul (by linarith) e (exp_pos _).le (by linarith))
      (by positivity)
  next =>
    rw [mul_zero]
    by_cases h : r/2 ≤ g
    · exact add_nonneg (mul_nonneg (sub_nonneg.mpr h) (exp_pos _).le) (by positivity)
    have e := exp_monotone (mul_le_mul_of_nonneg_left (by linarith : g ≤ 5*r/8) hp)
    have b := mul_le_mul (by linarith : r/2-g ≤ 2*r) e (exp_pos _).le (by positivity)
    linarith

/-- Split the contrast using distances between the six staples.
u,v are the within-pair squares. w,z sum the four squared distances
from each pair to the two staples in the remaining direction. -/
theorem contrast (aa bb ca cb u v w z : ℝ)
    (zero : aa = 4-u) (one : bb = 4-v)
    (first : ca = 4-w/2) (second : cb = 4-z/2) :
    bb - aa + cb - ca = u - v + (w-z)/2 := by
  linarith

def block (h u v w z : ℝ) := h * (u-v+(w-z)/2)

theorem untouched (d h u v w z : ℝ) (hd : 0 ≤ d)
    (hh : 0 ≤ h ∧ h ≤ 1/3)
    (hu : 0 ≤ u ∧ u ≤ 4*d) (hv : 0 ≤ v ∧ v ≤ 4*d)
    (hw : 0 ≤ w ∧ w ≤ 16*d) (hz : 0 ≤ z ∧ z ≤ 16*d) :
    -4*d ≤ block h u v w z ∧ block h u v w z ≤ 4*d := by
  have a : -(12*d) ≤ u-v+(w-z)/2 := by linarith
  have b : u-v+(w-z)/2 ≤ 12*d := by linarith
  unfold block
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left a hh.1, mul_le_mul_of_nonneg_left b hh.1]

theorem moved (d h u v w z : ℝ) (hd : 0 ≤ d) (hh : 1/12 ≤ h)
    (hu : 14^2*d ≤ u) (hv : v ≤ 4*d)
    (hw : 2*14^2*d ≤ w) (hz : z ≤ 16*d) :
    31*d ≤ block h u v w z := by
  have a : 380*d ≤ u-v+(w-z)/2 := by linarith
  unfold block
  nlinarith [mul_le_mul_of_nonneg_left a (show 0 ≤ h by linarith)]

theorem mark (d b₁ b₂ b₃ b₄ : ℝ) (hd : 0 ≤ d)
    (h₁ : 31*d ≤ b₁) (h₂ : -4*d ≤ b₂) (h₃ : -4*d ≤ b₃) (h₄ : -4*d ≤ b₄) :
    4*d ≤ (b₁+b₂+b₃+b₄)/4 := by
  linarith

/-- Two simultaneous rotations suffice for either sign. A fixes a good
set of original configurations. μ is the reference measure. -/
theorem force (μ : Measure Ω) (F : Ω ≃ᵐ Ω) (inv : MeasurePreserving F μ μ)
    (A : Set Ω) (ha : MeasurableSet A) (w X : Ω → ℝ) (b K : ℝ)
    (hb : 0 ≤ b) (hk : 0 ≤ K) (hw : ∀ i, 0 ≤ w i)
    (iw : Integrable w μ) (ix : Integrable (fun i => w i * X i) μ)
    (good : (∫ i, w i ∂μ) ≤ 2 * ∫ i in A, w i ∂μ)
    (cost : ∀ i ∈ A, w i ≤ K * w (F i))
    (pos : ∀ i, 0 ≤ X i) (forced : ∀ i ∈ A, b ≤ X (F i)) :
    b * (∫ i, w i ∂μ) ≤ 2*K * ∫ i, w i * X i ∂μ := by
  let G := fun i => w i * X i
  have bound : (fun i => b * A.indicator w i) ≤ (fun i => K * (G ∘ F) i) := by
    intro i
    dsimp only [G, Function.comp_apply]
    by_cases h : i ∈ A
    · rw [Set.indicator_of_mem h, mul_comm b, ← mul_assoc]
      exact mul_le_mul (cost i h) (forced i h) hb (mul_nonneg hk (hw _))
    rw [Set.indicator_of_notMem h, mul_zero]
    exact mul_nonneg hk (mul_nonneg (hw _) (pos _))
  have g := integral_mono ((iw.indicator ha).const_mul b)
    ((inv.integrable_comp_of_integrable ix).const_mul K) bound
  rw [integral_const_mul, integral_indicator ha, integral_const_mul,
    show ∫ i, (G ∘ F) i ∂μ = ∫ i, G i ∂μ from inv.integral_comp' G] at g
  unfold G at g
  linarith only [mul_le_mul_of_nonneg_left good hb, g]

#print axioms average
#print axioms cap
#print axioms untouched
#print axioms moved
#print axioms force
end FaceLink
