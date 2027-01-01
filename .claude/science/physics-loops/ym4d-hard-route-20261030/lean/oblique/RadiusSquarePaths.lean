import RadiusSharedEdges

/-! The two exceptional based holonomies. The time link is traversed backwards at the base of the electric loop. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def carry (U : Field G N) (x : Site N) (a : Fin 4) : G.Carrier :=
  (U x 2)⁻¹ * U x a * U (x + axisAt N a) 2

def electricWord (U : Field G N) (u : G.Carrier) : G.Carrier :=
  (U 0 2)⁻¹ * u * (U 0 1 * U (axisAt N 1) 2) * (above U 0 1)⁻¹

def magneticWord (U : Field G N) (t : G.Carrier) : G.Carrier :=
  above U 0 0 * (t * above U (axisAt N 0) 1) * (above U (axisAt N 1) 0)⁻¹ * (above U 0 1)⁻¹

variable (U : Field G N) (i j k u t : G.Carrier)
  (hn : 4 ≤ N)

include hn
omit [NeZero N]

theorem electric_face :
    plaquette (above (twist U i j k u t)) 2 1 false true = electricWord U u := by
  have l : axisAt N 2 + offset (N:=N) 2 false = 0 := by
    simp [axisAt,offset,Pi.single_neg]
  rw [plaquette,base_b U i j k u t hn 1 (Or.inl rfl),
    steady_edge U i j k u t _ 2 (by decide) (by decide),
    steady_edge U i j k u t _ 2 (by decide) (by decide)]
  rw [at_upper U 0 2,at_upper _ (offset 2 false),at_upper U (offset 1 true)]
  simp only [l,Shear.edge,↓reduceIte,Bool.false_eq_true,add_zero,axisAt,sub_self,
    add_sub_cancel_left,inv_inv,(bottom U i j k u t hn).2.2.2]
  simp [electricWord,axisAt,offset,mul_assoc]

theorem magnetic_face :
    plaquette (above (twist U i j k u t)) 0 1 true true = magneticWord U t := by
  have h : (axisAt N 2 + axisAt N 0) 2 = 1 := by simp [axisAt]
  rw [plaquette,base_b U i j k u t hn 1 (Or.inl rfl),
    dir_zero U i j k u t hn 0 rfl,dir_zero U i j k u t hn _ (by simp [offset])]
  rw [at_upper _ (offset 0 true)]
  change above U 0 0 * twist U i j k u t (axisAt N 2 + axisAt N 0) 1 *
    (above U (axisAt N 1) 0)⁻¹ * (above U 0 1)⁻¹ = _
  rw [raised U i j k u t hn h,if_pos ⟨rfl,rfl⟩]
  rfl

#print axioms electric_face
#print axioms magnetic_face
end Tube
end ObliqueWilson.Time.Staple.Radius
