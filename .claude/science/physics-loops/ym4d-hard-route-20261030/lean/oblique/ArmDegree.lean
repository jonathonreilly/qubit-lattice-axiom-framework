import ArmSpectralTest

/-! Retain r powers of the factor 1/4 in the recurrence when the
charge comparison has degree at least r+5. No extra radial
identity is used here. -/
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

variable {A : Axis} {D r : ℕ} (J : Rotation A D) (hr : 1 ≤ r) (hd : r+5 ≤ D)
  (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)

include upper in
theorem first_moment (k : ℕ) :
    reading A (k+1) ≤ 512 * 4^k * profile p k := by
  have a := FaceRay.support (a:=0) p (R_pos k) (R_pos (k+1))
  rw [Real.exp_zero,one_mul,sub_zero,one_mul] at a
  have b := (p.u (R (k+1))).bounds.2.2.2
  rw [p.derivative _ (R_pos _)] at b
  have c := upper _ (R_pos (k+1))
  have e : A.signal (R (k+1)) ≤ 2 * (p.u (R k)).V := by
    have v := (p.u (R (k+1))).bounds.1
    rw [R_succ] at a b c v ⊢
    linarith only [a,b,c,v]
  rw [reading,profile,scaled,← square_R]
  refine (mul_le_mul_of_nonneg_left e (by positivity : 0 ≤ R (k+1)^8)).trans ?_
  rw [R_succ]
  exact le_of_eq (by ring)

include hd in
theorem recurrence (k : ℕ) :
    4^r * W J (k+1) ≤ max (W J k) (1024 * 4^r * reading A k) := by
  have a : (4:ℝ)^r * 2^10 ≤ R (2*D) := by
    rw [show (4:ℝ) = 2^2 by norm_num,← pow_mul,← pow_add]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  rw [W,mul_max_of_nonneg _ _ (by positivity)]
  apply max_le_max
  · rw [← mul_div_assoc,div_le_iff₀ (R_pos _)]
    linarith only [mul_le_mul_of_nonneg_right a (W_nonnegative J k)]
  rw [reading,A.realize _ (R_pos _)]
  exact le_of_eq (by ring)

include hd in
theorem last_peak (d m : ℕ) {B : ℝ} (early : (4:ℝ)^(r*d)*W J (d+1) ≤ B)
    (late : B < 4^(r*(d+m)) * W J (d+m+1)) :
    ∃ k, d ≤ k ∧ k < d+m ∧ B < 4^(r*k) * (1024 * 4^r * reading A (k+1)) := by
  induction m with
  | zero => exact False.elim (late.not_ge early)
  | succ m ih =>
    rw [← Nat.add_assoc,Nat.mul_succ,pow_add,mul_assoc] at late
    have w := late.trans_le (mul_le_mul_of_nonneg_left (recurrence J hd (d+m+1))
      (show (0:ℝ) ≤ 4^(r*(d+m)) by positivity))
    rw [mul_max_of_nonneg _ _ (by positivity)] at w
    rcases lt_max_iff.mp w with a|a
    · obtain ⟨k,l,b,t⟩ := ih a
      exact ⟨k,l,by omega,t⟩
    exact ⟨d+m,by omega,by omega,a⟩

#print axioms first_moment
#print axioms recurrence
#print axioms last_peak
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
