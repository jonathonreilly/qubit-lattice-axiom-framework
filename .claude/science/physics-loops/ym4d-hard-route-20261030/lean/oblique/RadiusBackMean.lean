import RadiusBackEscape

/-! Equal weights on one physical unit of even times. Each spatial coordinate is fixed. -/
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

def equalWindow (n i : ℕ) : ℝ :=
  if i < step L n then 1 / (step L n:ℝ) else 0

theorem equal_weight : ∀ᶠ n in atTop, unitWeight L n 1 (equalWindow L n) := by
  filter_upwards [L.fits 1 one_pos] with n h
  have sp : 0 < step L n := by unfold Probe.step; omega
  refine ⟨range (step L n),range_mono (by unfold Probe.step; omega),by simp,?_⟩
  rw [sum_congr (f:=equalWindow L n) (s₂:=range (step L n)) (g:=fun _ => 1 / (step L n:ℝ)) rfl
    (fun i hi => if_pos (mem_range.mp hi)),sum_const,card_range,nsmul_eq_mul]
  field_simp

theorem line_escape (g : Local p L) (live : 0 < (p.u 1).V) :
    Tendsto (fun n => Q (L.β n) (assembled L n (equalWindow L n)) / ref L n) atTop atTop :=
  variance_escape p L g live one_pos _ (equal_weight L)

#print axioms equal_weight
#print axioms line_escape
end Averages
end ObliqueWilson.Time.Staple.Radius
