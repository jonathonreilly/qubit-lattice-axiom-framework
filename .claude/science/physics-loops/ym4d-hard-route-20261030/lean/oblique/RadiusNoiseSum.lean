import RadiusNoiseDiagonal

/-! The constant diagonal survives arbitrary signed coefficients by projecting onto the sum of local two-wall residuals. -/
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

def train (B : ℕ) (c : ℕ → ℝ) (f : Obs G N) :=
  ∑ i ∈ range B, c i • atIndex i f

include per

theorem train_pair (h : f = center N ∨ f = error β hn) :
    bil β (train B c (error β hn)) (train B c f) =
      (∑ i ∈ range B, c i ^ 2) * Q β (error β hn) := by
  rw [train,train,bil_sum,sum_mul]
  refine sum_congr rfl fun i hi => ?_
  rw [map_sum,sum_eq_single_of_mem i hi]
  · rw [map_smul,Columns.sym,map_smul,Columns.sym,diagonal_pair β hn per h
        (mem_range.mp hi) (mem_range.mp hi),if_pos rfl,smul_eq_mul,smul_eq_mul,sq,mul_assoc]
  intro j hj e
  rw [map_smul,Columns.sym,map_smul,Columns.sym,diagonal_pair β hn per h
    (mem_range.mp hi) (mem_range.mp hj),if_neg (Ne.symm e),smul_zero,smul_zero]

theorem train_lower :
    (∑ i ∈ range B, c i ^ 2) * Q β (error β hn) ≤ Q β (train B c (center N)) := by
  have a := train_pair β hn per c (f:=error β hn) (Or.inr rfl)
  rw [← a]
  apply min_square (law G N β)
  exact (train_pair β hn per c (f:=center N) (Or.inl rfl)).trans a.symm

#print axioms train_pair
#print axioms train_lower
end Noise
end ObliqueWilson.Time.Staple.Radius
