import ArmDegree

/-! A gapless axis forces a peak in the positive profile after
any given starting index. The threshold depends on the degree
and the physical comparison constants. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Wave.Band.Transverse
variable {A : Axis} {D r : ℕ} (J : Rotation A D) (hr : 1 ≤ r) (hd : r+5 ≤ D)
  (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

def price (r : ℕ) := floorW J / (1024 * 4^r * 512)

theorem price_positive (r : ℕ) : 0 < price J r :=
  div_pos (floor_pos J) (by positivity)

include hr hd upper in
theorem weighted (low : ¬ Gap A) (d : ℕ) :
    ∀ᶠ s : ℕ in atTop, ∃ k, d ≤ k ∧ k < s ∧
      4^(r*s) * price J r < 4^(r*k+k) * profile p k := by
  obtain ⟨m,b⟩ := pow_unbounded_of_one_lt ((4:ℝ)^(r*d)*W J (d+1) / floorW J)
    (by norm_num : (1:ℝ) < 4)
  filter_upwards [eventually_ge_atTop (d+m)] with s hs
  obtain ⟨i,rfl⟩ := Nat.exists_eq_add_of_le (show d ≤ s by omega)
  have a : m ≤ r*(d+i) := (show m ≤ d+i by omega).trans (Nat.le_mul_of_pos_left _ hr)
  have early := (div_le_iff₀ (floor_pos J)).mp
    (b.le.trans (pow_le_pow_right₀ (by norm_num) a))
  obtain ⟨k,u,v,t⟩ := last_peak J hd d i early
    (mul_lt_mul_of_pos_left (sustained J low _) (by positivity))
  refine ⟨k,u,v,?_⟩
  rw [price,← mul_div_assoc,div_lt_iff₀ (by positivity),pow_add (4:ℝ) (r*k) k]
  refine t.trans_le ?_
  have w := mul_le_mul_of_nonneg_left (first_moment p upper k)
    (show (0:ℝ) ≤ 4^(r*k)*(1024*4^r) by positivity)
  linarith only [w]

#print axioms price_positive
#print axioms weighted
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
