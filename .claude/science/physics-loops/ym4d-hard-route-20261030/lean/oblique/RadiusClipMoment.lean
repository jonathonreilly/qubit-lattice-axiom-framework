import RadiusShearTail
import WilsonBandClip

/-! Clipping the scaled shear preserves oddness. Its discarded squared norm is exponentially small. -/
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

def limitAt (r : ℝ) : ℝ := 3500 + 2*r
def scaled (N : ℕ) : Obs G N := (β/128) • clover N
def clipped (N : ℕ) (r : ℝ) : Obs G N := Band.clip (limitAt r) (scaled β N)

theorem cap_error {t : ℝ} (ht : 0 ≤ t) (x : ℝ) :
    (x - Band.cap t x)^2 ≤ 4 * Real.exp (|x|-t) := by
  by_cases p : |x| ≤ t
  · obtain ⟨a,b⟩ := abs_le.mp p
    rw [Band.cap,min_eq_right b,max_eq_right a,sub_self]
    simp only [ne_eq,OfNat.ofNat_ne_zero,not_false_eq_true,zero_pow]
    positivity
  have q := Line.square_side (sub_nonneg.mpr (not_le.mp p).le)
  rcases le_total 0 x with h|h
  · rw [abs_of_nonneg h] at p q ⊢
    rw [Band.cap,min_eq_left (not_le.mp p).le,max_eq_right (by linarith)]
    exact q
  rw [abs_of_nonpos h] at p q ⊢
  rw [Band.cap,min_eq_right (h.trans ht),max_eq_left (by linarith)]
  linarith only [q]

omit [NeZero N] in
theorem scaled_odd : scaled β N ∈ oddSlab :=
  oddSlab.smul_mem _ Shear.odd

theorem cap_neg {t : ℝ} (ht : 0 ≤ t) (x : ℝ) : Band.cap t (-x) = - Band.cap t x := by
  unfold Band.cap
  grind

omit [NeZero N] in
theorem clip_mem {t : ℝ} (ht : 0 ≤ t) (h : f ∈ oddSlab) :
    Band.clip t f ∈ oddSlab := by
  constructor
  · intro U V e
    exact congrArg (Band.cap t) (h.1 U V e)
  intro u
  apply ContinuousMap.ext
  intro U
  have e : f (Time.reflect u U) = -(f (Fold.move (Pi.single 2 (2*u)) U)) :=
    DFunLike.congr_fun (h.2 u) U
  change Band.cap t (f (Time.reflect u U)) = -Band.cap t (f (Fold.move (Pi.single 2 (2*u)) U))
  rw [e,cap_neg ht]

omit [NeZero N] in
theorem clipped_odd {r : ℝ} (hr : 0 ≤ r) : clipped β N r ∈ oddSlab :=
  clip_mem (by unfold limitAt; linarith) (scaled_odd β)

theorem clip_error {r : ℝ} (hr : 0 ≤ r) (bp : 0 ≤ β) (side : β/2 ≤ 2^N) (per : N = 2*B) :
    Q β (scaled β N - clipped β N r) ≤ 4 * Real.exp (-(2*r)) := by
  let t := limitAt r
  let f := scaled β N
  let d := f - clipped β N r
  have h : ExpBound β f := shear_exp β bp side per
  have p : 0 ≤ t := by unfold t limitAt; linarith
  have a (U) : d U * d U ≤ 4 * (Real.exp |f U| / Real.exp t) := by
    rw [← sq,← Real.exp_sub]
    exact cap_error p _
  have w := integral_mono (mul_int (law G N β) d d)
    ((h.integrable.div_const _).const_mul 4) a
  rw [integral_const_mul,integral_div] at w
  refine w.trans (mul_le_mul_of_nonneg_left ?_ (by norm_num : (0:ℝ) ≤ 4))
  refine le_trans (div_le_div_of_nonneg_right h.2 (Real.exp_pos _).le) ?_
  rw [← Real.exp_sub,Real.exp_le_exp]
  unfold t limitAt
  linarith

#print axioms cap_error
#print axioms scaled_odd
#print axioms clipped_odd
#print axioms clip_error
end Board
end ObliqueWilson.Time.Staple.Radius
