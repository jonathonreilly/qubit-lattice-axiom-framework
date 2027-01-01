import RadiusMeetingUnit

/-! A single match on an open interval around one gives both sparse comparisons for every extracted profile. -/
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

variable (g : Averages.Local p L) (v : 0 < (p.u 1).V)
open Averages
variable {φ : ℕ → ℕ} {u : ℝ → ℝ} (inc : StrictMono φ) (lim : realizes L φ u)
include inc lim

include g v

theorem dyadic_eq (j : ℕ) (h : 1 < R j) : (p.u (R j)).V = (p.u 1).V * u (R j) := by
  have a : Averages.AtTime L (fun n => 2*height L n j) (R j) := by
    simpa only [Averages.AtTime,Nat.cast_mul,Nat.cast_ofNat] using Shear.Probe.physical L j
  exact tendsto_nhds_unique ((native_dyadic L p g v j).comp inc.tendsto_atTop)
    ((lim _ h _ a).const_mul _)

theorem from_local : compares p u := by
  have z : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have h : ∃ᶠ t : ℝ in atTop, (p.u t).V = (p.u 1).V * u t :=
    z.frequently (((z.eventually_gt_atTop 1).mono fun j e =>
      dyadic_eq L p g v inc lim j e).frequently)
  refine ⟨⟨_,v,h.mono fun _ d => d.le⟩,⟨_,inv_pos.mpr v,h.mono fun t d => ?_⟩⟩
  rw [d,inv_mul_cancel_left₀ v.ne']

#print axioms dyadic_eq
#print axioms from_local
end Channel
end ObliqueWilson.Time.Staple.Radius
