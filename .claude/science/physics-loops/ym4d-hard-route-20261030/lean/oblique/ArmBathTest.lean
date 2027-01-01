import ArmMix

/-! Replace the unknown family of centered trials by a single
specified sequence of Wilson heat-bath updates. Exact attainment
at finite time is not required. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
variable (L : Mesh)
open Distant

theorem lag_of_mix {r : ℕ} (h : Mix L r) : Occasional L (Circle.localBlock L) r := by
  obtain ⟨C,t⟩ := h
  refine ⟨C,t.mono fun j hj => ?_⟩
  refine (hj.and_eventually (room_all L j)).mono fun n b => ?_
  simpa only [readings,pow_zero] using sufficient L b.1 b.2

theorem mix_of_lag {r : ℕ} (live : ∀ᶠ n in atTop, 0 < readings L n 0)
    (h : Occasional L (Circle.localBlock L) r) : Mix L r := by
  obtain ⟨C,t⟩ := h
  refine ⟨C+1,t.mono fun j hj => ?_⟩
  refine (hj.and_eventually ((room_all L j).and live)).mono fun n b => ?_
  exact reachable L b.2.1 b.2.2 (by simpa only [readings,pow_zero] using b.1)

theorem mix_iff_trials {r : ℕ} (live : ∀ᶠ n in atTop, 0 < readings L n 0) :
    Mix L r ↔ Trials L r := by
  rw [trials_iff]
  exact ⟨lag_of_mix L,mix_of_lag L live⟩

#print axioms lag_of_mix
#print axioms mix_of_lag
#print axioms mix_iff_trials
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
