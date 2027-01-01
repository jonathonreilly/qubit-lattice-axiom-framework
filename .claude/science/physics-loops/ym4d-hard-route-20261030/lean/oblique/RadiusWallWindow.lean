import RadiusWallMargin
import RadiusLinkTriangle

/-! All the spatial links in the test are based in a fixed set of at most 22 sites. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

def window (N : ℕ) : Finset (Site N) := sites 1 N ∪ sites 3 N

omit [NeZero N]
theorem count_window : (window N).card ≤ 22 :=
  (card_union_le _ _).trans (Nat.add_le_add (count_sites _) (count_sites _))

variable (i : Fin 4) (b : i = 1 ∨ i = 3)
include b

theorem in_window {x : Site N} (a : x ∈ sites i N) : x ∈ window N := by
  rcases b with rfl|rfl
  · exact mem_union_left _ a
  exact mem_union_right _ a

omit b in
theorem window_time {x : Site N} (a : x ∈ window N) : x 2 = 0 := by
  rcases mem_union.mp a with h|h
  · exact at_wall 1 (by decide) _ h
  exact at_wall 3 (by decide) _ h

theorem corners (s t : Bool) :
    (0:Site N) ∈ window N ∧ -(Pi.single i 1 : Site N) ∈ window N ∧
    -(Pi.single 0 1 : Site N) ∈ window N ∧ offset i s ∈ window N ∧
    offset 0 t ∈ window N ∧ offset i s - Pi.single 0 1 ∈ window N ∧
    offset 0 t - Pi.single i 1 ∈ window N := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> apply in_window i b <;>
    cases s <;> cases t <;> simp [sites]

variable {u : ℝ} (V : Field G N)
theorem close_face (s t : Bool)
    (h : ∀ x ∈ window N, ∀ k, Line.defect (V x k) ≤ u) :
    1 - traceAt i s t V ≤ 16*u := by
  obtain ⟨w,a,c,d,e,g,r⟩ := corners (N:=N) i b s t
  have z (x : Site N) (k : Fin 4) (v : Bool) (m : x ∈ window N)
      (l : x - Pi.single k 1 ∈ window N) : Line.defect (Shear.edge V x k v) ≤ u := by
    cases v
    · simpa only [Shear.edge,Bool.false_eq_true,↓reduceIte,Line.defect_inv] using h _ l k
    exact h _ m k
  apply (Line.defect_four (Shear.edge V 0 i s) (Shear.edge V (offset i s) 0 t)
    (Shear.edge V (offset 0 t) i s) (Shear.edge V 0 0 t)).trans
  linarith only [z _ i s w (by simpa using a),z _ 0 t d g,z _ i s e r,z _ 0 t w (by simpa using c)]

#print axioms count_window
#print axioms window_time
#print axioms corners
#print axioms close_face
end Surface
end ObliqueWilson.Time.Staple.Radius
