import RadiusTailInside

/-! The pairing with the centered clipped observable is nonnegative after pointwise subtraction of the clipped prediction. In the inner half interval it detects any error up to its margin. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

def limitValue (b r u : ℝ) := Band.cap (2*r) (u-b)

theorem cap_sign (b r u v : ℝ) :
    0 ≤ (u-v) * (limitValue b r u - limitValue b r v) := by
  have m : Monotone (limitValue b r) :=
    fun _ _ h => max_le_max le_rfl (min_le_min le_rfl (sub_le_sub h le_rfl))
  rcases le_total u v with e|e
  · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr e) (sub_nonpos.mpr (m e))
  exact mul_nonneg (sub_nonneg.mpr e) (sub_nonneg.mpr (m e))

theorem cap_margin {b r u : ℝ} (v : ℝ) (hc : |u-b| < r) :
    min r |u-v| ≤ |limitValue b r u - limitValue b r v| := by
  simp only [limitValue,Band.cap,abs_eq_max_neg] at hc ⊢
  grind

theorem cap_product {b r a u v L : ℝ} (lp : 0 ≤ L) (ap : 0 ≤ a)
    (hc : |u-b| < r) (ta : a ≤ L * r) (hv : a ≤ L * |u-v|) :
    a^2 ≤ L^2 * ((u-v) * (limitValue b r u - limitValue b r v)) := by
  have q := mul_le_mul_of_nonneg_left (cap_margin v hc) lp
  rw [mul_min_of_nonneg _ _ lp] at q
  rw [sq]
  apply (mul_le_mul hv ((le_min ta hv).trans q) ap (by positivity)).trans_eq
  rw [mul_mul_mul_comm,← abs_mul,abs_of_nonneg (cap_sign _ _ _ _),sq]

def limited (b r : ℝ) (F : Obs G N) : Obs G N :=
  Band.clip (2*r) (F - ContinuousMap.const _ b)

theorem limit_norm (b : ℝ) {r : ℝ} (rp : 0 < r) (F : Obs G N) :
    Q β (limited b r F) ≤ 4 * r^2 := by
  let μ := law G N β
  let S := limited b r F
  have w : (∫ _ : Field G N, (2*r)^2 ∂μ) = 4*r^2 := by simp [μ]; ring
  apply le_trans _ w.le
  apply integral_mono (mul_int μ S S) (integrable_const _)
  intro U
  change S U * S U ≤ _
  rw [← sq,← sq_abs]
  exact pow_le_pow_left₀ (abs_nonneg _) (Band.cap_bound (by positivity) (F U-b)) _

#print axioms cap_sign
#print axioms cap_margin
#print axioms cap_product
#print axioms limit_norm
end Pin
end ObliqueWilson.Time.Staple.Radius
