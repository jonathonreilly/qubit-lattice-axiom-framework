import RadiusMarkTail

/-! Convert the exponential moment to a second moment with a polynomial numerical constant, by shifting the tail first. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

theorem shifted (x : ℝ) :
    x^2 ≤ 3500^2 + 7004 * Real.exp (|x|-3500) := by
  rcases le_total |x| 3500 with h|h
  · have t := pow_le_pow_left₀ (abs_nonneg x) h 2
    rw [sq_abs] at t
    exact t.trans (le_add_of_nonneg_right (by positivity))
  have a := Line.square_side (sub_nonneg.mpr h)
  linarith only [a,Real.add_one_le_exp (|x|-3500),sq_abs x]

variable {β} {f g : Field G N → ℝ}

theorem ExpBound.square (h : ExpBound β f) :
    (∫ U, f U ^ 2 ∂law G N β) ≤ 3502^2 := by
  have j := h.integrable.div_const (Real.exp 3500)
  have i : Integrable (fun U => f U ^ 2) (law G N β) :=
    (h.1.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have a := integral_mono i
    ((integrable_const (3500^2:ℝ)).add (j.const_mul 7004))
    (fun U => by simpa only [Real.exp_sub,Pi.add_apply] using shifted (f U))
  simp only [Pi.add_apply] at a
  rw [integral_add (integrable_const _) (j.const_mul _),integral_const,
    probReal_univ,one_smul,integral_const_mul,integral_div] at a
  exact a.trans (by linarith only [(div_le_one (Real.exp_pos _)).mpr h.2])

theorem ExpBound.product (a : ExpBound β f) (b : ExpBound β g) :
    (∫ U, |f U * g U| ∂law G N β) ≤ 3502^2 := by
  let μ := law G N β
  have i (g : Field G N → ℝ) (h : ExpBound β g) : Integrable (fun U => g U ^ 2) μ :=
    (h.1.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => |f U * g U|) μ :=
    (a.1.mul b.1).abs.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have p (U) : |f U * g U| ≤ (f U^2 + g U^2)/2 := by
    rw [abs_mul]
    linarith only [sq_nonneg (|f U| - |g U|),sq_abs (f U),sq_abs (g U)]
  have w := integral_mono j (((i f a).add (i g b)).div_const 2) p
  simp only [Pi.add_apply] at w
  rw [integral_div,integral_add (i f a) (i g b)] at w
  unfold μ at w
  linarith only [w,a.square,b.square]

#print axioms shifted
#print axioms ExpBound.square
#print axioms ExpBound.product
end Board
end ObliqueWilson.Time.Staple.Radius
