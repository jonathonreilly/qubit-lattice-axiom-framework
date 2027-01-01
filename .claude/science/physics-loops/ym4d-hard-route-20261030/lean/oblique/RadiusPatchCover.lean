import RadiusPatch

/-! Every spatial link needed for the test occurs at a marked crossing. -/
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

omit [NeZero N] in
theorem lateral_exists (x : Site N) {i : Fin 4} (ne : i ≠ 2) :
    ∃ p : Face N, p.val.1 = x ∧ LinkMirror.temporal p ∧ lateral p = i := by
  rcases lt_or_gt_of_ne ne with h|h
  · exact ⟨⟨(x,i,2),h⟩,rfl,Or.inr rfl,if_neg ne⟩
  exact ⟨⟨(x,2,i),h⟩,rfl,Or.inl rfl,if_pos rfl⟩

include per size
theorem available {x : Site N} {i : Fin 4} (m : x ∈ tips N)
    (z : x 2 = 0) (ne : i ≠ 2) (j : Fin 4) :
    ∃ l, selected B (marks N) l = fun U => coord (U x i) j := by
  obtain ⟨p,w,h,r⟩ := lateral_exists (flipSite x) ne
  have e : (p.val.1 2).val = N - 1 := by rw [w,time_val,z,ZMod.val_zero,Nat.sub_zero]
  have c : crosses B p := ⟨h,Or.inr (by omega)⟩
  have k : first B p.val.1 = x := by
    rw [first,if_neg (by omega),w,flip_twice]
  have b : (p,j) ∈ marks N :=
    mem_filter.mpr ⟨mem_univ _,by change flipSite p.val.1 ∈ tips N; rwa [w,flip_twice]⟩
  refine ⟨(p,j),?_⟩
  funext U
  simp only [selected,b,↓reduceIte,X,c,k,r]

theorem covers_patch (p : Face N) (h : p ∈ patch N) :
    covers (selected B (marks N)) p := by
  classical
  obtain ⟨x,z,t⟩ := (mem_filter.mp h).2
  have i : p.val.2.1 ≠ 2 := fun a => t (Or.inl a)
  have j : p.val.2.2 ≠ 2 := fun a => t (Or.inr a)
  exact ⟨available per size (self_tip x) z i,
    available per size (step_tip x _) (by simp [axisAt,Ne.symm i,z]) j,
    available per size (step_tip x _) (by simp [axisAt,Ne.symm j,z]) i,
    available per size (self_tip x) z j⟩


#print axioms lateral_exists
#print axioms available
#print axioms covers_patch
end Seam
end ObliqueWilson.Time.Staple.Radius
