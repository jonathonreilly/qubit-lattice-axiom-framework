import RadiusBackVariance

/-! Signed time averages retain arbitrarily large contact variance relative to the matched separated correlation. -/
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


open Columns

theorem variance_escape (g : Local p L) (live : 0 < (p.u 1).V) {M : ℝ} (hm : 0 < M)
    (c : ℕ → ℕ → ℝ) (u : ∀ᶠ n in atTop, unitWeight L n M (c n)) :
    Tendsto (fun n => Q (L.β n) (assembled L n (c n)) / ref L n) atTop atTop := by
  refine tendsto_atTop.2 fun C => ?_
  have w := (negligible_ref p L g live).const_mul (M*C)
  rw [mul_zero] at w
  filter_upwards [u,raw_live p L g live,L.fits 1 one_pos,w.eventually (gt_mem_nhds Noise.strictly)]
    with n a b t z
  have d := floor_avg L (by unfold side; omega) a
  have h : 0 < ref L n := mul_pos (pow_pos (size_pos L n) 2) b
  rw [le_div_iff₀ h]
  have sp : 0 < step L n := by unfold Probe.step; omega
  apply le_of_mul_le_mul_left _ (by positivity : 0 < M * (step L n:ℝ))
  linarith only [d,z]

#print axioms variance_escape
end Averages
end ObliqueWilson.Time.Staple.Radius
