import WilsonTimeGap

/-! With quantified control of all earlier readings, one sufficiently
small reading gives a lower bound for every positive energy. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)

theorem later (A : Axis) (j k : ℕ) : StressCharge.reading A (j+k) ≤ 1024^k * StressCharge.reading A j := by
  have t := A.decay _ _ (R_pos j) (show R j ≤ R (j+k) from
    pow_le_pow_right₀ (by norm_num) (by omega))
  have eq (i : ℕ) : StressCharge.reading A i = R i ^ 10 * A.Q (R i) := by
    rw [StressCharge.reading,A.realize _ (R_pos _)]
    ring
  rw [eq,eq]
  apply (mul_le_mul_of_nonneg_left t (pow_nonneg (R_pos _).le 10)).trans
  rw [show R (j+k) = R j * R k from pow_add _ _ _,mul_pow,
    show R k ^ 10 = 1024^k by unfold R; rw [← pow_mul,Nat.mul_comm,pow_mul]; norm_num]
  exact le_of_eq (by ring)

include hd in
theorem window (j r : ℕ) (old : W P j ≤ 4^r * floorW P)
    (current : 1024^r * StressCharge.reading A j ≤ floorW P) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (j+r)) ≤ e := by
  intro e he hp
  by_contra! low
  have lt := paid P _ e he hp low _ le_rfl
  obtain ⟨k,hk,v⟩ := scale_hit P hd j r old (mul_lt_mul_of_pos_left lt (by positivity))
  have x : 4096 * (4:ℝ)^k * 1024^k ≤ 4^r * 1024^r := by
    rw [← mul_pow,mul_assoc,← mul_pow]
    norm_num
    rw [← pow_succ']
    exact pow_le_pow_right₀ (by norm_num) hk
  refine (not_le_of_gt v) ?_
  refine (mul_le_mul_of_nonneg_left (later A j k) (by positivity :
    (0:ℝ) ≤ 4096 * 4^k)).trans ?_
  rw [← mul_assoc]
  refine (mul_le_mul_of_nonneg_right x (reading_pos j)).trans ?_
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left current (by positivity)

#print axioms later
#print axioms window
end ObliqueWilson.Time.Curvature
