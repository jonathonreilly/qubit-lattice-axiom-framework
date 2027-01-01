import RadiusClipWeighted

/-! A uniform inverse-distance estimate for the clipping error of the actual Wilson shear. -/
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

theorem cap_Q (f : Obs G N) {t : ℝ} (ht : 0 ≤ t) : Q β (Band.clip t f) ≤ Q β f := by
  have z : Band.clip (G:=G) (N:=N) t 0 = 0 := by
    ext U
    change max (-t) (min t 0) = 0
    rw [min_eq_right ht,max_eq_right (by linarith)]
  have e := Band.clip_close β t f 0
  rw [z,sub_zero,sub_zero] at e
  exact e

theorem V_scaled (N : ℕ) [NeZero N] (k : ℕ) :
    V β (scaled β N) k = (β/128)^2 * V β (clover N) k := by
  unfold V Columns.cross scaled
  rw [map_smul,map_smul,Columns.sym β _ (slide 2 _ _),map_smul,Columns.sym β (slide 2 _ _)]
  simp only [smul_eq_mul]
  ring

variable {r : ℝ} (hr : 0 ≤ r) (bp : 0 ≤ β) (per : N = 2*B)
include hr bp per

theorem Q_sum :
    Q β (scaled β N + clipped β N r) ≤ 1016 := by
  have a := cap_Q β (scaled β N) (t:=limitAt r) (by unfold limitAt; linarith)
  have b : Q β (scaled β N) ≤ 254 := by
    rw [scaled,Columns.scaleQ]
    linarith only [coupling_bound β per bp]
  apply (Ward.add_cost β _ _).trans
  unfold clipped
  linarith only [a,b]

theorem clip_distance (side : β/2 ≤ 2^N) (k : ℕ) :
    pay B k * |(β/128)^2 * V β (clover N) k - V β (clipped β N r) k| ≤
      510 * Real.exp (-r) := by
  have d := mul_le_mul_of_nonneg_left (clip_error β hr bp side per)
    (sq_nonneg (16*Real.exp r))
  have m : (16*Real.exp r)^2 * (4 * Real.exp (-(2*r))) = 1024 := by
    rw [mul_pow,← Real.exp_nat_mul]
    norm_num
    rw [show (256:ℝ)*Real.exp (2*r)*(4*Real.exp (-(2*r))) =
      1024 * (Real.exp (2*r)*Real.exp (-(2*r))) by ring,← Real.exp_add]
    simp
  rw [m] at d
  have e := weighted_change β per (scaled_odd β) (clipped_odd β hr) k
    (by positivity : 0 < 16 * Real.exp r)
  rw [← V_scaled,Real.exp_neg,← div_eq_mul_inv,le_div_iff₀ (Real.exp_pos _)]
  linarith only [e,d,Q_sum β hr bp per]

#print axioms cap_Q
#print axioms V_scaled
#print axioms Q_sum
#print axioms clip_distance
end Board
end ObliqueWilson.Time.Staple.Radius
