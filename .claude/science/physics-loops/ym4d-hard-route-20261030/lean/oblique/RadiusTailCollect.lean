import RadiusTailPair

/-! Summing the lower bounds on the clipped pairing uses each site exactly once. The resulting estimate holds around an arbitrary center. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube
variable (hn : 5 ≤ N) (bp : 0 ≤ β) (c : Site N → ℝ) {b r : ℝ}
    (small : tail β (Columns.expand c (clover N)) b r < 1/200000000000)
include hn bp small

theorem lower_pair (x : Site N) :
    Noise.floorCost/2 * c x^2 ≤ (max 1 β)^2 *
      bil β (diff β (x+axisAt N 1) (Columns.expand c (clover N)))
        (limited b r (Columns.expand c (clover N))) := by
  rw [← one_pair]
  exact response_pair β _ _ (weight_fit β hn bp c x small) (weight_inside β hn bp c x small)

theorem collect_pair :
    Noise.floorCost/2 * norm2 c ≤ (max 1 β)^2 *
      bil β (∑ i, diff β i (Columns.expand c (clover N)))
        (limited b r (Columns.expand c (clover N))) := by
  let F := Columns.expand c (clover N)
  let H (i : Site N) := bil β (diff β i F) (limited b r F)
  have w := sum_le_sum (s:=univ) fun x _ => lower_pair β hn bp c small x
  rw [← mul_sum,← mul_sum] at w
  rw [bil_sum]
  exact w.trans_eq (congrArg ((max 1 β)^2 * ·) (Equiv.sum_comp (Equiv.addRight (axisAt N 1)) H))

theorem short_interval {B : ℕ} (per : N = 2*B) (rp : 0 < r) :
    (Noise.floorCost/2)^2 * norm2 c ≤ 4 * totalCost * (max 1 β)^2 * r^2 := by
  let F := Columns.expand c (clover N)
  let D := ∑ i, diff β i F
  let S := limited b r F
  have z : 0 ≤ norm2 c := sum_nonneg fun _ _ => sq_nonneg _
  have tp : 0 ≤ totalCost := by unfold totalCost; positivity
  rcases z.eq_or_lt with e|e
  · rw [← e,mul_zero]
    positivity
  have k := pow_le_pow_left₀
    (by have := Noise.strictly; positivity : 0 ≤ Noise.floorCost/2 * norm2 c)
    (collect_pair β hn bp c small) 2
  rw [mul_pow,mul_pow] at k
  have t : bil β D S ^ 2 ≤ Q β D * Q β S := Orbit.cs β D S
  have w := mul_le_mul (sum_cost β per bp c) (limit_norm β b rp F) (nonneg β S)
    (mul_nonneg tp z)
  apply le_of_mul_le_mul_right _ e
  change (Noise.floorCost/2)^2 * norm2 c ^ 2 ≤ ((max 1 β)^2)^2 * bil β D S ^ 2 at k
  change (max 1 β)^2 * Q β D * Q β S ≤ _ at w
  linarith only [k,mul_le_mul_of_nonneg_left t (sq_nonneg ((max 1 β)^2)),
    mul_le_mul_of_nonneg_left w (sq_nonneg (max 1 β))]

#print axioms lower_pair
#print axioms collect_pair
#print axioms short_interval
end Pin
end ObliqueWilson.Time.Staple.Radius
