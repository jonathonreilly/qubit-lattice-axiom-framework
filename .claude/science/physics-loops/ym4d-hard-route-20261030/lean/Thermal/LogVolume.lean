import Thermal.GridPartition
import Thermal.Propagation
import ShortSteps.ParityTorus

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps Filter
noncomputable section

theorem volume_log {β : ℝ} (hβ : 1 ≤ β) (hl : 1 ≤ Real.log β) (t : ℕ) (R : Box) :
    -352 * sites R * Real.log β * t ≤ Real.log (Z β t R) := by
  have he : Fintype.card (Site (sides t R)) = sites R*t := by
    unfold Site
    rw [Fintype.card_pi]
    simp only [Fintype.card_fin,Fin.prod_univ_four]
    change t*R.x*R.y*R.z = R.x*R.y*R.z*t
    ring
  apply (Real.le_log_iff_exp_le (partition_pos _ _)).mpr
  refine le_trans ?_ (grid_partition hβ hl (sides t R))
  rw [he]
  push_cast
  exact le_of_eq (congrArg Real.exp (by ring))

theorem short_volume {β : ℝ} (hb : 0 < β) (hβ : 1 ≤ β) (hl : 1 ≤ Real.log β)
    {R : Box} (hR : R.Valid) :
    1 + ((torusData β hb).spectrum R).thermal 3 ≤ Real.exp (1056 * sites R * Real.log β) := by
  let B := (torusData β hb).spectrum R
  have ht : -352 * sites R * Real.log β ≤ Real.log B.top := by
    apply ge_of_tendsto B.log_weight_limit
    filter_upwards [eventually_ge_atTop 3] with t ht
    unfold B
    rw [torusData_weight _ _ _ hR ht,le_div_iff₀ (by
      exact_mod_cast (show 0 < t by omega) : (0:ℝ) < t)]
    exact volume_log hβ hl _ _
  have hz : Real.log (B.weight 3) ≤ 0 := by
    unfold B
    rw [torusData_weight _ _ _ hR le_rfl]
    exact Real.log_nonpos (Z_bounds β hb _ _).1.le (Z_bounds β hb _ _).2
  rw [B.log_weight] at hz
  push_cast at hz
  change 1 + B.thermal 3 ≤ _
  apply (Real.log_le_iff_le_exp (by linarith [B.thermal_nonneg 3] : 0 < 1 + B.thermal 3)).mp
  linarith only [hz,ht]

theorem time_window {r δ C : ℝ} (hr : 0 < r) (hd : 0 < δ) (hc : 0 < C) :
    ∀ᶠ β : ℝ in atTop, ∃ t : ℕ, 3 ≤ t ∧ C * Real.log β ≤ r * t ∧
      C * Real.log β * (t:ℝ)^2 ≤ β * δ := by
  let A := C/r+3
  have ha : 3 ≤ A := le_add_of_nonneg_left (by positivity)
  let B := 256 * C * (A+1)^2 / δ
  filter_upwards [eventually_ge_atTop (Real.exp 1),eventually_ge_atTop (Real.exp B)]
    with β h₁ h₂
  have hb := (Real.exp_pos _).trans_le h₁
  let x := Real.log β
  have hx : 1 ≤ x := (Real.le_log_iff_exp_le hb).mpr h₁
  have hx0 : 0 < x := by linarith
  have hx' : B ≤ x := (Real.le_log_iff_exp_le hb).mpr h₂
  let t := ⌈A*x⌉₊
  have ht : A*x ≤ t := Nat.le_ceil _
  have hp := mul_le_mul ha hx (by norm_num) (by linarith)
  have hh : (t:ℝ) ≤ (A+1)*x := by
    have : (t:ℝ) < A*x + 1 := Nat.ceil_lt_add_one (by linarith)
    linarith
  have he : x^4 ≤ 256 * β := by
    have hu := pow_le_pow_left₀ (by linarith : 0 ≤ x/4+1) (Real.add_one_le_exp (x/4)) 4
    rw [← Real.exp_nat_mul,show (↑(4:ℕ):ℝ) * (x/4) = x by push_cast; ring,
      show Real.exp x = β from Real.exp_log hb] at hu
    linarith only [hu,pow_le_pow_left₀ (by linarith : 0 ≤ x/4)
      (by linarith : x/4 ≤ x/4+1) 4]
  refine ⟨t,by exact_mod_cast (by linarith : (3:ℝ) ≤ t),?_,?_⟩
  · rw [← div_le_iff₀' hr, mul_div_right_comm]
    exact le_trans (mul_le_mul_of_nonneg_right (by unfold A; linarith : C/r ≤ A)
      (by linarith : 0 ≤ x)) ht
  · have hs := (div_le_iff₀ hd).mp hx'
    refine le_trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Nat.cast_nonneg _) hh 2)
      (mul_nonneg hc.le (by linarith : 0 ≤ x))) ?_
    linarith only [mul_le_mul_of_nonneg_right hs (by positivity : 0 ≤ x^3),
      mul_le_mul_of_nonneg_right he hd.le]

#print axioms volume_log
#print axioms short_volume
#print axioms time_window
end
end GapChain.Thermal
