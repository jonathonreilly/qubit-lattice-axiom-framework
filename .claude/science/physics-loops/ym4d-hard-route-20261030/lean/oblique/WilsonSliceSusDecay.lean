import WilsonSliceSusConvex

/-!
A factor inverse in time without a factor for the spatial area.
The remaining price consists of the susceptibilities in cost.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

open Curvature
variable {B : ℕ} (per : N = 2*B)
include per

theorem time_nn {f : Obs G N} (p : spatialOnly f) {d : ℕ} (h : Ready B d) :
    0 ≤ time β f d := by
  rw [as_auto,autocorrelation ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β per h p]
  exact (Wave.square (law G N β)).pos _

theorem time_sum {f : Obs G N} (p : spatialOnly f) {d : ℕ} (hd : 2*d ≤ B) :
    2 * ((d:ℝ) * time β f d) ≤ toll β B f := by
  let c (k : ℕ) := time β f k + if k ∈ fringe B then 2 * Q β f else 0
  have h : (∑ _ ∈ range d, time β f d) ≤ ∑ k ∈ range B, c k := by
    have lowT (k : ℕ) : -Q β f ≤ time β f k := low β 2 f _
    apply (sum_le_sum (s:=range d) (g:=c) (fun k hk => ?_)).trans
    · apply sum_le_sum_of_subset_of_nonneg (range_mono (by omega : d ≤ B))
      intro k hk _
      unfold c
      split_ifs with bad
      · linarith only [lowT k,nonneg β f]
      simp only [fringe,mem_filter,hk,true_and,not_not] at bad
      rw [add_zero]
      exact time_nn β per p ⟨by omega,by omega⟩
    rw [mem_range] at hk
    unfold c
    split_ifs with bad
    · have x : 2*time β f d ≤ Q β f + Q β f := contact β 2 _ _ _
      linarith only [lowT k,x]
    have a : k ∈ range B := mem_range.mpr (by omega)
    simp only [fringe,mem_filter,a,true_and,not_not] at bad
    rw [add_zero]
    exact decreasing β p per (by omega) (by omega) hd
  unfold c time at h
  rw [sum_const,card_range,nsmul_eq_mul,sum_add_distrib,total β per,← sum_filter] at h
  have e : (range B).filter (· ∈ fringe B) = fringe B := by
    ext i
    simp only [fringe,mem_filter,and_self_left]
  rw [e,sum_const,nsmul_eq_mul] at h
  have k : ((fringe B).card:ℝ) ≤ 8 := by exact_mod_cast width B
  rw [toll,time]
  linarith only [h,mul_le_mul_of_nonneg_right k (nonneg β f)]

variable {b : Face N → ℝ} (p : ∀ x, b x ≠ 0 → horizontal x)
omit per in
theorem spatial (h : ∀ x, b x ≠ 0 → horizontal x) : spatialOnly (src β b) := by
  intro U V e
  simp only [src,ContinuousMap.sum_apply,ContinuousMap.smul_apply]
  apply sum_congr rfl
  intro x _
  by_cases k : b x = 0
  · simp [k]
  rw [centered_spatial β x (h x k) U V e]

include p in
theorem decay {d : ℕ} (hd : 2*d ≤ B) :
    2 * ((d:ℝ) * auto β (src β b) (2*d)) ≤ cost β N B * ∑ x, b x ^ 2 := by
  rw [← as_auto]
  exact (time_sum β per (Columns.spatial β p) hd).trans
    (plane_bound β per b fun x v => (p x v).1)

#print axioms time_sum
#print axioms decay

end ObliqueWilson.Time.Columns
