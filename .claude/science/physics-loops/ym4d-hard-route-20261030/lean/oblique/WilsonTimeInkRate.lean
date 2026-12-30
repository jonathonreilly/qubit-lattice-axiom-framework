import WilsonTimeInkDifference

/-!
A component whose correlation length is comparable to t
supplies a quantitative lower bound at scale t.
-/
noncomputable section
namespace ObliqueWilson.Time.Ink
open Regular

def speed (t : ℕ) : ℝ := 1 - 1 / (4 * (t:ℝ))

variable {t N : ℕ} (lo : 1 ≤ t)
include lo

theorem range : 1/2 ≤ speed t ∧ speed t < 1 := by
  have a : (1:ℝ) ≤ t := by exact_mod_cast lo
  have b : 0 < (t:ℝ) := by linarith
  have c : 1 / (4 * (t:ℝ)) ≤ 1/2 := by field_simp; linarith
  unfold speed
  constructor
  · linarith
  exact sub_lt_self _ (by positivity)

theorem hold : 1/2 ≤ speed t ^ (2*t-1) := by
  have tp : 0 < (t:ℝ) := by exact_mod_cast lo
  obtain ⟨a,b⟩ := range lo
  have v := one_add_mul_le_pow (a:=speed t - 1) (by linarith) (2*t)
  rw [add_sub_cancel,Nat.cast_mul,Nat.cast_ofNat] at v
  apply le_trans _ (pow_le_pow_of_le_one (by linarith : 0 ≤ speed t) b.le
    (Nat.sub_le (2*t) 1))
  apply le_trans _ v
  rw [speed]
  field_simp
  linarith

theorem step_size : 1/4 ≤ (t:ℝ) * (1-speed t ^ 2) := by
  have tp : 0 < (t:ℝ) := by exact_mod_cast lo
  obtain ⟨a,b⟩ := range lo
  have f : speed t ^ 2 ≤ speed t := by nlinarith only [a,b]
  apply le_trans _ (mul_le_mul_of_nonneg_left (sub_le_sub_left f 1) tp.le)
  rw [speed]
  field_simp
  linarith

theorem lower (fit : 2*(t+8) < N) :
    1 ≤ (1024 * 4^8) * (t:ℝ)^2 * localCost (read (speed t) N) t := by
  have tp : 0 < (t:ℝ) := by exact_mod_cast lo
  obtain ⟨a,b⟩ := range lo
  have rp : 0 < speed t := by linarith
  have v : 1/2 ≤ speed t ^ (2*t-1) + speed t ^ (N-2*(t+8)-1) :=
    (hold lo).trans (le_add_of_nonneg_right (by positivity))
  have w := mul_le_mul (pow_le_pow_left₀ (by norm_num) (step_size lo) 8)
    v (by norm_num) (by positivity)
  have d : speed t ^ N ≤ 1 := pow_le_one₀ rp.le b.le
  have amp : 1 ≤ 512*(t:ℝ)^2 * amplitude (speed t) N := by
    have e : ((1-speed t)/4)^2 = 1/(256*(t:ℝ)^2) := by
      rw [speed]
      field_simp
      ring
    rw [amplitude,e]
    field_simp
    linarith only [d]
  rw [cost_eq _ _ _ lo fit]
  linarith only [mul_le_mul amp w (by norm_num) (by positivity)]

#print axioms range
#print axioms hold
#print axioms step_size
#print axioms lower
end ObliqueWilson.Time.Ink
