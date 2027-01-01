import RadiusPinAction

/-! All translates except the clover at the origin have vanishing mixed difference. At the origin the signed contribution has coefficient −1/16. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube
omit [NeZero N]
variable (U : Field G N) (p q : Bool → G.Carrier) (hn : 5 ≤ N)
include hn

theorem vanish_contrast (x : Site N) {b : Fin 4} (hb : b = 1 ∨ b = 3)
    (e : x ≠ 0 ∨ b ≠ 1) : contrast U p q x b = 0 := by
  have w (s t u v) := vanish_piece U p q hn x hb s t u v (by tauto)
  simp only [contrast,alt,w,sub_self,zero_div]

theorem remote {x : Site N} (e : x ≠ 0) : change U p q (tr x (clover N)) = 0 := by
  rw [clover_change,vanish_contrast U p q hn x (Or.inl rfl) (Or.inl e),
    vanish_contrast U p q hn x (Or.inr rfl) (Or.inl e),add_zero]

theorem single_piece :
    change U p q (clover N) = -change U p q (piece 0 1 true true true false)/16 := by
  have a (s t u v) :
      change U p q (piece 0 1 s t u v) =
        if s = true ∧ t = true ∧ u = true ∧ v = false then
          change U p q (piece 0 1 true true true false) else 0 := by
    split_ifs with h
    · rcases h with ⟨rfl,rfl,rfl,rfl⟩
      rfl
    exact vanish_piece U p q hn 0 (Or.inl rfl) s t u v (by tauto)
  rw [← tr_zero (clover N),clover_change,
    vanish_contrast U p q hn 0 (Or.inr rfl) (Or.inr (by decide)),add_zero]
  let z := change U p q (piece 0 1 true true true false)
  have k : (fun s t u v => change U p q (piece 0 1 s t u v)) =
      (fun s t u v => if s = true ∧ t = true ∧ u = true ∧ v = false then z else 0) :=
    funext fun s => funext fun t => funext fun u => funext fun v => a s t u v
  change (alt fun s t => alt ((fun s t u v => change U p q (piece 0 1 s t u v)) s t)) = -z/16
  rw [k]
  simp [alt]
  ring

#print axioms vanish_contrast
#print axioms remote
#print axioms single_piece
end Pin
end ObliqueWilson.Time.Staple.Radius
