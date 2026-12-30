import Response
import Fixed

namespace GapChain.ShortSteps
open Wilson.Assembly
noncomputable section

def high := Real.log (65/64)
def low := Real.log (77/76)

theorem spread : 3/1235 ≤ high-low := by
  have h := Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < (65/64)/(77/76))
  rw [Real.log_div (by norm_num) (by norm_num)] at h
  unfold high low
  linarith

theorem test_iff (β : ℝ) (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n)
    {r : ℝ} (hr : 0 ≤ r) :
    pressure n β ≤ Real.log (1+r) ↔
      passes ((torusData β hβ).spectrum (cube (2*n))) n r := by
  have hb : 3 ≤ 2*n := by omega
  have hv : (cube (2*n)).Valid := ⟨hb,hb,hb⟩
  unfold passes
  rw [torusData_weight _ _ _ hv hn, torusData_weight _ _ _ hv hb]
  exact pressure_le (by linarith)

theorem low_of_seed {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n)
    (h : (torusData β hβ).seed n ≤ 1/156) : pressure n β ≤ low := by
  unfold low
  rw [show (77/76:ℝ) = 1+1/76 by norm_num, test_iff β hβ hn (by norm_num), normalized]
  let T := torusData β hβ
  change (1 + T.seed n)^2 ≤ _
  have hx : 0 ≤ T.seed n := seed_nonneg _ _
  change T.seed n ≤ _ at h
  have ht := (T.spectrum (cube (2*n))).thermal_nonneg (2*n)
  change _ ≤ (1+1/76)*(1+(T.spectrum (cube (2*n))).thermal (2*n))
  linarith only [ht, pow_le_pow_left₀ (by linarith : 0 ≤ 1 + T.seed n)
    (add_le_add_right h 1) 2]

/-- A single step lowers the log inverse purity by a fixed amount
whenever the starting value is at the upper endpoint. -/
theorem band_step {β : ℝ} (hβ : 0 < β) {n m : ℕ} (hn : 800 ≤ n)
    (hm : 6*n ≤ 5*m) (hr : 1000*m ≤ 1201*n) (h : pressure n β ≤ high) :
    pressure m β ≤ low := by
  let T := torusData β hβ
  unfold high at h
  rw [show (65/64:ℝ) = 1+1/64 by norm_num, test_iff β hβ (by omega : 3 ≤ n) (by norm_num)] at h
  have hy : T.seed n ≤ 1/126 :=
    invert (by omega) h (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hd := step T (by omega) hm hr (by linarith)
  apply low_of_seed hβ (by omega)
  suffices hs : 42*T.seed m ≤ 42*(1/156) by change T.seed m ≤ _; linarith
  apply (pow_le_pow_iff_left₀ (by positivity [seed_nonneg T m])
    (by norm_num) (by decide : (5:ℕ) ≠ 0)).mp
  refine hd.trans ((pow_le_pow_left₀ (by positivity [seed_nonneg T n])
    (mul_le_mul_of_nonneg_left hy (by norm_num : (0:ℝ) ≤ 42)) 6).trans ?_)
  norm_num

def size : ℕ → ℕ
  | 0 => 1536
  | k+1 => (6*size k+4)/5

theorem sizes (k : ℕ) : 800 ≤ size k ∧ 6*size k ≤ 5*size (k+1) ∧
    1000*size (k+1) ≤ 1201*size k := by
  have hh : 800 ≤ size k := by
    induction k with
    | zero => simp [size]
    | succ k ih => rw [size]; omega
  simp only [size]
  omega

theorem start {β : ℝ} (hβ : 0 < β) (h : β ≤ 1/2000) (k : ℕ) :
    pressure (size k) β ≤ low := by
  induction k with
  | zero =>
    apply low_of_seed hβ (by decide)
    have hd := fixed_decay hβ h 9
    have hp : (3/5:ℝ)^(2^9) ≤ (3/5)^2 :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) (by decide)
    change (torusData β hβ).seed (2^9*3) ≤ _
    have hu := hd.trans hp
    norm_num at hu
    linarith only [hu]
  | succ k ih =>
    obtain ⟨hn,hm,hr⟩ := sizes k
    exact band_step hβ hn hm hr (by linarith [spread])

#print axioms spread
#print axioms test_iff
#print axioms low_of_seed
#print axioms band_step
#print axioms sizes
#print axioms start
end
end GapChain.ShortSteps
