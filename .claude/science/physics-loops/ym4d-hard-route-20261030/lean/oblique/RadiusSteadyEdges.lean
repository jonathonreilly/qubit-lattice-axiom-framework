import RadiusFiveLinks

/-! All edges based in the upper clover except the two possible shared edges are unchanged. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

abbrev above (U : Field G N) := Fold.move (axisAt N 2) U
variable (U : Field G N) (i j k u t : G.Carrier)
  (hn : 4 ≤ N)

omit [NeZero N] in
theorem at_upper (x : Site N) (a : Fin 4) (s : Bool) :
    Shear.edge (above U) x a s = Shear.edge U (axisAt N 2 + x) a s := by
  simp [Shear.edge,above,Fold.move,← add_sub_assoc]

omit [NeZero N] in
theorem steady_edge (x : Site N) (a : Fin 4) (ha : a ≠ 0) (hb : a ≠ 1) (s : Bool) :
    Shear.edge (above (twist U i j k u t)) x a s = Shear.edge (above U) x a s := by
  rw [at_upper,at_upper]
  simp only [Shear.edge,fixed_link U i j k u t _ a ha hb]

include hn
omit [NeZero N]

theorem dir_zero (x : Site N) (hx : x 2 = 0) (s : Bool) :
    Shear.edge (above (twist U i j k u t)) x 0 s = Shear.edge (above U) x 0 s := by
  have h : (axisAt N 2+x) 2 = 1 := by simp [axisAt,hx]
  have g : (axisAt N 2+x-axisAt N 0) 2 = 1 := by simp [axisAt,hx]
  rw [at_upper,at_upper]
  cases s <;> simp [Shear.edge,raised U i j k u t hn h,raised U i j k u t hn g]

theorem dir_one_back (x : Site N) (hx : x 1 = 0) :
    Shear.edge (above (twist U i j k u t)) x 1 false = Shear.edge (above U) x 1 false := by
  let z := axisAt N 2 + x - axisAt N 1
  have h : z 1 ≠ 0 := by simpa [z,axisAt,hx] using z1 hn
  have e : z ≠ 0 := fun r => h (by rw [r]; rfl)
  have l : z ≠ axisAt N 0 := by intro r; apply h; rw [r]; simp [axisAt]
  have m : z ≠ axisAt N 2 + axisAt N 0 := by intro r; apply h; rw [r]; simp [axisAt]
  rw [at_upper,at_upper]
  change (twist U i j k u t z 1)⁻¹ = (U z 1)⁻¹
  simp [twist,turns,e,l,m]

theorem base_b (b : Fin 4) (hb : b = 1 ∨ b = 3) (v : Bool) :
    Shear.edge (above (twist U i j k u t)) 0 b v = Shear.edge (above U) 0 b v := by
  rcases hb with rfl|rfl
  · cases v
    · exact dir_one_back U i j k u t hn 0 rfl
    have h : axisAt N 2 ≠ axisAt N 2 + axisAt N 0 :=
      fun e => unit_ne hn 0 (add_left_cancel (by simpa only [add_zero] using e.symm :
        axisAt N 2 + axisAt N 0 = axisAt N 2 + 0))
    have g : axisAt N 2 2 = 1 := by simp [axisAt]
    rw [at_upper,at_upper]
    simp [Shear.edge,raised U i j k u t hn g,h]
  exact steady_edge U i j k u t _ _ (by decide) (by decide) _

#print axioms at_upper
#print axioms steady_edge
#print axioms dir_zero
#print axioms dir_one_back
#print axioms base_b
end Tube
end ObliqueWilson.Time.Staple.Radius
