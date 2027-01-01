import RadiusEarlySignal

/-! Superpolynomial loss throughout the first interval away from contact, in the small coupling branch. -/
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

theorem flat (K M : ℕ) : ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
    0 < L.β n ∧ ∀ r : ℕ, 3 ≤ r → r ≤ step L n + 1 →
      (2:ℝ)^K * |shortLag L n r| < 4 * (L.β n)^M := by
  filter_upwards [short_bound p L g live later (K+15*M),eventually_positive p L g live later]
    with n h a
  intro small
  obtain ⟨q,hq,weak,t⟩ := choose_rate a small
  refine ⟨a,?_⟩
  intro r lo hi
  have b := h small q hq weak r lo hi
  have e := mul_lt_mul_of_pos_right b (pow_pos a M)
  have z := one_le_pow₀ (n:=M) t
  have qp : 0 < q := by linarith only [hq]
  rw [pow_add,pow_mul] at e
  refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by norm_num) hq K)
    (abs_nonneg _)).trans_lt ?_
  refine (le_mul_of_one_le_right (by positivity) z).trans_lt ?_
  rw [mul_pow]
  exact lt_of_eq_of_lt (by ring) e

theorem exclude_power {ε : ℝ} (ep : 0 < ε) (M : ℕ)
    (witness : ∀ᶠ n in atTop, 0 < L.β n → L.β n ≤ 1/64000 →
      ∃ r, 3 ≤ r ∧ r ≤ step L n + 1 ∧ ε * (L.β n)^M ≤ |shortLag L n r|) :
    ∀ᶠ n in atTop, 1/64000 < L.β n := by
  obtain ⟨K,k⟩ := pow_unbounded_of_one_lt (4/ε) (by norm_num : (1:ℝ) < 2)
  filter_upwards [flat p L g live later K M,witness] with n m e
  refine lt_of_not_ge fun b => ?_
  obtain ⟨u,h⟩ := m (by rwa [abs_of_nonneg (L.bp n)])
  obtain ⟨r,lo,hi,v⟩ := e u b
  have s := mul_le_mul_of_nonneg_right ((div_lt_iff₀ ep).mp k).le (pow_nonneg u.le M)
  rw [mul_assoc] at s
  exact (h r lo hi).not_ge (s.trans (mul_le_mul_of_nonneg_left v (by positivity)))

#print axioms flat
#print axioms exclude_power
end Averages
end ObliqueWilson.Time.Staple.Radius
