import ArmEquivalence

/-! The last upper bound of a successful list has to be strictly
below the first reading once the fourth-distance reading is small.
Use the telescope on the preceding sublist to control cancellation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)
variable {m n : ℕ} (r : Ready L m n)

theorem powers (m : ℕ) (h : 1 ≤ m) : 4 * ((m:ℝ)+1) ≤ R m ^ 8 := by
  induction m,h using Nat.le_induction with
  | base => norm_num [R]
  | succ m _ ih =>
    rw [R_succ,mul_pow,Nat.cast_succ]
    linarith only [ih,Nat.cast_nonneg (α:=ℝ) m]

theorem height_le (n : ℕ) {j k : ℕ} (h : j ≤ k) : height L n j ≤ height L n k :=
  Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by decide : 0 < 2) h)

include r in
theorem order {j k : ℕ} (le : j ≤ k) (km : k ≤ m) :
    readings L n k ≤ readings L n j := by
  have a : 4 ≤ height L n j := r.1.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have t := r.2 k km
  rw [readings,readings,sample_eq,sample_eq,bare,bare]
  exact mul_le_mul_of_nonneg_left (Smear.time_mono _ (B:=L.B n+1) rfl _
    (stress_odd _) a (height_le L n le) (by omega)) (sq_nonneg _)

include r in
theorem readings_nn {j : ℕ} (hj : j ≤ m) : 0 ≤ readings L n j := by
  have a : 4 ≤ height L n j := r.1.trans (Nat.le_mul_of_pos_left _ (by positivity))
  rw [readings,sample_eq,bare]
  exact mul_nonneg (sq_nonneg _) (positive_pair _ (B:=L.B n+1) rfl a (r.2 j hj) 0).1

theorem final_entry (hm : 1 ≤ m) (room : Ready L (m+1) n)
    (drop : 256 * readings L n 2 ≤ readings L n 0) {a b : ℕ → ℝ}
    (u : Enclosure L (m+1) n a b) (price : upperSum (m+1) a b ≤ (m+1:ℕ) * (1:ℝ) * a 0) :
    b m ≤ 3/4 * readings L n 0 := by
  have c := sandwich L room u
  have z : 0 ≤ readings L n 0 := readings_nn L room (by omega)
  have v : sumDiff L (Circle.localBlock L) m n ≤ upperSum m a b := by
    rw [← diagonal_sum]
    apply sum_le_sum
    intro j hj
    have k := mem_range.mp hj
    exact mul_le_mul_of_nonneg_left (sub_le_sub (c j (by omega)).2
      (mul_le_mul_of_nonneg_left (c (j+1) (by omega)).1 (by norm_num))) (by positivity)
  have low : 0 ≤ ∑ j ∈ range m, R j ^ 8 * readings L n j := by
    apply sum_nonneg
    intro j hj
    exact mul_nonneg (by positivity) (readings_nn L room ((mem_range.mp hj).le.trans (Nat.le_succ _)))
  have t := Recovery.telescope L (Circle.localBlock L) m n
  rw [show lag L (Circle.localBlock L) n 1 = readings L n 0 by simp [readings]] at t
  change 4 * sumDiff L (Circle.localBlock L) m n + R m ^ 8 * readings L n m =
    readings L n 0 + 3 * ∑ j ∈ range m, R j ^ 8 * readings L n j at t
  rw [upperSum,sum_range_succ] at price
  change upperSum m a b + _ ≤ _ at price
  rw [Nat.cast_succ,mul_one] at price
  have j := (c (m+1) le_rfl).1.trans (order L room (j:=2) (by omega) le_rfl)
  have k := order L room (j:=0) (k:=m) (by omega) (by omega)
  have g := mul_le_mul_of_nonneg_right (powers m hm) z
  have p : 0 < R m ^ 8 := pow_pos (R_pos m) _
  apply le_of_mul_le_mul_left _ p
  linarith only [price,v,t,z,low,g,
    mul_le_mul_of_nonneg_left (c 0 (by omega)).1 (by positivity : 0 ≤ (m:ℝ)+1),
    mul_le_mul_of_nonneg_left j p.le,mul_le_mul_of_nonneg_left drop p.le,
    mul_le_mul_of_nonneg_left k p.le]

#print axioms order
#print axioms readings_nn
#print axioms final_entry
end Arm
end ObliqueWilson.Time.Shear.Ward
