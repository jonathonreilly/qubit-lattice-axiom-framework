import StapleMatch
import StapleMicroscopic

/-! A matched subsequence in the small coefficient range must
lose its unscaled clover signal even at lag ten. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)

theorem room_mul (K : ℕ) : ∀ᶠ n in atTop, K * step L n ≤ L.B n := by
  filter_upwards [room_all L K] with n h
  have w := Nat.mul_le_mul_right (step L n) (Nat.lt_two_pow_self (n:=K)).le
  have q := h.2 K le_rfl
  unfold Shear.Probe.height at q
  have := h.1
  omega

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)
include g ok live

theorem tiny (C : ℝ) :
    ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
      C * 2^(L.B n) * unitLag L n (step L n) < 1 := by
  obtain ⟨δ,d,t⟩ := wrap L p g ok live
  have r : Tendsto (fun n => (2:ℝ)^step L n) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num)).comp (Mixing.long L)
  filter_upwards [t,room_mul L 5,r.eventually_ge_atTop (4*C/δ)] with n v a b
  intro small
  obtain ⟨_,z,f⟩ := v small
  have w := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2)
    (show step L n+L.B n ≤ 2*(L.B n-2*step L n) by omega)
  rw [pow_add,pow_mul,show (2:ℝ)^2=4 by norm_num] at w
  have m : 4*C*2^(L.B n) ≤ δ*4^(L.B n-2*step L n) := by
    have q := mul_le_mul_of_nonneg_right ((div_le_iff₀ d).mp b)
      (by positivity : 0 ≤ (2:ℝ)^(L.B n))
    linarith only [q,mul_le_mul_of_nonneg_left w d.le]
  linarith only [mul_le_mul_of_nonneg_right m z.le,f]

theorem microscopic (K : ℕ) : ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 →
    (2:ℝ)^K * unitLag L n 5 < 4 := by
  filter_upwards [tiny L p g ok live 1,room_mul L K,room_mul L 2,
    (Mixing.long L).eventually_ge_atTop 5] with n h a b c
  intro small
  by_contra! first
  have u := retention (N:=side L n) (B:=L.B n+1) (L.β n) rfl c (by omega) K first
  change 4 ≤ (2:ℝ)^(K*(step L n-4)) * unitLag L n (step L n) at u
  have w := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2)
    ((Nat.mul_le_mul_left K (Nat.sub_le (step L n) 4)).trans a)
  have z := pos_of_mul_pos_right (lt_of_lt_of_le (by norm_num : (0:ℝ) < 4) u)
    (by positivity)
  linarith only [u,mul_le_mul_of_nonneg_right w z.le,h small]

theorem exclude_small {ε : ℝ} (ep : 0 < ε)
    (witness : ∀ᶠ n in atTop, |L.β n| ≤ 1/64000 → ε ≤ unitLag L n 5) :
    ∀ᶠ n in atTop, 1/64000 < L.β n := by
  obtain ⟨K,k⟩ := pow_unbounded_of_one_lt (4/ε) (by norm_num : (1:ℝ) < 2)
  filter_upwards [witness,microscopic L p g ok live K] with n e m
  refine lt_of_not_ge fun b => ?_
  have a : |L.β n| ≤ 1/64000 := by rwa [abs_of_nonneg (L.bp n)]
  exact (m a).not_ge (((div_lt_iff₀ ep).mp k).le.trans
    (mul_le_mul_of_nonneg_left (e a) (by positivity)))

#print axioms tiny
#print axioms microscopic
#print axioms exclude_small
end ObliqueWilson.Time.Staple
