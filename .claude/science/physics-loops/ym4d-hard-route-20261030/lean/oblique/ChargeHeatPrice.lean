import ChargeHeatStep

/-! Match the exponential tail to the polynomial order at time t.
The price of a dyadic strip is summable after multiplication by t^(2D). -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

def degree (D : ℕ) := 2*D + 1
def base (D : ℕ) (t : ℝ) := (degree D : ℝ) / t
def limitCost (D : ℕ) (V : ℝ) := V^2 * (1+4*(degree D:ℝ))^(2*D)

variable {t : ℝ} (ht : 0 < t) (l : t ≤ 1) (D n : ℕ)

theorem degree_pos (D : ℕ) : (0:ℝ) < degree D := by unfold degree; positivity

include ht in
theorem base_pos : 0 < base D t := div_pos (degree_pos _) ht

include ht in
theorem damp_cost :
    Real.exp (-t * height (base D t) n) ≤ 1 / R n ^ degree D := by
  have p := R_pos n
  have d := degree_pos D
  rw [neg_mul,Real.exp_neg,one_div]
  apply inv_anti₀ (pow_pos p _)
  have h : R n ≤ Real.exp (2*R n) := by linarith [Real.add_one_le_exp (2*R n)]
  refine (pow_le_pow_left₀ p.le h (degree D)).trans_eq ?_
  rw [← Real.exp_nat_mul,height,base]
  congr 1
  field_simp

include ht l in
theorem scale_cost (V : ℝ) :
    t^(2*D) * (V * (1+height (base D t) (n+1))^D)^2 ≤
      limitCost D V * R n ^ (2*D) := by
  have d := degree_pos D
  have p := R_pos n
  have a : t * (1+height (base D t) (n+1)) ≤ (1+4*(degree D:ℝ)) * R n := by
    have q : t * height (base D t) (n+1) = 4 * degree D * R n := by
      rw [height,R_succ,base]
      field_simp
      ring
    linarith [R_ge_one n]
  have b := base_pos ht D
  have := b.trans (height_gt b (n+1))
  rw [limitCost,mul_pow V,← pow_mul,mul_comm D 2,mul_left_comm,
    ← mul_pow,mul_assoc,← mul_pow]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) a _) (sq_nonneg _)

include ht l in
theorem strip_cost (V : ℝ) :
    t^(2*D) * (Real.exp (-t * height (base D t) n) *
      (V * (1+height (base D t) (n+1))^D)^2) ≤ limitCost D V / R n := by
  rw [mul_left_comm]
  have := R_pos n
  refine (mul_le_mul (damp_cost ht D n) (scale_cost ht l D n V)
    (by positivity) (by positivity)).trans_eq ?_
  rw [degree,pow_succ]
  field_simp

#print axioms damp_cost
#print axioms scale_cost
#print axioms strip_cost
end StressCharge.Wightman.Pulse
