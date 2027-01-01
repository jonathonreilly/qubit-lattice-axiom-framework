import RadiusReferenceDensity

/-! The decorated clover insertion has a strictly negative Wilson expectation in a volume-independent neighborhood of zero coupling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

theorem local_error (hn : 4 ≤ N) (small : 640 * |β| ≤ 1) :
    |(∫ U, insertion U ∂law G N β) + 3/16384| ≤ 3840 * |β| := by
  let μ := law G N β
  let F := fun U : Field G N => insertion U + 3/16384
  let H := fun U => F U * adjustment β U
  have c : Continuous F := insertion_cont.add continuous_const
  have i : Integrable F μ := c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have j : Integrable H μ := (c.mul (adjust_cont β)).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)
  have e (U) : |F U - H U| ≤ 3840 * |β| := by
    have a : |F U| ≤ 3 := (abs_add_le _ _).trans
      ((add_le_add_left (insertion_bound U) _).trans (by norm_num))
    rw [show F U - H U = F U * (1 - adjustment β U) by unfold H; ring,abs_mul]
    exact (mul_le_mul a (adjust_bound β small U) (abs_nonneg _) (by norm_num)).trans_eq (by ring)
  have v : |∫ U, F U - H U ∂μ| ≤ ∫ _ : Field G N, 3840*|β| ∂μ :=
    abs_integral_le_integral_abs.trans
      (integral_mono (i.sub j).abs (integrable_const _) e)
  have z : (∫ U, H U ∂μ) = 0 := adjusted_zero β hn
  have k : Integrable insertion μ :=
    insertion_cont.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [integral_sub i j,z,sub_zero] at v
  unfold F at v
  rw [integral_add k (integrable_const _)] at v
  simpa only [integral_const,probReal_univ,one_smul] using v

theorem negative (hn : 4 ≤ N) (small : |β| ≤ 1/100000000) :
    (∫ U, insertion U ∂law G N β) ≤ -1/8192 := by
  have h := (abs_le.mp (local_error β hn (by linarith only [small]))).2
  linarith only [small,h]

#print axioms local_error
#print axioms negative
end Tube
end ObliqueWilson.Time.Staple.Radius
