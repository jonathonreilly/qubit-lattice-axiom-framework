import RadiusRotation

/-! For the more responsive of two inverse rotations the
diagonal cost is at most 24 times the measured gain. This also
works if an arbitrary function outside the site has been added. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

omit [NeZero N] in
theorem exterior {g : Obs G N} (h : Response.outside p g) : Screen.jump β p i g = 0 := by
  have a : moved β p i g = g := by
    ext U
    exact (h U _ (unchanged _ _ _ _ _ U)).symm
  rw [Screen.jump,a,sub_self]

omit [NeZero N] in
theorem offset {v : Obs G N} (h : Response.outside p (v-f)) :
    Screen.jump β p i v = Screen.jump β p i f := by
  have e := exterior β p i h
  rw [Screen.jump,show moved β p i (v-f) = moved β p i v - moved β p i f from rfl] at e
  unfold Screen.jump
  linear_combination (norm:=abel) e

theorem best (a : mode β p i f) {v : Obs G N} (e : Response.outside p (v-f)) :
    ∃ k : Move, gapStep β ^ 2 * Q β f ≤ Q β (Screen.jump β p k v) ∧
      diagonal β p k (Screen.jump β p k v) ≤ 24 * Q β (Screen.jump β p k v) := by
  have d (k) (u : mode β p k f) (l :
      Q β (Screen.jump β p (Screen.reverse k) f) ≤ Q β (Screen.jump β p k f)) :
      gapStep β ^ 2 * Q β f ≤ Q β (Screen.jump β p k v) ∧
      diagonal β p k (Screen.jump β p k v) ≤ 24 * Q β (Screen.jump β p k v) := by
    rw [offset β p k e]
    refine ⟨?_,cheap β p k u l⟩
    have z : Screen.jump β p k f + Screen.jump β p (Screen.reverse k) f =
        (2*gapStep β) • f := by
      rw [Screen.jump,Screen.jump,sub_add_sub_comm,show _ + _ = _ from u,
        gapStep,mul_sub,mul_one,sub_smul,two_smul]
    have r : Q β (Screen.jump β p k f + Screen.jump β p (Screen.reverse k) f) ≤
        4 * Q β (Screen.jump β p k f) :=
      (Response.two (law G N β) _ _ (a:=Q β (Screen.jump β p k f)) le_rfl l).1
    rw [z,scaleQ] at r
    linarith only [r]
  rcases le_total (Q β (Screen.jump β p (Screen.reverse i) f))
      (Q β (Screen.jump β p i f)) with l|l
  · exact ⟨i,d i a l⟩
  refine ⟨Screen.reverse i,d _ ?_ ?_⟩
  · rw [mode,reverse_twice,add_comm]
    exact a
  rwa [reverse_twice]

#print axioms exterior
#print axioms offset
#print axioms best
end Spatial
end ObliqueWilson.Time.Staple.Radius
