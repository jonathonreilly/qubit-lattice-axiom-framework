import Sparse
import Example

/-! Check the new test on the scalar comparison from Excitation.
These are explicit functions of displacements and integer ages. -/

open Filter Excitation
namespace Momentum
noncomputable section

theorem sample_cost (k N : ℕ) {a : ℝ} (ha : |a| ≤ N) :
    slow k - sample (axis a) k ≤ costAt N * (slow k - slow (k+1)) := by
  let D := ((k:ℝ)+1) * (k+2)
  let R := a^2/4
  have hd : 0 < D := by unfold D; positivity
  have hr : 0 ≤ R := by unfold R; positivity
  have he : slow k - slow (k+1) = (1/D) * (2 / ((k:ℝ)+3)) := by
    unfold slow D
    push_cast
    ring_nf
    field_simp
    ring
  have hx : slow k - sample (axis a) k = (1/D) * (R/(D+R)) := by
    change 1 / D - 1 / (D + (a^2 + (0:ℝ)^2 + 0^2)/4) = _
    rw [zero_pow (by decide : (2:ℕ) ≠ 0),add_zero,add_zero]
    change 1 / D - 1 / (D + R) = _
    field_simp
    ring
  rw [he,hx,mul_left_comm (costAt N)]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  have hq : ((k:ℝ)+1) * |a| ≤ D+R := by
    unfold D R
    linarith only [sq_nonneg (|a| - 2*((k:ℝ)+1)),sq_abs a,Nat.cast_nonneg (α := ℝ) k]
  have hR : R / (D+R) ≤ |a| / (4*((k:ℝ)+1)) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have hw := mul_le_mul_of_nonneg_left hq (abs_nonneg a)
    rw [← mul_assoc,mul_comm |a|,mul_assoc _ |a|,← sq,sq_abs] at hw
    unfold R at hw ⊢
    linarith only [hw]
  apply hR.trans
  unfold costAt
  field_simp
  nlinarith [abs_nonneg a,Nat.cast_nonneg (α := ℝ) k,Nat.cast_nonneg (α := ℝ) N]

theorem sample_floor {k N : ℕ} (hk : N ≤ k) {a : ℝ} (ha : |a| ≤ N) :
    diff slow k ≤ sample (axis a) k := by
  have ha' : |a| ≤ (k:ℝ) := ha.trans (by exact_mod_cast hk)
  have he := pow_le_pow_left₀ (abs_nonneg a) ha' 2
  rw [sq_abs] at he
  let D := ((k:ℝ)+1)*(k+2)
  have hd : 0 < D := by unfold D;positivity
  rw [slow_diff]
  change 6 / (D*(k+3)*(k+4)) ≤ 1 / (D+(a^2+(0:ℝ)^2+0^2)/4)
  rw [div_le_div_iff₀ (by positivity) (by positivity),one_mul]
  have hD : a^2 ≤ D := by
    unfold D
    linarith [Nat.cast_nonneg (α := ℝ) k]
  have h : (12:ℝ) ≤ ((k:ℝ)+3)*(k+4) := by
    nlinarith [Nat.cast_nonneg (α := ℝ) k]
  linarith only [hD,hd,mul_le_mul_of_nonneg_left h hd.le]

theorem sample_obstruction (N : ℕ) (B : ℝ) :
    ∀ᶠ k in atTop, ∀ a : ℝ, |a| ≤ N → ratio N ^ k * B < sample (axis a) k := by
  have h : ¬ ∃ᶠ k in atTop, diff slow k ≤ ratio N ^ k * B :=
    fun hh => slow_fails (ratio_bounds N).1 (ratio_bounds N).2 ⟨B,hh⟩
  filter_upwards [not_frequently.mp h,eventually_ge_atTop N] with k hk hn a ha
  exact (lt_of_not_ge hk).trans_le (sample_floor hn ha)

#print axioms sample_cost
#print axioms sample_floor
#print axioms sample_obstruction
end
end Momentum
