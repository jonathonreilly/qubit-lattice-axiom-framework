import Orbit

/-! Test the proposed inference from an inverse-square bound alone.
This scalar sequence is not asserted to come from a Wilson measure. -/

open Filter
open scoped Topology

namespace Excitation
noncomputable section

def slow (k : ℕ) : ℝ := 1 / (((k:ℝ)+1)*(k+2))

theorem slow_diff (k : ℕ) :
    diff slow k = 6 / (((k:ℝ)+1)*(k+2)*(k+3)*(k+4)) := by
  unfold diff slow
  push_cast
  ring_nf
  field_simp
  ring

theorem slow_ratio (k : ℕ) :
    diff slow (k+1) = ((k:ℝ)+1)/(k+5) * diff slow k := by
  rw [slow_diff,slow_diff]
  push_cast
  ring_nf
  field_simp
  ring

theorem slow_curved (r : ℝ) : Curvature (diff slow) r := by
  intro k
  let q : ℕ → ℝ := fun i => ((i:ℝ)+1)/(i+5)
  have hq : q k ≤ q (k+1) := by
    dsimp [q]
    push_cast
    field_simp
    linarith
  have h (j : ℕ) : diff slow (j+1) = q j * diff slow j := slow_ratio j
  have hpos (i : ℕ) : 0 < diff slow i := by rw [slow_diff]; positivity
  have ha := mul_le_mul_of_nonneg_right hq (hpos (k+1)).le
  rw [← h (k+1),h k] at ha
  rw [h k]
  linarith only [ha,mul_nonneg (sq_nonneg (q k - r)) (hpos k).le]

theorem slow_fails {r : ℝ} (hr : 0 < r) (hlt : r < 1) :
    ¬ RareBound (diff slow) r := by
  rintro ⟨B,hB⟩
  have lim : Tendsto (fun k : ℕ => (k:ℝ)^4 / (r⁻¹)^k * (625*B)) atTop (𝓝 0) := by
    simpa only [zero_mul] using (tendsto_pow_const_div_const_pow_of_one_lt 4
      (one_lt_inv₀ hr |>.mpr hlt)).mul_const (625*B)
  obtain ⟨k,hk,hk₁,hk₂⟩ := (hB.and_eventually ((eventually_ge_atTop 1).and
    (lim.eventually_lt_const (show (0:ℝ) < 6 by norm_num)))).exists
  rw [slow_diff] at hk
  have hk' : (1:ℝ) ≤ k := by exact_mod_cast hk₁
  have hb := (div_le_iff₀ (by positivity)).mp hk
  have hpos : 0 ≤ r^k * B := le_trans (by positivity) hk
  have hu : ((k:ℝ)+1)*(k+2)*(k+3)*(k+4) ≤ (5*k)^4 := by
    rw [show (5*(k:ℝ))^4 = (5*k)*(5*k)*(5*k)*(5*k) by ring]
    gcongr <;> linarith
  have hx := hb.trans (mul_le_mul_of_nonneg_left hu hpos)
  rw [inv_pow,div_inv_eq_mul] at hk₂
  linarith only [hx,hk₂]

#print axioms slow_diff
#print axioms slow_ratio
#print axioms slow_curved
#print axioms slow_fails
end
end Excitation
