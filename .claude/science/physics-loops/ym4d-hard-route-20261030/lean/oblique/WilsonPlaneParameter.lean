import WilsonPlaneRare
import Mathlib.Topology.Order.IntermediateValue

/-! One physical step contains k lattice steps. The half-period has k². -/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare

def r (k : ℕ) : ℝ := 1 / (4 * (k:ℝ)^2)
def slow (k : ℕ) : ℝ := 1 - r k ^ 2

theorem pick {k : ℕ} (p : 0 < k) : ∃ u ∈ Set.Icc (0:ℝ) 1, u^k = 1/2 := by
  have y := intermediate_value_Icc (α:=ℝ) (f:=fun x : ℝ => x^k)
    (zero_le_one) (by fun_prop)
  exact y (show (1:ℝ)/2 ∈ Set.Icc ((0:ℝ)^k) (1^k) by simp [zero_pow p.ne']; norm_num)

def fast (k : ℕ) : ℝ := if h : 0 < k then (pick h).choose else 0

variable {k : ℕ} (h : 0 < k)
include h

theorem fast_pow : fast k ^ k = 1/2 := by
  rw [fast,dif_pos h]
  exact (pick h).choose_spec.2

theorem fast_range : 0 < fast k ∧ fast k ≤ 1 := by
  have b : fast k ∈ Set.Icc (0:ℝ) 1 := by rw [fast,dif_pos h]; exact (pick h).choose_spec.1
  refine ⟨b.1.lt_of_ne ?_,b.2⟩
  intro z
  have a := fast_pow h
  rw [← z,zero_pow h.ne'] at a
  norm_num at a

theorem r_range : 0 < r k ∧ r k ≤ 1/4 := by
  have b : (1:ℝ) ≤ k := by exact_mod_cast h
  unfold r
  exact ⟨by positivity,one_div_le_one_div_of_le (by norm_num) (by nlinarith)⟩

theorem slow_range : 0 < slow k ∧ slow k ≤ 1 := by
  obtain ⟨p,a⟩ := r_range h
  unfold slow
  constructor <;> nlinarith

theorem separation : 2 * r k ≤ 1 - fast k := by
  have a := one_add_mul_le_pow (show -2 ≤ fast k - 1 by linarith [(fast_range h).1]) k
  rw [add_sub_cancel,fast_pow h] at a
  have b : (1:ℝ) ≤ k := by exact_mod_cast h
  unfold r
  apply le_of_mul_le_mul_left _ (show 0 < (k:ℝ) by positivity)
  rw [show (k:ℝ)*(2*(1/(4*(k:ℝ)^2))) = 1/(2*(k:ℝ)) by field_simp; norm_num]
  exact (one_div_le_one_div_of_le (by norm_num : (0:ℝ) < 2)
    (by linarith : 2 ≤ 2*(k:ℝ))).trans (by linarith)

theorem slow_power {i : ℕ} (l : i ≤ 2*k^2) :
    1 - r k ≤ slow k ^ i := by
  have b : (i:ℝ) ≤ 2*(k:ℝ)^2 := by exact_mod_cast l
  obtain ⟨p,a⟩ := r_range h
  have e : 4*(k:ℝ)^2 * r k = 1 := by unfold r; field_simp
  have w := one_add_mul_le_pow (show -2 ≤ -(r k)^2 by nlinarith) i
  rw [← sub_eq_add_neg] at w
  apply le_trans _ w
  linarith only [p,mul_le_mul_of_nonneg_right b (sq_nonneg (r k)),
    congrArg (fun z : ℝ => z*r k) e]

#print axioms fast_pow
#print axioms r_range
#print axioms separation
#print axioms slow_power
end ObliqueWilson.Time.Rare
