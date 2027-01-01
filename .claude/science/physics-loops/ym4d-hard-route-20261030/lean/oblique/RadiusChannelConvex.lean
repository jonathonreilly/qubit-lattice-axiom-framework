import RadiusChannelEnvelope

/-! A bounded midpoint convex function on the half-line is nonincreasing. Apply this to exponential multiples of nonnegative log convex functions. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Real
theorem no_growth (F : ℝ → ℝ) (C : ℝ) (bounded : ∀ t, 0 ≤ t → F t ≤ C)
    (chord : ∀ x y, 0 ≤ x → 0 ≤ y → 2 * F ((x+y)/2) ≤ F x + F y)
    {x y : ℝ} (hx : 0 ≤ x) (xy : x ≤ y) : F y ≤ F x := by
  by_contra! big
  have run (k : ℕ) :
      (2:ℝ)^k * (F y - F x) ≤ F (x + 2^k*(y-x)) - F x := by
    induction k with
    | zero => simp
    | succ k ih =>
      have w := chord x (x + 2^(k+1)*(y-x)) hx
        (add_nonneg hx (mul_nonneg (by positivity) (sub_nonneg.mpr xy)))
      rw [show (x+(x+2^(k+1)*(y-x)))/2 = x+2^k*(y-x) by ring] at w
      rw [pow_succ] at w ⊢
      linarith only [ih,w]
  obtain ⟨k,h⟩ := pow_unbounded_of_one_lt ((C-F x)/(F y-F x)) (by norm_num : (1:ℝ) < 2)
  have e := bounded (x+2^k*(y-x)) (add_nonneg hx (mul_nonneg (by positivity) (sub_nonneg.mpr xy)))
  linarith only [run k,e,(div_lt_iff₀ (sub_pos.mpr big)).mp h]

theorem tilt_chord {F : ℝ → ℝ} (m : ℝ) (sign : ∀ t, 0 ≤ t → 0 ≤ F t)
    (cvx : ∀ x y, 0 ≤ x → 0 ≤ y → F ((x+y)/2)^2 ≤ F x * F y)
    (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    2 * (exp ((x+y)/2*m) * F ((x+y)/2)) ≤ exp (x*m) * F x + exp (y*m) * F y := by
  have h : exp ((x+y)/2*m)^2 = exp (x*m) * exp (y*m) := by
    rw [sq,← exp_add,← exp_add]
    ring_nf
  have e : (exp ((x+y)/2*m) * F ((x+y)/2))^2 ≤ (exp (x*m)*F x)*(exp (y*m)*F y) := by
    rw [mul_pow,h,mul_mul_mul_comm (exp (x*m)) (F x)]
    exact mul_le_mul_of_nonneg_left (cvx x y hx hy) (by positivity)
  by_contra! p
  have k := pow_lt_pow_left₀ p (by have := sign x hx; have := sign y hy; positivity)
    (by decide : 2 ≠ 0)
  linarith only [k,e,sq_nonneg (exp (x*m)*F x-exp (y*m)*F y)]

#print axioms no_growth
#print axioms tilt_chord
end Channel
end ObliqueWilson.Time.Staple.Radius
