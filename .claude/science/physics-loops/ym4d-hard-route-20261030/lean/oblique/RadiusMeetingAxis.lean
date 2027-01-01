import RadiusMeetingCompare

/-! On a rotating axis, domination by the first energy moment transfers a strictly positive measured edge. -/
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

open StressCharge Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant

theorem from_measured {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
    (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)
    {m : ℝ} (mp : 0 < m) (e : FaceEdge.Edge p m) : Gap A := by
  by_contra low
  have h := growth p J (r:=1) le_rfl (by omega) upper low
  obtain ⟨j,d,f⟩ := ((h.eventually_gt_atTop 1).and
    (cooling p mp (e.mono fun _ a _ => a) one_pos)).exists
  rw [payment_eq] at d
  exact d.not_ge ((mul_le_mul_of_nonneg_right (multiplier_le 1 j) (p.u (R j)).bounds.1).trans f.le)

#print axioms from_measured
end Channel
end ObliqueWilson.Time.Staple.Radius
