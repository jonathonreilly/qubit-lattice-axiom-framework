import RadiusVolumeLoss

/-! Two physical readings give a comparison uniform over all admissible rates. -/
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

theorem beats_near : ∃ δ : ℝ, 0 < δ ∧ ∀ᶠ n in atTop,
    (rate (step L n)^2 + δ) * unitLag L n (step L n) < unitLag L n (2*step L n) := by
  let a := (p.u 1).V
  let b := (p.u 2).V
  let r := b/2/a
  have rp : 0 < r := div_pos (half_pos later) live
  have h : Tendsto (fun n => (a / unitLag L n (step L n)) * unitLag L n (2*step L n))
      atTop (𝓝 b) := by
    simpa only [R,Shear.Probe.height,pow_one] using raw_dyadic p L g live 1
  refine ⟨r/2,half_pos rp,?_⟩
  filter_upwards [raw_live p L g live,h.eventually (lt_mem_nhds (half_lt_self later)),
    (vanishes L).eventually (gt_mem_nhds (half_pos rp))] with n z s t
  refine (mul_le_mul_of_nonneg_right
    (show rate (step L n)^2 + r/2 ≤ r by linarith only [t]) z.le).trans_lt ?_
  change b/2 < (a / unitLag L n (step L n)) * unitLag L n (2*step L n) at s
  rw [div_mul_eq_mul_div,lt_div_iff₀ z] at s
  unfold r
  rw [div_mul_eq_mul_div,div_lt_iff₀ live,mul_comm _ (p.u 1).V]
  exact s

theorem rate_test : ∃ δ : ℝ, 0 < δ ∧ ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
    ∀ q : ℝ, 2 ≤ q → 16000*|L.β n| * q ≤ 1 →
    δ * unitLag L n (step L n) * q^(L.B n - 2*step L n) < 16 * (side L n:ℝ)^4 := by
  obtain ⟨δ,d,t⟩ := beats_near p L g live later
  refine ⟨δ,d,?_⟩
  filter_upwards [t,room_mul L 4,(Mixing.long L).eventually_ge_atTop 4] with n v a b
  intro small q hq weak
  let s := step L n
  have u := ReturnPath.two_planes (N:=side L n) (B:=L.B n+1) (L.β n) rfl b
    (show step L n ≤ 2*s by unfold s; omega) (by unfold s; omega) small
    (by linarith only [hq] : 1 ≤ q) weak
  rw [show 2*s-step L n = s by unfold s; omega,show L.B n+1-2*s-1 = L.B n-2*s by omega] at u
  change unitLag L n (2*s) ≤ rate s^2 * unitLag L n s + _ at u
  have qp : 0 < q := by linarith only [hq]
  rw [← lt_div_iff₀ (by positivity)]
  linarith only [u,v]

#print axioms beats_near
#print axioms rate_test
end Averages
end ObliqueWilson.Time.Staple.Radius
