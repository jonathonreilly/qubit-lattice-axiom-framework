import RadiusMeetingLate

/-! Recover the closed measured edge from the open interval of finite rates. The rate at the endpoint need not pass on any finite lattice. -/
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


theorem edge_closed {m : ℝ} (mp : 0 < m)
    (e : ∀ s, 0 < s → s < m → FaceEdge.Edge p s) : FaceEdge.Edge p m := by
  apply measured_of_sparse p (C:=exp m * (p.u 1).V)
  apply Eventually.frequently
  filter_upwards [eventually_gt_atTop 1] with t a
  have h : Tendsto (fun s : ℝ => s) (𝓝[<] m) (𝓝 m) := nhdsWithin_le_nhds
  apply le_of_tendsto_of_tendsto (((Real.continuous_exp.tendsto _).comp (h.const_mul t)).mul_const (p.u t).V)
    (((Real.continuous_exp.tendsto _).comp h).mul_const (p.u 1).V)
  filter_upwards [h.eventually (lt_mem_nhds mp),self_mem_nhdsWithin] with s z r
  exact measured_budget p (e s z r) a

variable (g : Averages.Local p L) (v : ∀ t, 0 < t → 0 < (p.u t).V)
include g v

theorem sharp {m : ℝ} (mp : 0 < m) :
    FaceEdge.Edge p m ↔ ∀ s, 0 < s → s < m → late L s id := by
  constructor
  · intro edge s _ r j
    exact (drop_of_edge L p g v edge r (j+1) (by omega)).frequently.mono
      fun _ h => ⟨_,Nat.le_succ j,h⟩
  intro h
  exact edge_closed p mp fun s q r => edge_of_drop L p g v q.le (h s q r)

theorem sharp_fixed {m : ℝ} (mp : 0 < m) :
    FaceEdge.Edge p m ↔ ∀ s, 0 < s → s < m → ∀ k, 1 ≤ k → ∀ᶠ n in atTop, passes L s n k := by
  refine ⟨fun e _ _ s => drop_of_edge L p g v e s,fun f => (sharp L p g v mp).mpr ?_⟩
  intro s q r j
  exact (f s q r (j+1) (by omega)).frequently.mono fun _ h => ⟨_,Nat.le_succ j,h⟩

#print axioms edge_closed
#print axioms sharp
#print axioms sharp_fixed
end Channel
end ObliqueWilson.Time.Staple.Radius
