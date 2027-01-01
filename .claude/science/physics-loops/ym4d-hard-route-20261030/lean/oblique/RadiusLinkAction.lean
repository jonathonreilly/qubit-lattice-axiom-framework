import RadiusSeamField

/-! Exact action identity on the box with crossing links
fixed to the identity. Constants are included in the two halves. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ}

theorem one_face (per : N = 2*B) (p : Face N) (U : Field G N) :
    share B p (fixLinks B U) + share B (flipFace p) (J (fixLinks B U)) =
      YangMills.Wilson.energy G (fixLinks B U) p +
        ∑ j, X B (p,j) U * X B (p,j) (J U) := by
  by_cases h : crosses B p
  · simp only [share,h,(across per p).mpr h,↓reduceIte,X]
    rw [across_trace per p h,dot_first B _ _ (spatial p)]
    ring
  have k := mt (across per p).mp h
  simp only [share,h,k,↓reduceIte,X,zero_mul,sum_const_zero,add_zero,
    energy_flip,face_twice,partition per p h]
  split_ifs <;> simp

theorem action_split (per : N = 2*B) (U : Field G N) :
    half B U + half B (J U) = action G (fixLinks B U) + coupling (X B) U := by
  let σ : Equiv.Perm (Face N) := ⟨flipFace,flipFace,face_twice,face_twice⟩
  rw [← ignored per (part_reads B) U,← ignored per (part_reads B) (J U),← commute per]
  unfold half action coupling
  rw [← Equiv.sum_comp σ (fun p => share B p (J (fixLinks B U))),Fintype.sum_prod_type,
    ← sum_add_distrib,← sum_add_distrib]
  exact sum_congr rfl fun p _ => one_face per p U

theorem factor_weight (per : N = 2*B) (U : Field G N) :
    weight β (fixLinks B U) =
      Real.exp (β * coupling (X B) U) * Real.exp (-β * half B U) * Real.exp (-β * half B (J U)) := by
  rw [weight,← Real.exp_add,← Real.exp_add]
  apply congrArg Real.exp
  rw [show action G (fixLinks B U) = half B U + half B (J U) - coupling (X B) U from
    (eq_sub_iff_add_eq).mpr (action_split per U).symm]
  ring

#print axioms one_face
#print axioms action_split
#print axioms factor_weight
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
