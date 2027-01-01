import RadiusWallRange

/-! An opposite-half test ignores the whole first slice. This kills the two orientations of the contact term. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

def ignores (f : Obs G N) :=
  ∀ U V : Field G N, (∀ x : Site N, x 2 ≠ 0 → U x = V x) → f U = f V

variable (hn : 2 ≤ N) (bp : 0 ≤ β) (e : ignores f)

include hn bp e
theorem kill (j : Fin 3) (i : Fin 4) (a : i ≠ 0) :
    bil β f (corrected β j i N) = 0 := by
  apply Ward.orthogonal β j i hn bp a
  intro u s U
  apply e
  intro x h
  have k : x ≠ 0 := fun p => h (by rw [p]; rfl)
  funext l
  simp [act,Information.Junction.changeLinks,k]

theorem kill_pair (j : Fin 3) (i : Fin 4) (b : i = 1 ∨ i = 3) :
    bil β f (contact β j i N) = 0 := by
  have a : i ≠ 0 := by rcases b with rfl|rfl <;> decide
  have d : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  let g : Obs G N := ⟨fun U => f (Ward.mirror i U),
    f.continuous.comp ((field_cont i).comp (Wall.rev_cont.comp (field_cont i)))⟩
  have t : ignores g := fun U V k => e _ _ (fun x hx =>
    mirror_time i d x (fun y s => k y (by rwa [s])))
  rw [contact,map_add,kill β hn bp e j i a,zero_add]
  change (∫ U, corrected β j i N (Ward.mirror i U) * f U ∂law G N β) = 0
  rw [← Ward.mirror_int β i (fun U => corrected β j i N (Ward.mirror i U) * f U)]
  simp only [mirror_twice]
  exact kill β hn bp t j i a

theorem replace_H (h : Band.invariant f) :
    bil β f (H β N) = (4*β) * bil β f (clover N) := by
  rw [H,project_bil β _ f h,decomposition,map_add,map_smul,map_sum]
  simp only [map_add,kill_pair β hn bp e _ 1 (Or.inl rfl),
    kill_pair β hn bp e _ 3 (Or.inr rfl),add_zero,sum_const_zero,smul_eq_mul]

#print axioms kill
#print axioms kill_pair
#print axioms replace_H
end Surface
end ObliqueWilson.Time.Staple.Radius
