import PrepareAxis

/-! The two dyadic parameters have independent powers in the
derivative estimate. The same k must dominate 24 and 2P+1. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation.Reserve
open StressCharge.Wightman
local notation "cut" => StressCharge.band

theorem separated (j i n k P : ℕ) (iteration : 24 ≤ k) (summable : 2*P+1 ≤ k) :
    (2/(radius j i*(level j i n - cut j (i+1))))^k *
      (1 + R j * level j i (n+1))^(2*P) ≤
      3^(2*P) / (4^i)^12 / R n := by
  have h := R_pos i
  have g := R_pos n
  have r := radius_pos j i
  have l := sub_pos.mpr (level_gap j i n)
  have a : 2/(radius j i*(level j i n - cut j (i+1))) ≤ 1/(R n*R i) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity),one_mul]
    exact level_sep j i n
  have p := R_pos j
  have q := (cut_pos j (i+1)).trans (level_gap j i (n+1))
  refine (mul_le_mul (pow_le_pow_left₀ (by positivity) a k)
    (pow_le_pow_left₀ (by positivity) (level_weight j i n) (2*P))
    (by positivity) (by positivity)).trans ?_
  have e : ((4:ℝ)^i)^12 = R i ^24 := by
    rw [show (4:ℝ)^i = R i ^ 2 by rw [R,← pow_mul,mul_comm i,pow_mul]; norm_num,
      ← pow_mul]
  rw [one_div,inv_pow,mul_pow,mul_pow,inv_mul_le_iff₀ (by positivity),e]
  have a1 : R n ^ (2*P) * R n ≤ R n ^ k := by
    rw [← pow_succ]
    exact pow_le_pow_right₀ (R_ge_one n) summable
  have a2 : R i ^ 24 ≤ R i ^ k := pow_le_pow_right₀ (R_ge_one i) iteration
  field_simp
  nlinarith only [mul_le_mul a1 a2 (by positivity) (by positivity)]

#print axioms separated
end StressCharge.Preparation.Reserve
