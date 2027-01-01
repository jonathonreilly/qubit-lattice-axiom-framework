import ArmSmallBeta
import ArmRefinement

/-! At a matched reference, small plaquette coefficient forces a
bare signal smaller than every fixed exponential in the number
of time steps per physical unit. -/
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

namespace Mixing

theorem long : Tendsto (step L) atTop atTop := by
  apply tendsto_atTop.2
  intro k
  have z := L.fine.mul_const (2*(k:ℝ))
  rw [zero_mul] at z
  filter_upwards [z.eventually_lt (L.scale 1 one_pos) one_pos] with n h
  have e := lt_of_mul_lt_mul_left h (L.pos n).le
  have q : 2*k < L.t n 1 := by exact_mod_cast e
  unfold Probe.step
  omega

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)
include g ok live

theorem tiny (K : ℕ) (C : ℝ) :
    ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
      C * 2^(K*step L n) * bare L n 0 < L.β n ^ 2 := by
  obtain ⟨j,hj⟩ := pow_unbounded_of_one_lt K (by decide : (1:ℕ) < 2)
  obtain ⟨δ,d,t⟩ := Raw.fixed L p g ok live j
  have r : Tendsto (fun n => (2:ℝ)^step L n) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num)).comp (long L)
  filter_upwards [t,room_all L j,r.eventually_ge_atTop (64000*C/δ)] with n y a b
  intro small
  unfold readings at y
  rw [sample_eq,sample_eq] at y
  have q := pos_of_mul_pos_right y.1 (sq_nonneg _)
  have z := pos_of_mul_pos_left y.1 q.le
  have v := y.2
  rw [mul_left_comm] at v
  have u := lt_of_mul_lt_mul_left v z.le
  have f := finite (N:=side L n) (L.β n) small
    (show 2*(2*height L n j) ≤ side L n by have := a.2 j le_rfl; unfold side; omega)
  change 2^(2*height L n j) * |bare L n j| ≤ _ at f
  have e : K*step L n+step L n ≤ 2*height L n j := by
    have h := Nat.mul_le_mul_right (step L n) hj.le
    have s := Nat.le_mul_of_pos_left (step L n) (by positivity : 0 < (2:ℕ)^j)
    unfold Probe.height
    omega
  have w := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) e
  rw [pow_add] at w
  have m := mul_le_mul_of_nonneg_right ((div_le_iff₀ d).mp b)
    (show 0 ≤ 2^(K*step L n) * bare L n 0 by positivity)
  have i := mul_le_mul_of_nonneg_right w (mul_pos d q).le
  have k := mul_lt_mul_of_pos_left (u.trans_le (le_abs_self _))
    (show (0:ℝ) < 2^(2*height L n j) by positivity)
  linarith only [i,k,m,f]

end Mixing

#print axioms Mixing.long
#print axioms Mixing.tiny
end Arm
end ObliqueWilson.Time.Shear.Ward
