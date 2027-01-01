import RadiusStripAxis

/-! Coordinate boxes on the periodic lattice. Adding a direction fills each new origin exactly once. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def box (N : ℕ) [NeZero N] (s : Finset (Fin 4)) : Finset (Site N) :=
  univ.filter (fun x => ∀ i ∉ s, x i = 0)

theorem mem_box {s : Finset (Fin 4)} {x : Site N} :
    x ∈ box N s ↔ ∀ i ∉ s, x i = 0 := by simp [box]

theorem box_empty (N : ℕ) [NeZero N] : box N ∅ = {0} := by
  ext x
  simp [mem_box,funext_iff]

theorem box_full (N : ℕ) [NeZero N] : box N univ = univ := by
  ext x
  simp [mem_box]

theorem box_step {s : Finset (Fin 4)} {j : Fin 4} (hj : j ∉ s) (g : Site N → ℝ) :
    (∑ t : ZMod N, ∑ x ∈ box N s, g (Pi.single j t + x)) = ∑ x ∈ box N (insert j s), g x := by
  rw [← sum_product']
  refine sum_bij' (fun (p : ZMod N × Site N) _ => Pi.single j p.1 + p.2)
    (fun (x : Site N) _ => (x j,x - Pi.single j (x j))) ?_ ?_ ?_ ?_ ?_
  · intro p hp
    apply mem_box.mpr
    intro i hi
    have a := not_or.mp (mt mem_insert.mpr hi)
    simp [a.1,mem_box.mp (mem_product.mp hp).2 i a.2]
  · intro x hx
    refine mem_product.mpr ⟨mem_univ _,mem_box.mpr ?_⟩
    intro i hi
    by_cases e : i = j
    · simp [e]
    simp [e,mem_box.mp hx i (by simp [e,hi])]
  · intro p hp
    have a := mem_box.mp (mem_product.mp hp).2 j hj
    simp [a]
  · intro x _
    exact add_sub_cancel _ _
  · exact fun _ _ => rfl

#print axioms box_empty
#print axioms box_full
#print axioms box_step
end Board
end ObliqueWilson.Time.Staple.Radius
