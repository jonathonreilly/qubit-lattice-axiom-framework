import WilsonSliceSaving

/-!
A logarithmic budget for plane tests. Normalize each difference
using the power before taking that step.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N) (β : ℝ)

def scaleAt (i : ℕ) := (Real.sqrt (w.level β i))⁻¹

theorem decreasing : Antitone (w.level β) := by
  apply antitone_nat_of_succ_le
  intro i
  apply sub_nonneg.mp
  rw [← w.decrement]
  exact (Wave.square (law G N β)).pos _

theorem log_budget {m : ℕ} (p : 0 < w.level β m) :
    w.weighted β (w.scaleAt β) m ≤ Real.log (w.level β 0) - Real.log (w.level β m) := by
  rw [← sum_range_sub' (fun i => Real.log (w.level β i)) m]
  apply sum_le_sum
  intro i hi
  have u := mem_range.mp hi
  have a := p.trans_le (w.decreasing β u.le)
  have b : 0 < w.level β (i+1) := p.trans_le (w.decreasing β u)
  have h := Real.log_le_sub_one_of_pos (div_pos b a)
  rw [Real.log_div b.ne' a.ne'] at h
  rw [scaleAt,inv_pow,Real.sq_sqrt a.le,inv_mul_eq_div,sub_div,div_self a.ne']
  linarith only [h]

namespace Interior
variable {w} {n : ℕ} (s : Interior w n)

def fraction :=
  ∑ i ∈ range n, (s.j i).saving β (w.nextField β (i+1)) / w.level β i

theorem four (p : 0 < w.level β (n+1)) :
    4*s.fraction β ≤ s.score β (w.scaleAt β) := by
  rw [fraction,mul_sum,score]
  apply sum_le_sum
  intro i hi
  have u := mem_range.mp hi
  have a : 0 < w.level β i := p.trans_le (w.decreasing β (by omega))
  have b : 0 < w.level β (i+1) := p.trans_le (w.decreasing β (by omega))
  have m : w.scaleAt β i ≤ w.scaleAt β (i+1) := by
    simpa only [scaleAt,one_div] using one_div_le_one_div_of_le (Real.sqrt_pos.mpr b)
      (Real.sqrt_le_sqrt (w.decreasing β (Nat.le_succ i)))
  have z : 0 ≤ w.scaleAt β i := inv_nonneg.mpr (Real.sqrt_nonneg _)
  have r : 4*(w.level β i)⁻¹ ≤ (w.scaleAt β i+w.scaleAt β (i+1))^2 := by
    have k := pow_le_pow_left₀ (add_nonneg z z) (add_le_add_right m (w.scaleAt β i)) 2
    have e : w.scaleAt β i ^ 2 = (w.level β i)⁻¹ := by
      rw [scaleAt,inv_pow,Real.sq_sqrt a.le]
    rw [← e]
    nlinarith only [k]
  rw [div_eq_mul_inv,mul_comm _ (w.level β i)⁻¹,← mul_assoc]
  exact mul_le_mul_of_nonneg_right r (Sweep.nonneg _ _ _)

theorem log_test (p : 0 < w.level β (n+1)) :
    2*s.fraction β ≤ Real.log (w.level β 0) - Real.log (w.level β (n+1)) := by
  linarith only [s.four β p,s.score_le β (w.scaleAt β),w.log_budget β p]

theorem spaced_test (p : 0 < w.level β (n+1)) (h : s.spaced) :
    4*s.fraction β ≤ Real.log (w.level β 0) - Real.log (w.level β (n+1)) :=
  (s.four β p).trans ((s.spaced_le β _ h).trans (w.log_budget β p))

#print axioms log_budget
#print axioms four
#print axioms log_test
#print axioms spaced_test
end Interior
end ObliqueWilson.Time.Shift
