import ArmSample

/-! One tolerance on all entries of a finite list controls
the signed test, including its negative endpoint. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)

theorem signed_bound {m : ℕ} {δ p : ℝ} (hd : 0 ≤ δ) (hp : 0 ≤ p)
    {f g : ℕ → ℝ} (e : ∀ j ≤ m, |f j - g j| ≤ δ*p) :
    signed f m ≤ signed g m + m * (65 * R m ^ 8 * δ) * p := by
  have w (j) (h : j ∈ range m) :
      R j ^ 8 * (f j - 64 * f (j+1)) ≤
        R j ^ 8 * (g j - 64 * g (j+1)) + 65 * R m^8 * δ * p := by
    have a := mem_range.mp h
    have b : R j ≤ R m := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2) a.le
    have c := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (R_pos j).le b 8)
      (mul_nonneg hd hp)
    have r := (abs_le.mp (e j a.le)).2
    have s := (abs_le.mp (e (j+1) a)).1
    linarith only [c,mul_le_mul_of_nonneg_left r (by positivity : 0 ≤ R j^8),
      mul_le_mul_of_nonneg_left s (by positivity : 0 ≤ R j^8)]
  have t := sum_le_sum w
  rw [sum_add_distrib,sum_const,nsmul_eq_mul,card_range,← mul_assoc (m:ℝ)] at t
  exact t

theorem transfer_list {m : ℕ} {ε δ : ℝ} (ep : 0 ≤ ε) (hd : 0 ≤ δ)
    (small : δ ≤ 1/2) (rate : 65 * R m ^ 8 * δ ≤ ε/4)
    {f g : ℕ → ℝ} (p : 0 ≤ g 0) (e : ∀ j ≤ m, |f j - g j| ≤ δ*g 0)
    (r : signed g m ≤ m * (ε/4) * g 0) :
    signed f m ≤ m * ε * f 0 := by
  have a := (abs_le.mp (e 0 (Nat.zero_le _))).1
  have t : g 0 ≤ 2 * f 0 := by linarith only [a,mul_le_mul_of_nonneg_right small p]
  have h := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left rate
    (Nat.cast_nonneg m)) p
  linarith only [signed_bound hd p e,r,h,mul_le_mul_of_nonneg_left t
    (mul_nonneg (Nat.cast_nonneg m) ep)]

theorem whole {n m s : ℕ} {K δ : ℝ} (k : Budget (L.β n) (side L n) s K)
    (hd : 0 ≤ δ) (small : δ ≤ 1) (charge : 81*K ≤ δ^2 * spatialLag L n s 0)
    (h : 4 ≤ step L n ∧ ∀ j ≤ m, 4 * height L n j ≤ L.B n + 1) :
    ∀ j ≤ m, |bare L n j - spatialLag L n s j| ≤ δ * spatialLag L n s 0 := by
  have z : height L n 0 = step L n := by simp [Probe.height]
  unfold spatialLag at *
  rw [z] at charge
  intro j hj
  rw [z]
  exact uniform _ (B:=L.B n+1) rfl (L.bp n) k hd small h.1
    (Nat.le_mul_of_pos_left _ (by positivity)) (h.2 j hj) charge

#print axioms signed_bound
#print axioms transfer_list
#print axioms whole
end Arm
end ObliqueWilson.Time.Shear.Ward
