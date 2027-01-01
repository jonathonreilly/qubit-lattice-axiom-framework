import ChargeCriterion

/-! A short positive time average at a physical energy u. The frequency
cutoffs start at twice u. Two spare derivatives pay for convergence
even after weighting by one power of the output frequency. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

def count (D : ℕ) := D + 2
def spanTime (D : ℕ) (u : ℝ) : ℝ := 1 / (16 * count D * u)
def height (u : ℝ) (n : ℕ) := 2 * R n * u
def price (D : ℕ) : ℝ := 2 * (32 * count D) ^ count D * 4^D
def cost (D : ℕ) : ℝ := 2 * 2^D + 8 * price D
def weight (D j : ℕ) (u : ℝ) := (1 + R j * u)^D

variable {u : ℝ} (hu : 0 < u) (n j D : ℕ)

theorem count_pos (D : ℕ) : (0:ℝ) < count D := by unfold count; positivity
theorem price_pos (D : ℕ) : 0 < price D := by
  have := count_pos D
  unfold price
  positivity

theorem cost_pos (D : ℕ) : 0 < cost D := by
  have := price_pos D
  unfold cost
  positivity

include hu

theorem span_pos : 0 < spanTime D u := by
  have := count_pos D
  unfold spanTime
  positivity

theorem weight_pos : 0 < weight D j u := by
  have := R_pos j
  unfold weight
  positivity

theorem height_gt : u < height u n := by
  unfold height
  nlinarith [R_ge_one n]

theorem height_le : height u n ≤ height u (n+1) := by
  unfold height
  rw [R_succ]
  linarith [mul_pos (R_pos n) hu]

theorem height_limit : Tendsto (height u) atTop atTop := by
  have t : Tendsto R atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)
  exact (t.const_mul_atTop (by norm_num : (0:ℝ)<2)).atTop_mul_const hu

theorem start : weight D j (height u 0) ≤ 2^D * weight D j u := by
  have := R_pos j
  rw [weight,weight,← mul_pow,height,show R 0 = 1 by rfl]
  apply pow_le_pow_left₀ (by positivity)
  linarith

theorem factor :
    2 * (2 / (spanTime D u * (height u n - u))) ^ count D *
      weight D j (height u (n+1)) ≤ price D * weight D j u / (R n)^2 := by
  have hn := R_pos n
  have hj := R_pos j
  have hd := count_pos D
  have h := sub_pos.mpr (height_gt hu n)
  have t := span_pos hu D
  have l : 2 / (spanTime D u * (height u n - u)) ≤ 32 * count D / R n := by
    rw [div_le_div_iff₀ (by positivity) hn,spanTime,height]
    field_simp
    nlinarith [R_ge_one n]
  have m : 1 + R j * height u (n+1) ≤ 4*R n*(1 + R j * u) := by
    rw [height,R_succ]
    linarith [R_ge_one n]
  have := hu.trans (height_gt hu (n+1))
  unfold weight
  refine (mul_le_mul (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) l _)
    (by norm_num)) (pow_le_pow_left₀ (by positivity) m _) (by positivity) (by positivity)).trans_eq ?_
  rw [price,div_pow,mul_pow (4 * R n),mul_pow 4,show R n ^ count D = R n ^ D * R n ^ 2
    by rw [count,pow_add]]
  field_simp

#print axioms height_limit
#print axioms start
#print axioms factor
end StressCharge.Wightman.Pulse
