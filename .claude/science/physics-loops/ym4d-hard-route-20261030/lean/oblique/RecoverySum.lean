import RecoveryCount

/-! Sum of the costs to a common far endpoint. The terms after
each initial index are discounted, so no pointwise cap is needed. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

def toEnd (N j : ℕ) := R j^2 * (scaled p (R j) - scaled p (R N))
def total (N : ℕ) := ∑ j ∈ range N, fall p j 1

theorem toEnd_nn {N j : ℕ} (hj : j ≤ N) : 0 ≤ toEnd p N j :=
  mul_nonneg (sq_nonneg _) (sub_nonneg.mpr (sixth p (R_pos j)
    (show R j ≤ R N from pow_le_pow_right₀ (by norm_num) hj)))

theorem total_eq (N m : ℕ) :
    3 * (∑ j ∈ range m, toEnd p N j) + toEnd p N 0 =
      4 * total p m + toEnd p N m := by
  unfold total
  induction m with
  | zero => simp
  | succ m ih =>
    have e : 4 * toEnd p N m = 4 * fall p m 1 + toEnd p N (m+1) := by
      unfold toEnd fall
      rw [R_succ]
      ring
    rw [sum_range_succ,sum_range_succ]
    linarith only [ih,e]

theorem sum_tails {N m : ℕ} (hm : m ≤ N) :
    3 * (∑ j ∈ range m, toEnd p N j) ≤ 4 * total p N := by
  have h : (∑ j ∈ range m, toEnd p N j) ≤ ∑ j ∈ range N, toEnd p N j :=
    sum_le_sum_of_subset_of_nonneg (range_mono hm)
      (fun j hj _ => toEnd_nn p (mem_range.mp hj).le)
  have e : toEnd p N N = 0 := by simp [toEnd]
  linarith only [h,total_eq p N N,e,toEnd_nn p (Nat.zero_le N)]

theorem total_mono : Monotone (total p) := by
  intro m n h
  exact sum_le_sum_of_subset_of_nonneg (range_mono h) fun j _ _ =>
    toEnd_nn p (Nat.le_succ j)

#print axioms total_eq
#print axioms sum_tails
#print axioms total_mono
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
