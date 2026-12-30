import WilsonSliceAmplify
import WilsonScreenGradient

/-!
Successive local forces. At each step use the optimal real multiple
of the sum of forces. A zero denominator makes the step inert.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response Response.Screen Overlap.Two
attribute [local instance] Response.countable Response.prob

structure Sweep {N : ℕ} [NeZero N] (w : Shift N) where
  D : Finset (Face N)
  I : Face N → Move
  sep : spaced D
  away : ∀ p ∈ D, w.inner.depth.r p.val.1 < 3

namespace Sweep
variable {N : ℕ} [NeZero N] {w : Shift N} (j : Sweep w) (β : ℝ)
  (f : Obs G N)

def slope := firstEnergy β j.D j.I f
def price := expense β j.D j.I f + secondEnergy β j.D j.I f
def direction := Screen.vector β j.D j.I f
def saving := j.slope β f ^ 2 / j.price β f

def update := f - (j.slope β f / j.price β f) • j.direction β f

theorem cost : test (law G N β) (j.direction β f) (j.direction β f) = j.price β f :=
  exact_cost β j.D j.I f j.sep

theorem pairing : test (law G N β) (j.direction β f) f = j.slope β f := by
  have h := response β j.D j.I f (g := 0) (fun _ _ _ _ _ => rfl)
  rw [sub_zero] at h
  exact h

theorem decrease : energyOf β (j.update β f) + j.saving β f = energyOf β f := by
  let μ := law G N β
  let v := j.direction β f
  let a := j.slope β f / j.price β f
  change test μ (f-a • v) (f-a • v) + j.slope β f ^ 2 / j.price β f = test μ f f
  rw [map_sub,map_smul,symmetry μ (f-_) f,symmetry μ (f-_) v,map_sub,map_smul,map_sub,map_smul,
    symmetry μ f v,j.pairing,j.cost,smul_eq_mul,smul_eq_mul,smul_eq_mul]
  unfold a
  by_cases e : j.price β f = 0
  · simp [e]
  field_simp
  ring

theorem nonneg : 0 ≤ j.saving β f := by
  rw [saving,← cost]
  exact div_nonneg (sq_nonneg _) ((square (law G N β)).pos (j.direction β f))

theorem keep (g : Obs G N) (hg : w.inner.closed.reads g) :
    test (law G N β) g (j.update β f) = test (law G N β) g f := by
  have z : test (law G N β) g (j.direction β f) = 0 := by
    unfold direction Screen.vector
    rw [map_sum]
    apply sum_eq_zero
    intro p hp
    rw [symmetry]
    exact invisible β p _ f (outside_kept p w.inner.depth (tailMask 3) hg
      (by simp [tailMask,not_le.mpr (j.away p hp)]))
  rw [update,map_sub,map_smul,z,smul_zero,sub_zero]

#print axioms cost
#print axioms pairing
#print axioms decrease
#print axioms nonneg
#print axioms keep
end Sweep
end ObliqueWilson.Time.Shift
