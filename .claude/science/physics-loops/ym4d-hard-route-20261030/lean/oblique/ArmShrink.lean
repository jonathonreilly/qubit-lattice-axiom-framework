import ArmEarlyCost

/-! Compare the short time lower bound to the pointwise
upper bound. The field normalization cancels. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
variable (L : Mesh)

open Earlier

theorem shrink {c : ℝ} (hc : 0 < c) {k : ℕ}
    (pos : ∀ᶠ n in atTop, 0 < lag L (Circle.localBlock L) n 1)
    (h : ∀ᶠ n in atTop, c * lag L (Circle.localBlock L) n 1 <
      tick k^8 * early L (Circle.localBlock L) n k) :
    ∀ᶠ n in atTop, bare L n 0 / L.a n < 10749563136 * tick k^7 / c := by
  have g := Earlier.tick_pos k
  have z := (L.scale _ g).eventually (lt_mem_nhds (half_lt_self g))
  filter_upwards [h,pos,z,early_cost L k] with n u p v w
  have e : lag L (Circle.localBlock L) n 1 = L.Z n^2 * bare L n 0 := sample_eq L n 0
  rw [e] at p u
  have m := pos_of_mul_pos_right p (sq_nonneg _)
  have f := pos_of_mul_pos_left p m.le
  have a := L.pos n
  have r := mul_lt_mul_of_pos_right v (mul_pos hc p)
  have s := mul_le_mul_of_nonneg_left u.le
    (show 0 ≤ L.a n*(L.t n (tick k):ℝ) by positivity)
  have q := mul_le_mul_of_nonneg_left w (show 0 ≤ L.a n*tick k^8 by positivity)
  rw [div_lt_div_iff₀ a hc]
  apply lt_of_mul_lt_mul_left _ (show 0 < tick k * L.Z n ^ 2 by positivity).le
  linarith only [r,s,q]

theorem decay (pos : ∀ᶠ n in atTop, 0 < lag L (Circle.localBlock L) n 1)
    (h : ∃ c : ℝ, 0 < c ∧ ∃ᶠ k in atTop, ∀ᶠ n in atTop,
      c * lag L (Circle.localBlock L) n 1 < tick k^8 * early L (Circle.localBlock L) n k) :
    Tendsto (fun n => bare L n 0 / L.a n) atTop (𝓝 0) := by
  obtain ⟨c,hc,u⟩ := h
  have a : Tendsto tick atTop (𝓝 0) := by simpa using Earlier.tick_limit 0
  have b := ((a.pow 7).const_mul 10749563136).div_const c
  norm_num at b
  apply Metric.tendsto_nhds.mpr
  intro ε he
  obtain ⟨k,t,w⟩ := (u.and_eventually (b.eventually (gt_mem_nhds he))).exists
  filter_upwards [shrink L hc pos t,pos] with n z p
  have e : lag L (Circle.localBlock L) n 1 = L.Z n^2 * bare L n 0 := sample_eq L n 0
  rw [e] at p
  have g := div_pos (pos_of_mul_pos_right p (sq_nonneg _)) (L.pos n)
  rw [Real.dist_eq,sub_zero,abs_of_pos g]
  exact z.trans w

#print axioms shrink
#print axioms decay
end Arm
end ObliqueWilson.Time.Shear.Ward
