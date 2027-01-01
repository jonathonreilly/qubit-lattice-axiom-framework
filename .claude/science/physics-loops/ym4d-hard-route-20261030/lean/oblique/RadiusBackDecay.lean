import RadiusBackBound

/-! Under a positive local match the scaled unit-time reading is little-o of inverse lattice distance. No short-time measurement, alignment, or bound on the field normalization is used. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


theorem compare_times {t : ℝ} (ht : 0 < t) {a : ℕ → ℕ} (h : Located L a t) :
    ∀ᶠ n in atTop, t * (step L n:ℝ) < 2*(a n:ℝ) := by
  have b := Drift.anchor L
  unfold Located at h b
  filter_upwards [(b.const_mul t).eventually_lt (h.const_mul 2) (by linarith)]
    with n w
  apply lt_of_mul_lt_mul_left _ (L.pos n).le
  linarith only [w]

theorem back_budget (g : Local p L) (live : 0 < (p.u 1).V) (k : ℕ) :
    ∀ᶠ n in atTop, (step L n:ℝ) * ref L n ≤ 66355200 * tick k := by
  obtain ⟨a,r,h⟩ := jump p L g live k
  have tp := Earlier.tick_pos k
  filter_upwards [h,offset_bound L tp r,compare_times L tp r,raw_live p L g live]
    with n w d u b
  have s := size_pos L n
  have m := mul_le_mul_of_nonneg_left w.le
    (show 0 ≤ (2:ℝ) * a n * (sizeAt L n)^2 by positivity)
  have e := mul_le_mul_of_nonneg_right u.le
    (mul_nonneg (sq_nonneg (sizeAt L n)) b.le)
  apply le_of_mul_le_mul_left _ tp
  unfold ref
  linarith only [e,m,mul_le_mul_of_nonneg_left d (sq_nonneg (tick k))]

theorem negligible_ref (g : Local p L) (live : 0 < (p.u 1).V) :
    Tendsto (fun n => (step L n:ℝ) * ref L n) atTop (𝓝 0) := by
  have t : Tendsto tick atTop (𝓝 0) := by simpa using Earlier.tick_limit 0
  have u := t.const_mul 66355200
  rw [mul_zero] at u
  refine Metric.tendsto_nhds.mpr fun ε he => ?_
  obtain ⟨k,h⟩ := (u.eventually (gt_mem_nhds he)).exists
  filter_upwards [back_budget p L g live k,raw_live p L g live] with n w b
  rw [Real.dist_eq,sub_zero,abs_of_nonneg (show 0 ≤ (step L n:ℝ) * ref L n by
    unfold ref; positivity)]
  exact w.trans_lt h

#print axioms compare_times
#print axioms back_budget
#print axioms negligible_ref
end Averages
end ObliqueWilson.Time.Staple.Radius
