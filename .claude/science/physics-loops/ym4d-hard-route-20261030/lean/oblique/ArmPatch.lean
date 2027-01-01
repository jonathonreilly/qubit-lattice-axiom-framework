import ArmForce

/-! The magnetic weight and its correction are already on the near patch. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Tangent
variable (j : Fin 3) (i : Fin 4)
  (a : i ≠ 2) (b : i ≠ 0) (L : Slab N) (l : L.a = 5) {s : ℕ} (sp : 1 ≤ s)

include a b l sp in
theorem on_patch (x : Site N) (h : x ∈ sites i N) :
    (Patch.patch N s).has (Time.point 5+x) := by
  rw [Patch.patch_at]
  constructor
  · rw [Pi.add_apply,at_wall i a _ h,add_zero]
    exact point_time L l
  intro k hk
  rw [Pi.add_apply,Time.point,Pi.single_eq_of_ne hk,zero_add]
  have v : x k = 0 ∨ x k = 1 ∨ x k = -1 := by
    simp only [sites,mem_insert,mem_singleton] at h
    rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
      by_cases hi : k = i <;> by_cases hz : k = 0 <;>
      first | exact (b (hi.symm.trans hz)).elim | simp [offset,hi,hz,b,Ne.symm b]
  rcases v with v|v|v
  · exact ⟨0,0,by omega,by omega,by simp [v]⟩
  · exact ⟨1,0,sp,by omega,by simp [v]⟩
  · exact ⟨0,1,by omega,sp,by simp [v]⟩

set_option maxHeartbeats 600000 in
include a b l sp in
theorem weights :
    (Patch.patch N s).reads (tr (Time.point 5) (mag j i N)) ∧
    (Patch.patch N s).reads (tr (Time.point 5) (slope j i N)) := by
  have w (U V : Field G N) (x : Site N) (h : x ∈ sites i N) :
      Fold.move (Time.point 5) ((Patch.patch N s).join U V) x = Fold.move (Time.point 5) U x :=
    if_pos (on_patch i a b L l sp x h)
  constructor
  · intro U V
    change mag j i N (Fold.move (Time.point 5) ((Patch.patch N s).join U V)) =
      mag j i N (Fold.move (Time.point 5) U)
    exact mag_local j i (w U V)
  intro U V
  change slope j i N (Fold.move (Time.point 5) ((Patch.patch N s).join U V)) =
    slope j i N (Fold.move (Time.point 5) U)
  have r (t) : mag j i N (act unit j i t (Fold.move (Time.point 5)
      ((Patch.patch N s).join U V))) = mag j i N (act unit j i t (Fold.move (Time.point 5) U)) := by
    apply mag_local
    intro x hx
    funext k
    simp only [act,changeLinks,w U V x hx]
  exact congrArg₂ (fun u v : ℝ => (u-v)/2) (r true) (r false)

set_option maxHeartbeats 600000 in
include a b l in
theorem corrected_bound (bp : 1 ≤ β) (op : L.opposed)
    {q : ℕ} (large : 3 ≤ q) (fit : 2*q+3 < N) :
    Q β (residue β L (2*q+3) (tr (Time.point 5) (corrected β j i N))) ≤ cost β q := by
  let g := tr (Time.point 5) (mag j i N)
  let u := tr (Time.point 5) (slope j i N)
  let C := Patch.patch N (2*q+3)
  obtain ⟨hg,hu⟩ := weights j i a b L l (show 1 ≤ 2*q+3 by omega)
  have h : residue β L (2*q+3) u = 0 := by
    rw [projected β L l, Cylinder.self_given β _ _ hu,
      Cylinder.self_given β _ _ (C.reads_mono _ (Patch.contained _ L l) hu),sub_self]
  change Q β (residue β L (2*q+3) (force β j i N * g + u)) ≤ _
  rw [map_add,h,add_zero,residue_factor L l hg]
  have m (U) : |g U| ≤ 1 := mag_le j i _
  have z := Junction.multiply ct β (residue β L (2*q+3) (force β j i N)) g m
  rw [one_pow,one_mul] at z
  exact z.trans (force_bound β j i bp L l op large fit)

#print axioms on_patch
#print axioms weights
#print axioms corrected_bound
end Arm
end ObliqueWilson.Time.Shear.Ward
