import ArmCriterion

/-! Three scalar bounds at a chosen pair of dyadic indices.
The first two pay for the earlier times. One positive-time
upper bound controls the rest. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def threshold (P : ℕ) (C : ℝ) := (R P / (C * 4^6 * (R P^2+1)))^2 / C

structure Pass (P : ℕ) (B C : ℝ) (r i s : ℕ) (U Z : ℝ) : Prop where
  strength : r+5 ≤ P
  initial : 1024 * B ≤ 4^(r*s) * threshold P C
  earlier : 524288 * 4^(r*i+i) * U ≤ 4^(r*s) * threshold P C
  later : 524288 * 4^s * (R i ^ 6 * Z) ≤ threshold P C

variable {A : Axis} {P r i s : ℕ} (J : Rotation A P) {U Z : ℝ}
  (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

theorem first_step : W J 1 ≤ 1024 * J.B := by
  have a : 1 ≤ R (2*P) := one_le_pow₀ (by norm_num)
  have b : A.Q (R 0) ≤ J.B := by
    simpa [R] using J.small_time 1 one_pos le_rfl
  have c := J.initial
  rw [W,W]
  apply max_le
  · exact (div_le_self (by positivity) a).trans_eq (by norm_num)
  norm_num [R] at b ⊢
  linarith only [b]

include upper in
theorem trigger (h : Pass P J.B J.C r i s U Z) (big : floorW J < W J (s+1)) :
    ∃ k, k < s ∧ 4^(r*s) * threshold P J.C <
      524288 * 4^(r*(k+1)+k) * profile p k := by
  have w : 4^(r*0) * W J (0+1) ≤ 4^(r*s)*floorW J := by
    rw [mul_zero,pow_zero,one_mul]
    exact (first_step J).trans h.initial
  have z : 4^(r*s)*floorW J < 4^(r*(0+s)) * W J (0+s+1) := by
    rw [zero_add]
    exact mul_lt_mul_of_pos_left big (by positivity)
  obtain ⟨k,_,b,t⟩ := last_peak J h.strength 0 s w z
  rw [zero_add] at b
  refine ⟨k,b,t.trans_le ?_⟩
  have m := mul_le_mul_of_nonneg_left (first_moment p upper k)
    (show (0:ℝ) ≤ 4^(r*k)*(1024*4^r) by positivity)
  rw [Nat.mul_succ,pow_add,pow_add]
  linarith only [m]

#print axioms first_step
#print axioms trigger
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
