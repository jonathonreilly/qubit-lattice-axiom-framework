import RadiusPredictOff

/-! The drop in ordinary variance is a constant multiple of the squared coefficient norm, with a uniform lower bound after scaling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable {B : ℕ} (hn : 8 ≤ N) (per : N = 2*B) (c : ℕ → ℝ)

def retained (B : ℕ) (c : ℕ → ℝ) := max 1 β • train B c (forecast β hn)

theorem train_split :
    train B c (forecast β hn) = train B c (center N) - train B c (error β hn) := by
  simp only [train,error,map_sub,smul_sub,sum_sub_distrib,sub_sub_cancel]

include per

theorem drop :
    Q β (row β N B c) - Q β (retained β hn B c) =
      (max 1 β)^2 * Q β (error β hn) * ∑ i ∈ range B, c i^2 := by
  rw [row,retained,scaleQ,scaleQ,← translated,train_split]
  have e := train_pair β hn per c (f:=error β hn) (Or.inr rfl)
  have a := train_pair β hn per c (f:=center N) (Or.inl rfl)
  let x := train B c (center N)
  let y := train B c (error β hn)
  have k : Q β (x-y) = Q β x - (∑ i ∈ range B, c i^2) * Q β (error β hn) := by
    change bil β (x-y) (x-y) = bil β x x - _
    rw [map_sub,Columns.sym,Columns.sym β (x-y) y,map_sub,map_sub,Columns.sym β x y]
    rw [a,e]
    ring
  rw [k]
  ring

theorem saved (bp : 0 ≤ β) :
    floorCost * (∑ i ∈ range B, c i^2) ≤ Q β (row β N B c) - Q β (retained β hn B c) := by
  rw [drop β hn per]
  exact mul_le_mul_of_nonneg_right (center_cost β hn (forecast_around β hn) bp)
    (sum_nonneg fun _ _ => sq_nonneg _)

#print axioms train_split
#print axioms drop
#print axioms saved
end Noise
end ObliqueWilson.Time.Staple.Radius
