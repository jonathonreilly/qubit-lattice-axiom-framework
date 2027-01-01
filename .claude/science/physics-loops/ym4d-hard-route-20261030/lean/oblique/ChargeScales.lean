import ChargePair

/-! Scalar estimates for the dyadic intermediate energies. The first
separation is 1/(4 R_j R_i). Each doubling at least doubles it. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

local notation "cut" => StressCharge.band
variable (j i n D : ℕ)

def radius (j i : ℕ) : ℝ := 8 * 4^i * R j
def level (j i n : ℕ) : ℝ := R n * cut j i
def order (D : ℕ) : ℕ := 2*D+24

theorem R_ge_one (n : ℕ) : 1 ≤ R n := one_le_pow₀ (by norm_num)

theorem radius_pos : 0 < radius j i := by
  have := R_pos j
  unfold radius
  positivity

theorem cut_pos : 0 < cut j i := by
  have := R_pos j
  have := R_pos i
  unfold StressCharge.band
  positivity

theorem level_zero : level j i 0 = cut j i := by simp [level,R]

theorem level_step : level j i n ≤ level j i (n+1) := by
  unfold level
  rw [R_succ]
  exact mul_le_mul_of_nonneg_right (by linarith [R_pos n]) (cut_pos j i).le

theorem level_limit : Tendsto (level j i) atTop atTop :=
  (tendsto_pow_atTop_atTop_of_one_lt (show (1:ℝ) < 2 by norm_num)).atTop_mul_const
    (cut_pos j i)

theorem level_sep :
    2 * (R n * R i) ≤ radius j i * (level j i n - cut j (i+1)) := by
  have h := R_pos i
  have g := R_pos j
  have e : (4:ℝ)^i = R i ^ 2 := by rw [R,← pow_mul,mul_comm i,pow_mul]; norm_num
  calc
    _ = radius j i * (R n * (cut j i - cut j (i+1))) := by
      unfold radius StressCharge.band
      rw [R_succ i,e]
      field_simp
      ring
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (radius_pos j i).le
      rw [mul_sub]
      exact sub_le_sub_left (le_mul_of_one_le_left (cut_pos _ _).le (R_ge_one n)) _

theorem level_gap : cut j (i+1) < level j i n := by
  have p := mul_pos (by norm_num : (0:ℝ)<2) (mul_pos (R_pos n) (R_pos i))
  exact sub_pos.mp (pos_of_mul_pos_right (p.trans_le (level_sep j i n)) (radius_pos j i).le)

theorem level_weight : 1 + R j * level j i (n+1) ≤ 3 * R n := by
  have h : 1/R i ≤ 1 := (div_le_self zero_le_one (R_ge_one i))
  have a := R_pos j
  have e : R j * level j i (n+1) = R n * (1+1/R i) := by
    rw [level,R_succ,StressCharge.band]
    field_simp
  rw [e]
  linarith [R_ge_one n,mul_le_mul_of_nonneg_left h (R_pos n).le]

theorem factor :
    (2/(radius j i*(level j i n - cut j (i+1))))^(order D) *
      (1 + R j * level j i (n+1))^(2*D) ≤
      3^(2*D) / (4^i)^12 / R n := by
  have h := R_pos i
  have g := R_pos n
  have r := radius_pos j i
  have l := sub_pos.mpr (level_gap j i n)
  have a : 2/(radius j i*(level j i n - cut j (i+1))) ≤ 1/(R n*R i) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity),one_mul]
    exact level_sep j i n
  have p := R_pos j
  have q := (cut_pos j (i+1)).trans (level_gap j i (n+1))
  refine (mul_le_mul (pow_le_pow_left₀ (by positivity) a (order D))
    (pow_le_pow_left₀ (by positivity) (level_weight j i n) (2*D))
    (by positivity) (by positivity)).trans ?_
  have e : ((4:ℝ)^i)^12 = R i ^24 := by
    rw [show (4:ℝ)^i = R i ^ 2 by rw [R,← pow_mul,mul_comm i,pow_mul]; norm_num,
      ← pow_mul]
  rw [one_div,inv_pow,mul_pow,mul_pow,inv_mul_le_iff₀ (by positivity),e]
  have a1 : R n ^ (2*D) * R n ≤ R n ^ order D := by
    rw [← pow_succ]
    exact pow_le_pow_right₀ (R_ge_one n) (by unfold order; omega)
  have a2 : R i ^ 24 ≤ R i ^ order D :=
    pow_le_pow_right₀ (R_ge_one i) (by unfold order; omega)
  field_simp
  nlinarith only [mul_le_mul a1 a2 (by positivity) (by positivity)]

#print axioms level_limit
#print axioms level_sep
#print axioms level_weight
#print axioms factor
end StressCharge.Wightman
