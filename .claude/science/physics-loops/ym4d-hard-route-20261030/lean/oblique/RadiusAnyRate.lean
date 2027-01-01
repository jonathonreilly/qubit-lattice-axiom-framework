import RadiusTwoValues

/-! Uniformity in the rate also rules out infinitely many zero couplings. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


variable (g : Local p L) (live : 0 < (p.u 1).V) (later : 0 < (p.u 2).V)
include g live later

theorem any_rate (K : ℕ) : ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
    ∀ q : ℝ, 2 ≤ q → 16000*|L.β n| * q ≤ 1 →
    q^(K*step L n) * unitLag L n (step L n) < 1 := by
  obtain ⟨δ,d,t⟩ := rate_test p L g live later
  filter_upwards [t,deep L d K] with n a b
  intro small q hq weak
  have qp : 0 < q := by linarith only [hq]
  let z := q^(L.B n - 2*step L n)
  have m := (mul_lt_mul_of_pos_right (a small q hq weak) (pow_pos qp _)).trans (b q hq)
  apply lt_of_mul_lt_mul_left _ (mul_pos d (show 0 < z by unfold z; positivity)).le
  rw [mul_one]
  refine lt_of_eq_of_lt ?_ m
  unfold z
  ring

theorem eventually_positive : ∀ᶠ n in atTop, 0 < L.β n := by
  filter_upwards [raw_live p L g live,any_rate p L g live later 1,
    (Mixing.long L).eventually_ge_atTop 1] with n u a t
  refine (L.bp n).lt_of_ne ?_
  intro e
  rw [← e,abs_zero] at a
  let q := max 2 (1 / unitLag L n (step L n))
  have hq : 2 ≤ q := le_max_left _ _
  have h := a (by norm_num) q hq (by norm_num)
  have ge : 1 / unitLag L n (step L n) ≤ q := le_max_right _ _
  have m := pow_le_pow_right₀ (by linarith only [hq] : 1 ≤ q) t
  rw [pow_one] at m
  rw [one_mul] at h
  exact h.not_ge ((div_le_iff₀ u).mp (ge.trans m))

#print axioms any_rate
#print axioms eventually_positive
end Averages
end ObliqueWilson.Time.Staple.Radius
