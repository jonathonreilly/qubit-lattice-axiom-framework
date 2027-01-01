import RadiusResidualLinks

/-! A height-one modification affects neither the boundary kernel nor the spatial compensation. -/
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
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

variable (z : (x 2).val = 1) (e : singleAt x a U V)
include z e

theorem raised_sheet : sheet U = sheet V := by
  classical
  apply sum_congr rfl
  intro p m
  have h := (mem_filter.mp m).2
  unfold traceFace
  congr 1
  by_contra w
  obtain ⟨i,k,t⟩ := touch p e w
  have n : i ≠ 2 := by
    intro b
    apply h.2.2
    rcases k with k|k <;> simp [LinkMirror.temporal,k,b]
  rcases t with t|t <;> rw [← t] at z <;> simp [axisAt,h.2.1,Ne.symm n] at z

include per size
theorem raised_coupling :
    coupling (selected B (marks N)) U = coupling (selected B (marks N)) V := by
  apply sum_congr rfl
  intro q _
  have j : selected B (marks N) q (J U) = selected B (marks N) q (J V) := by
    apply (selected_upper per (marks N) q).h
    intro y i r
    apply LinkMirror.outside per r
    intro p k m
    apply e
    rintro ⟨rfl,_⟩
    exact m ⟨by omega, fun _ => by omega⟩
  rw [j]
  have r : X B q U = X B q V := by
    by_cases w : crosses B q.1
    · have n : first B q.1.val.1 ≠ x := by
        intro k
        have h := w.2
        unfold LinkMirror.seam at h
        rw [← k,first] at z
        split at z
        · omega
        rw [time_val] at z
        omega
      simp only [X,w,↓reduceIte,e _ _ (fun k => n k.1)]
    simp only [X,w,↓reduceIte]
  by_cases m : q ∈ marks N <;> simp [selected,m,r]

theorem raised_cost : |residual B U - residual B V| ≤ 22 := by
  have g : singleAt x a (fixLinks B U) (fixLinks B V) := by
    intro y i w
    simp only [fixLinks,mix,e _ _ w]
  have b := single_cost g
  have m := (abs_sub (panel U) (panel V)).trans (add_le_add (panel_bound U) (panel_bound V))
  unfold residual coreAction
  rw [raised_coupling per size z e,raised_sheet z e,abs_le]
  constructor <;> linarith only [abs_le.mp b,abs_le.mp m]


#print axioms raised_sheet
#print axioms raised_coupling
#print axioms raised_cost
end Seam
end ObliqueWilson.Time.Staple.Radius
