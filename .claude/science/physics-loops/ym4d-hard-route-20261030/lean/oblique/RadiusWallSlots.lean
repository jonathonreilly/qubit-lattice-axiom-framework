import RadiusWallMass

/-! Select only crossing coordinates above the local window, uniformly in the volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open Seam Spatial.Spin
def slots (N : ℕ) [NeZero N] : Slots N :=
  univ.filter fun i => flipSite i.1.val.1 ∈ window N

theorem count_selected (D : Finset (Site N)) :
    (univ.filter (fun i : Face N × Fin 4 => flipSite i.1.val.1 ∈ D)).card ≤ D.card * 64 := by
  let s := D ×ˢ (univ : Finset ((Fin 4 × Fin 4) × Fin 4))
  have h : (univ.filter (fun i : Face N × Fin 4 => flipSite i.1.val.1 ∈ D)).card ≤ s.card := by
    apply card_le_card_of_injOn (fun i => (flipSite i.1.val.1,i.1.val.2,i.2))
    · intro i hi
      have a : flipSite i.1.val.1 ∈ D := (mem_filter.mp hi).2
      exact mem_product.mpr ⟨a,mem_univ _⟩
    intro i _ j _ e
    obtain ⟨x,y,z⟩ := Prod.mk.inj e |>.imp_right Prod.mk.inj
    have a := congrArg flipSite x
    rw [flip_twice,flip_twice] at a
    exact Prod.ext (Subtype.ext (Prod.ext a y)) z
  simp only [s,card_product,card_univ,Fintype.card_prod,Fintype.card_fin] at h
  exact h

theorem count_slots : (slots N).card ≤ 1408 := by
  exact (count_selected (window N)).trans (Nat.mul_le_mul_right 64 (count_window (N:=N)))

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

include per size
theorem slot {x : Site N} {i : Fin 4} (m : x ∈ window N)
    (ne : i ≠ 2) (j : Fin 4) :
    ∃ l, selected B (slots N) l = fun U => coord (U x i) j := by
  obtain ⟨p,w,h,r⟩ := lateral_exists (flipSite x) ne
  have e : (p.val.1 2).val = N - 1 := by
    rw [w,time_val,window_time m,ZMod.val_zero,Nat.sub_zero]
  have c : crosses B p := ⟨h,Or.inr (by omega)⟩
  have k : first B p.val.1 = x := by
    rw [first,if_neg (by omega),w,flip_twice]
  have b : (p,j) ∈ slots N :=
    mem_filter.mpr ⟨mem_univ _,by change flipSite p.val.1 ∈ window N; rwa [w,flip_twice]⟩
  refine ⟨(p,j),?_⟩
  funext U
  simp only [selected,b,↓reduceIte,X,c,k,r]

theorem edge_letter (x : Site N) (i : Fin 4) (s : Bool)
    (a : x ∈ window N) (b : x-Pi.single i 1 ∈ window N) (h : i ≠ 2) :
    Letter B (selected B (slots N)) 1 (4^4) (fun U => Shear.edge U x i s) := by
  have u := selected_upper per (slots N)
  cases s
  · exact (as_letter (g:=fun U => U (x-Pi.single i 1) i) u (slot per size b h)).inverse
  exact as_letter (g:=fun U => U x i) u (slot per size a h)

#print axioms count_selected
#print axioms count_slots
#print axioms slot
#print axioms edge_letter
end Surface
end ObliqueWilson.Time.Staple.Radius
