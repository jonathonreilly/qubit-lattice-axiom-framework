import RadiusPatchTouch

/-! After adding the spatial traces the only varying part of the half action is one vertical face. -/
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

def adjusted (B : ℕ) (q p : Face N) (U : Field G N) :=
  LinkMirror.share B p U + (if p ∈ patch N then traceFace p U else 0) +
    (if q = p then traceFace p U else 0)

theorem sum_adjusted (B : ℕ) (q : Face N) (U : Field G N) :
    ∑ p, adjusted B q p U = half B U + sheet U + traceFace q U := by
  simp only [adjusted,sum_add_distrib,LinkMirror.half,sheet,sum_ite_eq,mem_univ,↓reduceIte]
  rw [← sum_filter,filter_mem_eq_inter,univ_inter]

include size
theorem patch_share {p : Face N} (h : p ∈ patch N) (U : Field G N) :
    LinkMirror.share B p U = YangMills.Wilson.energy G U p := by
  classical
  have m := (mem_filter.mp h).2
  have c : ¬crosses B p := fun e => m.2.2 e.1
  rw [LinkMirror.share,if_neg c,if_pos (by rw [m.2.1,ZMod.val_zero]; omega)]

include per hx z l e
theorem single_adjusted (p : Face N) :
    adjusted B (vertical x l) p U = adjusted B (vertical x l) p V := by
  classical
  by_cases k : YangMills.Wilson.energy G U p = YangMills.Wilson.energy G V p
  · simp only [adjusted,LinkMirror.share,traceFace,k]
  have g : vertical x l ∉ patch N := fun w => (mem_filter.mp w).2.2.2 (Or.inr rfl)
  have t : (x 2).val < B := by rw [z,ZMod.val_zero]; omega
  have n : ¬crosses B (vertical x l) := by
    intro c
    have u : LinkMirror.seam B x := c.2
    unfold LinkMirror.seam at u
    rw [z,ZMod.val_zero] at u
    omega
  rcases touch_class (B:=B) hx z l p e k with b|rfl|b
  · have d : vertical x l ≠ p := fun r => g (r.symm ▸ b)
    simp only [adjusted,patch_share size b,b,↓reduceIte,d,traceFace]
    ring
  · have r : ((vertical x l).val.1 2).val < B := t
    simp only [adjusted,g,↓reduceIte,LinkMirror.share,n,r,traceFace]
    ring
  have d : vertical x l ≠ p := fun r => n (r.symm ▸ b)
  have m : p ∉ patch N := fun w => (mem_filter.mp w).2.2.2 b.1
  simp only [adjusted,LinkMirror.share,b,↓reduceIte,d,m]

theorem single_half :
    half B U + sheet U + throughTime U x a =
      half B V + sheet V + throughTime V x a := by
  have k := sum_congr (s₁:=univ) rfl (fun p _ => single_adjusted per size hx z l e p)
  rw [sum_adjusted,sum_adjusted] at k
  rw [temporal_trace U x a l,temporal_trace V x a l]
  exact k


#print axioms sum_adjusted
#print axioms patch_share
#print axioms single_adjusted
#print axioms single_half
end Seam
end ObliqueWilson.Time.Staple.Radius
