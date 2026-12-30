import Thermal.Window
import ShortSteps.Application
import ShortSteps.Band

namespace GapChain.Thermal
open ShortSteps Wilson.Assembly
noncomputable section

theorem pressure_bounds {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n) :
    0 ≤ pressure n β ∧ pressure n β ≤ 2 * (torusData β hβ).seed n := by
  have hb : 3 ≤ 2*n := by omega
  have hv : (cube (2*n)).Valid := ⟨hb,hb,hb⟩
  let B := (torusData β hβ).spectrum (cube (2*n))
  have he : pressure n β =
      2 * Real.log (1 + B.thermal n) - Real.log (1 + B.thermal (2*n)) := by
    unfold pressure
    rw [← torusData_weight _ hβ _ hv hn, ← torusData_weight _ hβ _ hv hb,
      B.log_weight, B.log_weight]
    push_cast
    ring
  rw [he]
  have hx := B.thermal_nonneg n
  have hy := B.thermal_nonneg (2*n)
  have hm := Real.log_le_log (by linarith : 0 < 1 + B.thermal (2*n))
    (add_le_add_right (B.thermal_antitone hn (show n ≤ 2*n by omega)) 1)
  have hp := Real.log_nonneg (show 1 ≤ 1 + B.thermal (2*n) by linarith)
  have hu := Real.log_le_sub_one_of_pos (by linarith : 0 < 1 + B.thermal n)
  change _ ∧ _ ≤ 2 * B.thermal n
  constructor <;> linarith

theorem seed_of_level {β : ℝ} (hβ : 0 < β) {n k : ℕ} (hn : 3 ≤ n) (hk : 2 ≤ k)
    (hp : pressure n β ≤ level k) : (torusData β hβ).seed n ≤ 1/150 := by
  have hb : level 2 ≤ Real.log (1+1/80) := by
    have h := Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 1+1/80)
    unfold level
    linarith
  have ht := (test_iff β hβ hn (by norm_num : (0:ℝ) ≤ 1/80)).mp
    (hp.trans ((level_anti.antitone hk).trans hb))
  exact invert hn ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)

theorem level_of_seed {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n)
    (hs : (torusData β hβ).seed n ≤ 1/150) {N k : ℕ} (hk : 8*k ≤ 2^N) :
    pressure (2^N*n) β < level k := by
  have hm : 3 ≤ 2^N*n := hn.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have hu := (pressure_bounds hβ hm).2
  have h := powers _ hn hs N
  have hc : (3/5:ℝ)^(2^N) ≤ level k := by
    refine (pow_le_pow_of_le_one (by norm_num) (by norm_num) hk).trans ?_
    rw [pow_mul]
    exact pow_le_pow_left₀ (by positivity) (by norm_num) _
  linarith [level_pos k]

theorem failure_level {β : ℝ} {n : ℕ} (hf : ¬ ordinary β n) :
    level 2 < pressure n β := by
  have h : Real.log (23/22) < pressure n β :=
    lt_of_not_ge fun hh => hf ((pressure_le (by norm_num : (0:ℝ) < 23/22)).mp hh)
  have hl := Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 23/22)
  unfold level
  linarith

#print axioms pressure_bounds
#print axioms seed_of_level
#print axioms level_of_seed
#print axioms failure_level
end
end GapChain.Thermal
