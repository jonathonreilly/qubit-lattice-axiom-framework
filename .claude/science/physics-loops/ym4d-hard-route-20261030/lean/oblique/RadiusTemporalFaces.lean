import RadiusOrientedClover

/-! Transport across three adjacent Wilson faces, keeping the normalization of the action. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def loopTrace (U : Field G N) := τ (plaquette U 0 1 true true)

def throughTime (U : Field G N) (x : Site N) (a : Fin 4) :=
  G.normalizedRealTrace ((carry U x a)⁻¹ * above U x a)

def insertion (U : Field G N) :=
  loopTrace U * throughTime U 0 0 * throughTime U (axisAt N 0) 1 *
    throughTime U (axisAt N 1) 0 * clover N (above U)

omit [NeZero N] in
theorem temporal_trace (U : Field G N) (x : Site N) (a : Fin 4) (ha : a < 2) :
    throughTime U x a = 1 - YangMills.Wilson.energy G U ⟨(x,a,2),ha⟩ := by
  let A := U x a * U (x + axisAt N a) 2 * (U (x + axisAt N 2) a)⁻¹ * (U x 2)⁻¹
  change _ = 1 - (1 - G.normalizedRealTrace A)
  rw [sub_sub_cancel]
  have eq : (carry U x a)⁻¹ * above U x a =
      (U x 2 * above U x a)⁻¹ * (A⁻¹ * (U x 2 * above U x a)) := by
    simp only [A,carry,above,Fold.move,add_comm (axisAt N 2) x]
    group
  rw [throughTime,eq,← mul_assoc]
  exact (trace_conj _ _).trans (trace_inv _)

omit [NeZero N] in
theorem lower_loop (U : Field G N) :
    loopTrace U = G.normalizedRealTrace (carry U 0 0 * carry U (axisAt N 0) 1 *
      (carry U (axisAt N 1) 0)⁻¹ * (carry U 0 1)⁻¹) := by
  have e : carry U 0 0 * carry U (axisAt N 0) 1 *
      (carry U (axisAt N 1) 0)⁻¹ * (carry U 0 1)⁻¹ =
      (U 0 2)⁻¹ * plaquette U 0 1 true true * U 0 2 := by
    simp only [carry,plaquette,Shear.edge,offset,↓reduceIte,axisAt,zero_add]
    rw [show (Pi.single 1 1 + Pi.single 0 1 : Site N) = Pi.single 0 1 + Pi.single 1 1 from add_comm _ _]
    group
  rw [e]
  exact (trace_conj _ _).symm

omit [NeZero N] in
theorem upper_word (U : Field G N) :
    insertion U =
    faceProduct (carry U 0 0) (carry U (axisAt N 0) 1) (carry U (axisAt N 1) 0)
      (carry U 0 1) (above U 0 0) (above U (axisAt N 0) 1) (above U (axisAt N 1) 0) *
      clover N (above U) := by
  rw [insertion,lower_loop]
  rfl

#print axioms temporal_trace
#print axioms lower_loop
#print axioms upper_word
end Tube
end ObliqueWilson.Time.Staple.Radius
