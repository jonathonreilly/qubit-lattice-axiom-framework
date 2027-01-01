import ArmDegreeTest

/-! The single-lag test on the original SU(2) lattice uses an
upper residual at one height. The reference is the exact
first lag. No lower trial or other lag is needed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable (L : Mesh)

def TrialAt (C : ℝ) (r j n : ℕ) :=
  ∃ A : Slab (side L n), A.a = 5 ∧ A.opposed ∧
    ∃ v : Site (side L n) → Obs G (side L n),
      Centered (L.β n) (Information.both A) v ∧
      multiplier r j * Q (L.β n) (placedStress L n j - ∑ x, v x) ≤ C * readings L n 0

def Trials (r : ℕ) : Prop := ∃ C : ℝ, ∃ᶠ j in atTop, ∃ᶠ n in atTop, TrialAt L C r j n

theorem trial_iff {C : ℝ} {r j n : ℕ} (room : Ready L j n) :
    TrialAt L C r j n ↔
      multiplier r j * lag L (Circle.localBlock L) n (2^j) ≤ C * lag L (Circle.localBlock L) n 1 := by
  have z : lag L (Circle.localBlock L) n 1 = readings L n 0 := by simp [readings]
  rw [z]
  constructor
  · rintro ⟨A,l,o,v,c,e⟩
    let D := Information.both A
    let f := placedStress L n j
    let g := D.given ct (L.β n) f
    have h : Bracket (L.β n) D f (2 * bil (L.β n) g f - Q (L.β n) g)
        (Q (L.β n) (f - ∑ x, v x)) := ⟨v,g,c,project_kept _ _ _ _ _,rfl,rfl⟩
    have b := (bounds _ _ h).2
    rw [show D = Information.both A from rfl,show f = placedStress L n j from rfl,
      predict L room A l o le_rfl] at b
    exact (mul_le_mul_of_nonneg_left b (by unfold multiplier; positivity)).trans e
  intro h
  obtain ⟨A,l,o,u⟩ := attained L room
  obtain ⟨v,_,c,_,_,b⟩ := u j le_rfl
  refine ⟨A,l,o,v,c,?_⟩
  rw [← b]
  exact h

theorem trials_iff (r : ℕ) : Trials L r ↔ Occasional L (Circle.localBlock L) r := by
  constructor
  · rintro ⟨C,t⟩
    refine ⟨C,t.mono fun j hj => ?_⟩
    exact (hj.and_eventually (room_all L j)).mono fun _ b => (trial_iff L b.2).mp b.1
  rintro ⟨C,t⟩
  refine ⟨C,t.mono fun j hj => ?_⟩
  exact (hj.and_eventually (room_all L j)).mono fun _ b => (trial_iff L b.2).mpr b.1

#print axioms trial_iff
#print axioms trials_iff
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
