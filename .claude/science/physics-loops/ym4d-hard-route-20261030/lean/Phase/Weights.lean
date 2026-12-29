import Quadratic

open Filter MeasureTheory
open scoped Topology

namespace Phase
noncomputable section

variable {I : Type*} [Fintype I]

def coeffWeight (d : I → ℕ) (e : ℝ) (z : I → ℂ) := ∑ i, ‖z i‖^2 * e^(d i)

def raise (d : I → ℕ) (i : Bool × I) :=
  if i.1 then d i.2 + 1 else d i.2

theorem weight_eq (d : I → ℕ) (e : ℝ) (z : Bool × I → ℂ) :
    coeffWeight (raise d) e z = coeffWeight d e (corner false z) + coeffWeight d e (corner true z) * e := by
  unfold coeffWeight
  rw [Fintype.sum_prod_type,Fintype.sum_bool,Finset.sum_mul,add_comm]
  simp only [raise,corner,if_true,Bool.false_eq_true,if_false,pow_succ,mul_assoc]

theorem weight_scale (d : I → ℕ) (e : ℝ) (c : ℂ) (z : I → ℂ) :
    coeffWeight d e (c • z) = ‖c‖^2 * coeffWeight d e z := by
  simp only [coeffWeight,Finset.mul_sum,Pi.smul_apply,norm_smul,mul_pow,mul_assoc]

theorem weight_zero (d : I → ℕ) (e : ℝ) : coeffWeight d e 0 = 0 := by simp [coeffWeight]

theorem weight_limit {e : ℕ → ℝ} {a : ℝ} (d : I → ℕ) (he : Tendsto e atTop (𝓝 a))
    {z : ℕ → I → ℂ} {u : I → ℂ} (hz : Tendsto z atTop (𝓝 u)) :
    Tendsto (fun n => coeffWeight d (e n) (z n)) atTop (𝓝 (coeffWeight d a u)) := by
  exact tendsto_finsetSum _ fun i _ => (((tendsto_pi_nhds.mp hz i).norm).pow 2).mul (he.pow _)

theorem weight_ratio {s u v : ℝ} (hs : 0 ≤ s) (hs' : s ≤ 1) (hu : 0 ≤ u)
    (hv : 0 ≤ v) (he : v ≤ s*u) (d : I → ℕ) (z : I → ℂ) (k : ℕ)
    (hk : ∀ i, z i ≠ 0 → k ≤ d i) :
    coeffWeight d v z ≤ s^k * coeffWeight d u z := by
  unfold coeffWeight
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  by_cases hz : z i = 0
  · simp [hz]
  have hh := pow_le_pow_of_le_one hs hs' (hk i hz)
  have hl := pow_le_pow_left₀ hv he (d i)
  rw [mul_pow] at hl
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (hl.trans (mul_le_mul_of_nonneg_right hh
    (pow_nonneg hu _))) (sq_nonneg _)

#print axioms weight_eq
#print axioms weight_scale
#print axioms weight_zero
#print axioms weight_limit
#print axioms weight_ratio
end
end Phase
