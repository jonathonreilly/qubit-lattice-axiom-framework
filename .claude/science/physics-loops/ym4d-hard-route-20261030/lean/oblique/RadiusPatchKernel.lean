import RadiusPatchAction

/-! The reflected half and the unmarked coupling do not see a change of one of the three bottom links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (hx : x ∈ origins N) (z : x 2 = 0) (l : a < 2) (e : singleAt x a U V)

include per size z e
theorem single_other (y : Site N) (i : Fin 4) (m : active B y i) :
    J U y i = J V y i := by
  apply LinkMirror.outside per m
  intro p j n
  apply e
  rintro ⟨rfl,_⟩
  apply n
  simp only [LinkMirror.active,z,ZMod.val_zero]
  constructor <;> intros <;> omega

include hx
theorem single_unmarked (q : Face N × Fin 4) :
    selected B (marks N)ᶜ q U = selected B (marks N)ᶜ q V := by
  by_cases r : q ∈ (marks N)ᶜ
  · simp only [selected,r,↓reduceIte]
    by_cases m : crosses B q.1
    · have n : first B q.1.val.1 ≠ x := by
        intro t
        unfold first at t
        split at t
        next w =>
          have s := m.2
          unfold LinkMirror.seam at s
          have d : (q.1.val.1 2).val = 0 := by rw [t,z,ZMod.val_zero]
          omega
        next =>
          exact mem_compl.mp r (mem_filter.mpr ⟨mem_univ _,t.symm ▸ self_tip (self_stem hx)⟩)
      simp only [X,m,↓reduceIte,e _ _ (fun k => n k.1)]
    simp only [X,m,↓reduceIte]
  simp only [selected,r,↓reduceIte]

theorem single_kernel :
    coupling (selected B (marks N)ᶜ) U = coupling (selected B (marks N)ᶜ) V := by
  apply sum_congr rfl
  intro q _
  rw [single_unmarked per size hx z e q,
    (selected_upper per (marks N)ᶜ q).h _ _ (single_other per size z e)]

include l
theorem single_reduced :
    reduced β B (marks N) U * Real.exp (-β * (sheet U + throughTime U x a)) =
    reduced β B (marks N) V * Real.exp (-β * (sheet V + throughTime V x a)) := by
  have h := single_half per size hx z l e
  have f := part_reads B _ _ (single_other per size z e)
  unfold reduced Seam.extend twoSides
  rw [single_kernel per size hx z e,f]
  simp only [← Real.exp_add]
  apply congrArg Real.exp
  linear_combination -β * h


#print axioms single_other
#print axioms single_unmarked
#print axioms single_kernel
#print axioms single_reduced
end Seam
end ObliqueWilson.Time.Staple.Radius
