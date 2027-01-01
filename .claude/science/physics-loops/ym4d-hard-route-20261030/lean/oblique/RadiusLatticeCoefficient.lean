import RadiusFrameSubstitution

/-! A five-link average of actual clover and Wilson faces on the periodic lattice. No coupling hypothesis is used. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

def average (F : Field G N → ℝ) (U : Field G N) :=
  spinAvg (fun t => spinAvg (fun u => spinAvg (fun k => spinAvg (fun j =>
    spinAvg (fun i => F (twist U i j k u t))))))

omit [NeZero N] in
theorem chosen (hn : 4 ≤ N) (U : Field G N) :
    average insertion U = -3/16384 := by
  refine Eq.trans ?_ (coefficient (remainder U) (L U 0) (R U 0 0)
    (L U (axisAt N 0)) (R U (axisAt N 0) 1) (L U (axisAt N 1))
    (R U (axisAt N 1) 0) (L U 0) (R U 0 1) (above U 0 0) (above U (axisAt N 0) 1)
    (above U (axisAt N 1) 0) (above U 0 1) (plaquette (above U) 0 1 false true)
    (plaquette (above U) 0 1 true false) (plaquette (above U) 0 1 false false))
  unfold average
  iterate 5
    apply congrArg spinAvg
    funext
  exact substitute U _ _ _ _ _ hn

omit [NeZero N] in
theorem weight_out {W : Field G N → ℝ} (hn : 4 ≤ N)
    (free : ∀ U i j k u t, W (twist U i j k u t) = W U) (U : Field G N) :
    average (fun V => insertion V * W V) U = (-3/16384) * W U := by
  rw [← chosen hn U]
  unfold average
  iterate 5
    refine Eq.trans ?_ (avg_scale _ _)
    apply congrArg spinAvg
    funext
  exact congrArg (_ * ·) (free _ _ _ _ _ _)

#print axioms chosen
#print axioms weight_out
end Tube
end ObliqueWilson.Time.Staple.Radius
