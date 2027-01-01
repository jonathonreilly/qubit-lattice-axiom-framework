import StapleFar
import ArmSeparation

/-! The two positive physical readings force a bound at the
first lag measured in powers of the return distance. We cancel
all field factors before the estimate. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)

def unitLag (n r : ℕ) :=
  V (L.β n) (clover (side L n)) (2*r)

theorem at_step (n j : ℕ) :
    Shear.Ward.Arm.bare L n j = (L.β n)^2 * unitLag L n (height L n j) :=
  Shear.Ward.Arm.rescale _ _ _ _

theorem rate_sq (m : ℕ) : rate m ^ 2 = 1 / (4:ℝ)^m := by
  rw [rate,div_pow,one_pow,← pow_mul,mul_comm m,pow_mul]
  norm_num

theorem vanishes : Tendsto (fun n => rate (step L n)^2) atTop (𝓝 0) := by
  simp_rw [rate_sq,one_div]
  exact ((tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 4)).comp
    (Mixing.long L)).inv_tendsto_atTop

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)
include g ok live

theorem two_readings : ∃ δ : ℝ, 0 < δ ∧ ∀ᶠ n in atTop,
    0 < L.β n ^ 2 ∧ 0 < unitLag L n (step L n) ∧
      δ * unitLag L n (step L n) < unitLag L n (2*step L n) := by
  obtain ⟨δ,d,t⟩ := Raw.fixed L p g ok live 1
  refine ⟨δ,d,?_⟩
  filter_upwards [t] with n v
  unfold readings at v
  rw [Shear.Ward.Arm.sample_eq,Shear.Ward.Arm.sample_eq,at_step,at_step] at v
  simp only [Shear.Probe.height,pow_zero,one_mul,pow_one] at v
  have a := pos_of_mul_pos_right v.1 (sq_nonneg _)
  have b := pos_of_mul_pos_right a (sq_nonneg _)
  have k := v.2
  rw [mul_left_comm] at k
  have e := lt_of_mul_lt_mul_left k (sq_nonneg _)
  rw [mul_left_comm] at e
  exact ⟨pos_of_mul_pos_left a b.le,b,lt_of_mul_lt_mul_left e (sq_nonneg _)⟩

theorem wrap : ∃ δ : ℝ, 0 < δ ∧ ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
    0 < L.β n ^ 2 ∧ 0 < unitLag L n (step L n) ∧
    δ * unitLag L n (step L n) * 4^(L.B n - 2*step L n) < 4 := by
  obtain ⟨δ,d,t⟩ := two_readings L p g ok live
  refine ⟨δ/2,half_pos d,?_⟩
  filter_upwards [t,room_all L 1,(vanishes L).eventually (gt_mem_nhds (half_pos d))]
    with n v a b
  intro small
  have j := a.2 1 le_rfl
  simp only [Shear.Probe.height,pow_one] at j
  let s := step L n
  have m := moving (N:=side L n) (B:=L.B n+1) (L.β n) rfl odd small a.1
    (show step L n ≤ 2*s by unfold s; omega) (by unfold s; omega)
  rw [show 2*s-step L n = s by unfold s; omega,
    show L.B n+1-2*s-1 = L.B n-2*s by omega,rate_sq (L.B n-2*s),one_div,inv_mul_eq_div] at m
  change unitLag L n (2*s) ≤ rate s^2 * unitLag L n s + _ at m
  refine ⟨v.1,v.2.1,?_⟩
  refine (lt_of_lt_of_le ?_ (Shear.moment (L.β n) (side L n)))
  rw [← lt_div_iff₀ (by positivity : (0:ℝ) < 4^(L.B n-2*step L n))]
  linarith only [mul_lt_mul_of_pos_right b v.2.1,v.2.2,m]

#print axioms two_readings
#print axioms wrap
end ObliqueWilson.Time.Staple
