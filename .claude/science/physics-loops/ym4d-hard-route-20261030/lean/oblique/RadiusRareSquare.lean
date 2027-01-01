import RadiusLongRoutes

/-! A restriction of the Wilson law to a small event pays the probability of the event times a squared logarithmic factor. -/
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

theorem shifted_at (x L : ℝ) :
    x^2 ≤ 2*L^2 + 8 * Real.exp (|x|-L) := by
  rcases le_total |x| L with h|h
  · have a := pow_le_pow_left₀ (abs_nonneg x) h 2
    rw [sq_abs] at a
    linarith only [a,sq_nonneg L,Real.exp_pos (|x|-L)]
  have a := Line.square_side (sub_nonneg.mpr h)
  linarith only [a,sq_nonneg (|x|-2*L),sq_abs x]

def loss (u : ℝ) := (2*(3500+u)^2+8)*Real.exp (-u)
variable {β} {f g : Field G N → ℝ} {u : ℝ} {S : Set (Field G N)}
  (rare : (law G N β).real S ≤ Real.exp (-u))

include rare

theorem ExpBound.rare_square (a : ExpBound β f) :
    (∫ U in S, f U ^ 2 ∂law G N β) ≤ loss u := by
  let L := 3500+u
  let ν := (law G N β).restrict S
  have i : Integrable (fun U => f U ^ 2) ν :=
    (a.1.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => Real.exp |f U| / Real.exp L) ν :=
    (a.integrable.restrict).div_const _
  have h := integral_mono i ((integrable_const (2*L^2)).add (j.const_mul 8))
    (fun U => by simpa only [Real.exp_sub,Pi.add_apply] using shifted_at (f U) L)
  simp only [Pi.add_apply] at h
  rw [integral_add (integrable_const _) (j.const_mul _)] at h
  unfold ν at h
  rw [setIntegral_const,smul_eq_mul,integral_const_mul,integral_div] at h
  have b := (setIntegral_le_integral (s:=S) a.integrable
    (ae_of_all _ (fun _ => (Real.exp_pos _).le))).trans a.2
  have c := div_le_div_of_nonneg_right b (Real.exp_pos L).le
  rw [← Real.exp_sub,show 3500-L = -u by unfold L; ring] at c
  apply h.trans
  change _ ≤ (2*L^2+8)*Real.exp (-u)
  linarith only [c,mul_le_mul_of_nonneg_right rare (by positivity : 0 ≤ 2*L^2)]

theorem ExpBound.rare_product (a : ExpBound β f) (b : ExpBound β g) :
    (∫ U in S, |f U * g U| ∂law G N β) ≤ loss u := by
  let ν := (law G N β).restrict S
  have i (g : Field G N → ℝ) (h : ExpBound β g) : Integrable (fun U => g U ^ 2) ν :=
    (h.1.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j : Integrable (fun U => |f U * g U|) ν :=
    (a.1.mul b.1).abs.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have e (U) : |f U * g U| ≤ (f U^2 + g U^2)/2 := by
    rw [abs_mul]
    linarith only [sq_nonneg (|f U| - |g U|),sq_abs (f U),sq_abs (g U)]
  have w := integral_mono j (((i f a).add (i g b)).div_const 2) e
  simp only [Pi.add_apply] at w
  rw [integral_div,integral_add (i f a) (i g b)] at w
  unfold ν at w
  linarith only [w,a.rare_square rare,b.rare_square rare]

#print axioms shifted_at
#print axioms ExpBound.rare_square
#print axioms ExpBound.rare_product
end Board
end ObliqueWilson.Time.Staple.Radius
