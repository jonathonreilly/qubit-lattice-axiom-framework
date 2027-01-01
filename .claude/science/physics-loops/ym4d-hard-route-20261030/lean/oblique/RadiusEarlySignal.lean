import RadiusEarlyRetention

/-! All short correlations must be smaller than any fixed inverse power of the allowed rate. -/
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


def shortLag (n r : ℕ) := V (L.β n) (clover (side L n)) r

variable (g : Local p L) (live : 0 < (p.u 1).V) (later : 0 < (p.u 2).V)
include g live later

theorem short_bound (K : ℕ) : ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
    ∀ q : ℝ, 2 ≤ q → 16000*|L.β n| * q ≤ 1 →
      ∀ r : ℕ, 3 ≤ r → r ≤ step L n + 1 →
        q^K * |shortLag L n r| < 4 := by
  filter_upwards [any_rate p L g live later (2*K),room_mul L 2,
    (Mixing.long L).eventually_ge_atTop 4] with n a b t
  intro small q hq weak r lo hi
  by_contra! bad
  have h := ReturnPath.propagate (N:=side L n) (B:=L.B n+1) (L.β n) rfl lo hi
    (by omega) (one_le_pow₀ (by linarith only [hq] : 1 ≤ q)) bad
  rw [← pow_mul,← pow_mul,← mul_assoc K, mul_comm K 2] at h
  exact (a small q hq weak).not_ge (le_trans (by norm_num) h)

omit g live later in
theorem choose_rate {x : ℝ} (a : 0 < x) (b : |x| ≤ 1/64000) :
    ∃ q : ℝ, 2 ≤ q ∧ 16000*|x| * q ≤ 1 ∧ 1 ≤ q^15 * x := by
  rw [abs_of_pos a] at b ⊢
  let q := 1/(16000*x)
  have h : 2 ≤ q := (le_div_iff₀ (by positivity : 0 < 16000*x)).mpr (by linarith only [b])
  have e : 16000*x * q = 1 := mul_div_cancel₀ _ (by positivity)
  refine ⟨q,h,e.le,?_⟩
  have w : 16000 ≤ q^14 :=
    le_trans (by norm_num) (pow_le_pow_left₀ (by norm_num) h 14)
  have u : 0 < q := by linarith only [h]
  rw [pow_succ]
  linarith only [e,mul_le_mul_of_nonneg_right w (mul_pos u a).le]

#print axioms short_bound
#print axioms choose_rate
end Averages
end ObliqueWilson.Time.Staple.Radius
