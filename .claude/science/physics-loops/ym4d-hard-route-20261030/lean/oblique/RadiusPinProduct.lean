import RadiusPinExact

/-! The distinguished term is the contraction of two independently rotated unit frames, with both rotations entering as inverses. -/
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
variable (U : Field G N)

def electric := U 0 2 * U (axisAt N 2) 1 * (U (axisAt N 1) 2)⁻¹
def magnetic := U 0 0 * (U (axisAt N 0 - axisAt N 1) 1)⁻¹ * (U (-axisAt N 1) 0)⁻¹

theorem piece_prod (hn : 5 ≤ N) (p q : G.Carrier) :
    piece 0 1 true true true false (twoLinks U p q) =
      contraction (electric U * p⁻¹ * (U 0 1)⁻¹)
        (magnetic U * q⁻¹ * U (-axisAt N 1) 1) := by
  have z : axisAt N 1 ≠ 0 := unit_ne (by omega) _
  have a : (offset 1 false : Site N) = -axisAt N 1 := by simp [offset,axisAt,Pi.single_neg]
  have b : (offset 1 true : Site N) = axisAt N 1 := rfl
  have c : (offset 0 true : Site N) = axisAt N 0 := rfl
  have d : (offset 2 true : Site N) = axisAt N 2 := rfl
  simp only [piece,plaquette,Shear.edge,Fold.move,a,b,c,d,zero_add,zero_sub,
    Bool.false_eq_true,↓reduceIte]
  simp [twoLinks,electric,magnetic,axisAt,z,Ne.symm z,mul_assoc]

theorem picked (hn : 5 ≤ N) (d : Step) (i j : Fin 3) :
    change U (spin d i) (spin d j) (clover N) =
      -(d.y^2/4) * contraction (Noise.frame (electric U) (U 0 1)⁻¹ i.succ)
        (Noise.frame (magnetic U) (U (-axisAt N 1) 1) j.succ) := by
  refine (single_piece U (spin d i) (spin d j) hn).trans ?_
  have a (s t : Bool) : piece 0 1 true true true false
      (twoLinks U (spin d i s) (spin d j t)) =
      contraction (Noise.spun d i (electric U) (U 0 1)⁻¹ (!s))
        (Noise.spun d j (magnetic U) (U (-axisAt N 1) 1) (!t)) := by
    refine (piece_prod U hn (spin d i s) (spin d j t)).trans ?_
    have r (m : Fin 3) (b : Bool) (x y : SU) :
        x * (spin d m b)⁻¹ * y = Noise.spun d m x y (!b) :=
      congrArg (fun z : SU => x * z * y) (Response.inverse d m b)
    exact congrArg₂ contraction (r i s (electric U) (U 0 1)⁻¹)
      (r j t (magnetic U) (U (-axisAt N 1) 1))
  have k := Noise.mixed_contract d i j (electric U) (U 0 1)⁻¹
    (magnetic U) (U (-axisAt N 1) 1)
  unfold Noise.delta at k
  simp only [change,Noise.delta,a,Bool.not_true,Bool.not_false]
  linear_combination -k / 16

#print axioms piece_prod
#print axioms picked
end Pin
end ObliqueWilson.Time.Staple.Radius
