import RadiusLagThree

/-! A fixed set of boundary faces. Its translates and the raw slot count are independent of the volume up to collisions. -/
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

def origins (N : ℕ) : Finset (Site N) := {0, axisAt N 0, axisAt N 1}
def stems (N : ℕ) := (origins N).biUnion Local.src
def tips (N : ℕ) := (stems N).biUnion Local.dst

open scoped Classical in
def patch (N : ℕ) [NeZero N] := univ.filter fun p : Face N =>
  p.val.1 ∈ stems N ∧ p.val.1 2 = 0 ∧ ¬LinkMirror.temporal p

def marks (N : ℕ) [NeZero N] : Slots N :=
  univ.filter fun i => flipSite i.1.val.1 ∈ tips N

omit [NeZero N] in
theorem self_stem {x : Site N} (h : x ∈ origins N) : x ∈ stems N :=
  mem_biUnion.mpr ⟨x,h,mem_insert_self _ _⟩

omit [NeZero N] in
theorem self_tip {x : Site N} (h : x ∈ stems N) : x ∈ tips N :=
  mem_biUnion.mpr ⟨x,h,mem_insert_self _ _⟩

omit [NeZero N] in
theorem step_tip {x : Site N} (h : x ∈ stems N) (i : Fin 4) : x + axisAt N i ∈ tips N :=
  mem_biUnion.mpr ⟨x,h,mem_insert_of_mem (mem_image_of_mem _ (mem_univ i))⟩

variable (N)
omit [NeZero N] in
theorem count_stems : (stems N).card ≤ 15 := by
  have a : (origins N).card ≤ 3 :=
    (card_insert_le _ _).trans (Nat.add_le_add_right ((card_insert_le _ _).trans
      (Nat.add_le_add_right (card_singleton _).le 1)) 1)
  exact count_union a count_src

theorem count_patch : (patch N).card ≤ 240 := by
  classical
  let s := stems N ×ˢ (univ : Finset (Fin 4 × Fin 4))
  have h : (patch N).card ≤ s.card := by
    apply card_le_card_of_injOn Subtype.val
    · exact fun x hx => mem_product.mpr ⟨(mem_filter.mp hx).2.1,mem_univ _⟩
    · exact Subtype.val_injective.injOn
  unfold s at h
  rw [card_product,card_univ,Fintype.card_prod,Fintype.card_fin] at h
  exact h.trans (Nat.mul_le_mul_right _ (count_stems N))

theorem count_marks : (marks N).card ≤ 4800 := by
  let s := tips N ×ˢ (univ : Finset ((Fin 4 × Fin 4) × Fin 4))
  have h : (marks N).card ≤ s.card := by
    apply card_le_card_of_injOn (fun i => (flipSite i.1.val.1,i.1.val.2,i.2))
    · exact fun x hx => mem_product.mpr ⟨(mem_filter.mp hx).2,mem_univ _⟩
    intro i _ j _ e
    obtain ⟨x,y,z⟩ := Prod.mk.inj e |>.imp_right Prod.mk.inj
    have a := congrArg flipSite x
    rw [flip_twice,flip_twice] at a
    exact Prod.ext (Subtype.ext (Prod.ext a y)) z
  unfold s at h
  simp only [card_product,card_univ,Fintype.card_prod,Fintype.card_fin] at h
  exact h.trans (Nat.mul_le_mul_right _ (show (tips N).card ≤ 75 from
    count_union (count_stems N) count_dst))


#print axioms count_stems
#print axioms count_patch
#print axioms count_marks
end Seam
end ObliqueWilson.Time.Staple.Radius
