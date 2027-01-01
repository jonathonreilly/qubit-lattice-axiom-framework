import ArmSpeed

/-! Use only the density extrema, site count, initial second
moment and reference lag to choose the number of updates.
It may be prohibitively large. -/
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

def clock (r j n : ℕ) := duration (L.β n) (placedStress L n j) (multiplier r j) (readings L n 0)

def ScheduledAt (C : ℝ) (r j n : ℕ) :=
  ∃ A : Slab (side L n), A.a = 5 ∧ A.opposed ∧
    multiplier r j * Q (L.β n)
      (run (L.β n) (Information.both A) (clock L r j n) (placedStress L n j)) ≤ C * readings L n 0

def Scheduled (r : ℕ) : Prop := ∃ C : ℝ, ∃ᶠ j in atTop, ∃ᶠ n in atTop, ScheduledAt L C r j n

theorem mix_of_schedule {r : ℕ} (h : Scheduled L r) : Mix L r := by
  obtain ⟨C,t⟩ := h
  refine ⟨C,t.mono fun j hj => hj.mono fun n b => ?_⟩
  obtain ⟨A,l,o,w⟩ := b
  exact ⟨A,l,o,clock L r j n,w⟩

theorem scheduled_of_mix {r : ℕ} (live : ∀ᶠ n in atTop, 0 < readings L n 0)
    (h : Mix L r) : Scheduled L r := by
  obtain ⟨C,t⟩ := h
  refine ⟨C+1,t.mono fun j hj => ?_⟩
  refine (hj.and_eventually ((room_all L j).and live)).mono fun n b => ?_
  have u := sufficient L b.1 b.2.1
  obtain ⟨A,l,o,_⟩ := b.1
  have w : 0 < multiplier r j := by have := R_pos j; unfold multiplier; positivity
  have k := timed (L.β n) (Information.both A) (placedStress L n j) w b.2.2
  rw [predict L b.2.1 A l o le_rfl] at k
  refine ⟨A,l,o,?_⟩
  unfold clock
  linarith only [u,k]

theorem schedule_iff {r : ℕ} (live : ∀ᶠ n in atTop, 0 < readings L n 0) :
    Scheduled L r ↔ Occasional L (Circle.localBlock L) r :=
  ⟨fun h => lag_of_mix L (mix_of_schedule L h),
    fun h => scheduled_of_mix L live (mix_of_lag L live h)⟩

#print axioms mix_of_schedule
#print axioms scheduled_of_mix
#print axioms schedule_iff
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
