import RadiusLinkSeries

/-! The reflection carries the family of fixed
links to itself. On either cut it exchanges the two ends
of each crossing link. -/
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

omit [NeZero N] in
theorem flip_twice (x : Site N) : flipSite (flipSite x) = x := by
  simp [flipSite,Time.back]

omit [NeZero N] in
theorem flip_shift (x : Site N) :
    flipSite (x - Pi.single 2 1) = flipSite x + Pi.single 2 1 := by
  simp [flipSite,Time.back]

theorem seam_flip (per : N = 2*B) (x : Site N) :
    seam B (flipSite x - Pi.single 2 1) ↔ seam B x := by
  have := (x 2).val_lt
  simp only [seam,back_val]
  split <;> omega

theorem commute (per : N = 2*B) (U : Field G N) :
    J (fixLinks B U) = fixLinks B (J U) := by
  funext x i
  by_cases h : i = 2
  · by_cases k : seam B x <;>
      simp [at_link,fixLinks,mix,keep,h,seam_flip per,k]
  simp [at_link,fixLinks,mix,keep,h]

theorem exchange (per : N = 2*B) (x : Site N) (h : seam B x) :
    flipSite x = x + Pi.single 2 1 := by
  have eq : (flipSite x - Pi.single 2 1 : Site N) = x := by
    funext i
    by_cases t : i = 2
    · subst i
      apply ZMod.val_injective N
      rw [back_val]
      unfold seam at h
      split <;> omega
    simp [flipSite,Time.rev,t]
  exact sub_eq_iff_eq_add.mp eq

theorem frozen (per : N = 2*B) (x : Site N) (h : seam B x) (U : Field G N) :
    fixLinks B U x 2 = 1 ∧ J (fixLinks B U) x 2 = 1 := by
  rw [commute per]
  simp [fixLinks,mix,keep,h]

#print axioms flip_twice
#print axioms flip_shift
#print axioms seam_flip
#print axioms commute
#print axioms exchange
#print axioms frozen
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
