import RadiusNoiseTime

/-! Extend by zero on the odd slices to put the lower and upper quadratic form bounds in the same normalization. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

variable {B : ℕ} (per : N = 2*B) (c : ℕ → ℝ)

def written (c : ℕ → ℝ) (f : Obs G N) (t : ZMod N) :=
  if t.val % 2 = 0 then c (t.val/2) • f else 0

include per

omit [NeZero N] in
theorem written_pair {i : ℕ} (h : i < B) (f : Obs G N) :
    written c f (2*i) = c i • f ∧ written c f (2*i+1) = 0 := by
  obtain ⟨a,b⟩ := coord_time per h
  unfold evenAt at a b
  simp only [written,a,b,show 2*i%2 = 0 by omega,show (2*i+1)%2 ≠ 0 by omega,
    show 2*i/2 = i by omega,↓reduceIte,and_self]

theorem write_train (f : Obs G N) : combine 2 (written c f) = train B c f := by
  ext U
  simp only [Columns.combine,train,ContinuousMap.sum_apply]
  rw [Columns.sweep per]
  refine sum_congr rfl fun i hi => ?_
  obtain ⟨a,b⟩ := written_pair per c (mem_range.mp hi) f
  rw [a,b,map_zero,ContinuousMap.zero_apply,add_zero,map_smul]
  rfl

theorem time_upper (f : Obs G N) (h : f ∈ oddSlab) :
    Q β (train B c f) ≤ 32 * ((∑ i ∈ range B, c i^2) * Q β f) := by
  have e (t) : rotate 2 (written c f t) ∈ oddSlab := by
    rw [Shear.self,written]
    split_ifs
    · exact oddSlab.smul_mem _ h
    exact oddSlab.zero_mem
  rw [← write_train per]
  apply (operator_bound β per (written c f) e).trans_eq
  rw [Columns.sweep per,sum_mul]
  refine congrArg _ (sum_congr rfl fun i hi => ?_)
  obtain ⟨a,b⟩ := written_pair per c (mem_range.mp hi) f
  rw [a,b,scaleQ,show Q β (0:Obs G N) = 0 by rw [Q,map_zero],add_zero]

#print axioms written_pair
#print axioms write_train
#print axioms time_upper
end Noise
end ObliqueWilson.Time.Staple.Radius
