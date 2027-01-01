import RadiusHaarCoefficient

/-! Erasing the four origins of the five links costs a bounded action difference in any volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

open ObliqueWilson.Local
def erase (U : Field G N) : Field G N :=
  put 0 (put (axisAt N 0) (put (axisAt N 1) (put (axisAt N 2 + axisAt N 0) U 1) 1) 1) 1

omit [NeZero N] in
theorem erase_cont : Continuous (erase (N:=N)) := by
  apply continuous_pi
  intro x
  unfold erase put
  split_ifs <;> first | exact continuous_const | exact continuous_apply _

omit [NeZero N] in
theorem erase_same (U : Field G N) (i j k u t : G.Carrier) :
    erase (twist U i j k u t) = erase U := by
  funext x a
  simp only [erase,put]
  split_ifs with h₀ h₁ h₂ h₃
  · rfl
  · rfl
  · rfl
  · rfl
  simp [twist,turns,h₀,h₁,h₂,h₃]

theorem erase_diff (U : Field G N) : |action G U - action G (erase U)| ≤ 640 := by
  let V := put (axisAt N 2 + axisAt N 0) U 1
  let W := put (axisAt N 1) V 1
  let Z := put (axisAt N 0) W 1
  have h (x : Site N) (X : Field G N) :
      |action G X - action G (put x X 1)| ≤ 160 := delta_max (su_bound 2 (by decide)) x X 1
  have a : |action G U - action G V| ≤ 160 := h _ _
  have b : |action G V - action G W| ≤ 160 := h _ _
  have c : |action G W - action G Z| ≤ 160 := h _ _
  have d : |action G Z - action G (erase U)| ≤ 160 := h _ _
  rw [abs_le]
  constructor <;> linarith only [abs_le.mp a,abs_le.mp b,abs_le.mp c,abs_le.mp d]

#print axioms erase_cont
#print axioms erase_same
#print axioms erase_diff
end Tube
end ObliqueWilson.Time.Staple.Radius
