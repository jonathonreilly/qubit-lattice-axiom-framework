import RadiusWallGauge
import WilsonClosedLaw

/-! Only three adjacent slices enter the correction. A spatial mirror leaves the time coordinates of its inputs unchanged. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable (i : Fin 4) (j : Fin 3)

omit [NeZero N] in
theorem mirror_time (a : i ≠ 2) {U V : Field G N} (x : Site N)
    (e : ∀ y : Site N, y 2 = x 2 → U y = V y) : Ward.mirror i U x = Ward.mirror i V x := by
  funext k
  have r (l : Fin 4) : U (Columns.site i (Time.rev 0 (Columns.site i x))) l =
      V (Columns.site i (Time.rev 0 (Columns.site i x))) l := by
    rw [e _ (by simp [Columns.site,Time.rev,a])]
  have d (l : Fin 4) :
      U (Columns.site i (Time.rev 0 (Columns.site i x) - Pi.single 2 1)) l =
      V (Columns.site i (Time.rev 0 (Columns.site i x) - Pi.single 2 1)) l := by
    rw [e _ (by simp [Columns.site,Time.rev,a])]
  simp only [Ward.mirror,field,Time.reflect,invert,perm]
  split <;> simp only [r,d]

omit [NeZero N] in
theorem mirror_twice (U : Field G N) : Ward.mirror i (Ward.mirror i U) = U := by
  simp [Ward.mirror]

theorem corrected_near (a : i ≠ 2) : Columns.near (corrected β j i N) := by
  intro U V eq
  have e (x : Site N) (h : x ∈ hood i N) : U x = V x := by
    apply eq
    rcases mem_union.mp h with h|h
    · exact Local.Star.Closed.step_values h (fun x => x 2) rfl (by
        intro y k
        change (y + Pi.single k 1 : Site N) 2 = y 2 ∨ (y + Pi.single k 1 : Site N) 2 = y 2 + 1
        by_cases g : k = 2 <;> simp [g,Ne.symm])
    exact Or.inr (Or.inl (at_wall i a x h))
  suffices ∀ D : Finset (Site N), ∀ W : Field G N, (∀ x ∈ hood i N, W x = V x) →
      (∀ x ∉ D, W x = V x) → corrected β j i N W = corrected β j i N V from
    this univ U e (by simp)
  intro D
  induction D using Finset.induction_on with
  | empty =>
    intro W _ off
    rw [show W = V from funext fun x => off x (notMem_empty _)]
  | @insert x D _ ih =>
    intro W here off
    by_cases h : x ∈ hood i N
    · apply ih W here
      intro y n
      by_cases g : y = x
      · exact g.symm ▸ here x h
      exact off y (by simp [g,n])
    rw [localize β j i h (Local.put_off x W V)]
    apply ih
    · intro y t
      simp [Local.put,here y t]
    intro y n
    by_cases g : y = x
    · simp [Local.put,g]
    simp [Local.put,g,off y (by simp [g,n])]

#print axioms mirror_time
#print axioms mirror_twice
#print axioms corrected_near
end Surface
end ObliqueWilson.Time.Staple.Radius
