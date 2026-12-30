import Grow

namespace GapChain.ShortSteps
noncomputable section

theorem seed_nonneg (T : TorusData) (n : ℕ) : 0 ≤ T.seed n :=
  (T.spectrum (cube (2*n))).thermal_nonneg n

/-- At each step round time up to the next integer. The loss in the
spatial estimate is bounded uniformly, including the first step. -/
theorem iterate (T : TorusData) {n : ℕ} (hn : 800 ≤ n)
    (hy : 42*T.seed n ≤ 1) (k : ℕ) :
    ∃ a : ℕ, n ≤ a ∧ 1000^k * a ≤ 1201^k * n ∧
      (42*T.seed a)^(5^k) ≤ (42*T.seed n)^(6^k) := by
  induction k with
  | zero => exact ⟨n, le_rfl, by simp, by simp⟩
  | succ k ih =>
    obtain ⟨a, ha, hsize, hp⟩ := ih
    let m := (6*a+4)/5
    have hm : 6*a ≤ 5*m := by dsimp [m]; omega
    have hr : 1000*m ≤ 1201*a := by dsimp [m]; omega
    have hz : 0 ≤ 42*T.seed n := mul_nonneg (by norm_num) (seed_nonneg T n)
    have hz' : 0 ≤ 42*T.seed a := mul_nonneg (by norm_num) (seed_nonneg T a)
    have hua : 42*T.seed a ≤ 1 := by
      apply (pow_le_pow_iff_left₀ hz' zero_le_one (by positivity : (5:ℕ)^k ≠ 0)).mp
      rw [one_pow]
      exact hp.trans (pow_le_one₀ hz hy)
    have hstep := step T (by omega : 3 ≤ a) hm hr (by linarith)
    refine ⟨m, by omega, ?_, ?_⟩
    · calc
        1000^(k+1) * m = 1000^k * (1000*m) := by ring
        _ ≤ 1000^k * (1201*a) := Nat.mul_le_mul_left _ hr
        _ = 1201 * (1000^k * a) := by ring
        _ ≤ 1201 * (1201^k * n) := Nat.mul_le_mul_left _ hsize
        _ = _ := by ring
    · calc
        (42*T.seed m)^(5^(k+1)) = ((42*T.seed m)^5)^(5^k) := by
          rw [← pow_mul, pow_succ' 5 k]
        _ ≤ ((42*T.seed a)^6)^(5^k) :=
          pow_le_pow_left₀ (by positivity [seed_nonneg T m]) hstep _
        _ = ((42*T.seed a)^(5^k))^6 := by rw [← pow_mul, ← pow_mul, Nat.mul_comm 6]
        _ ≤ ((42*T.seed n)^(6^k))^6 := pow_le_pow_left₀ (pow_nonneg hz' _) hp _
        _ = _ := by rw [← pow_mul, pow_succ 6 k]

/-- Convert an initial bound into the threshold needed by the large-box
interpolation. The power comparison uses (239/250)^16 < 1/2. -/
theorem small (T : TorusData) {n : ℕ} (hn : 800 ≤ n)
    (hy : 42*T.seed n ≤ 239/250) :
    ∃ a : ℕ, 3 ≤ a ∧ a ≤ 512*n ∧ T.seed a ≤ 1/2^35 := by
  obtain ⟨a, ha, hsize, hp⟩ := iterate T hn (by linarith) 34
  refine ⟨a, by omega, ?_, ?_⟩
  · apply Nat.le_of_mul_le_mul_left _ (by positivity : 0 < (1000:ℕ)^34)
    rw [← mul_assoc]
    exact hsize.trans (Nat.mul_le_mul_right n (by norm_num))
  · have h : 42*T.seed a ≤ (1/2:ℝ)^30 := by
      have hz : 0 ≤ 42*T.seed n := by positivity [seed_nonneg T n]
      apply (pow_le_pow_iff_left₀ (by positivity [seed_nonneg T a])
        (by positivity) (by positivity : (5:ℕ)^34 ≠ 0)).mp
      calc
        _ ≤ _ := hp
        _ ≤ (239/250:ℝ)^(6^34) := pow_le_pow_left₀ hz hy _
        _ ≤ (239/250:ℝ)^(16*(30*5^34)) :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) (by norm_num)
        _ = ((239/250:ℝ)^16)^(30*5^34) := by rw [pow_mul]
        _ ≤ (1/2:ℝ)^(30*5^34) := pow_le_pow_left₀ (by positivity) (by norm_num) _
        _ = _ := by rw [pow_mul]
    linarith

/-- Dyadic propagation from the small value at a need not land exactly
on the requested time. Interpolate in space, then use time monotonicity. -/
theorem interpolate (T : TorusData) {a b : ℕ} (ha : 3 ≤ a)
    (hy : T.seed a ≤ 1/2^35) (hab : a ≤ b) : T.seed b < 1/(3*512^3) := by
  have ha' : (0:ℝ) < a := by exact_mod_cast (by omega : 0 < a)
  obtain ⟨k, hlo, hhi⟩ := exists_nat_pow_near
    ((one_le_div ha').2 (show (a:ℝ) ≤ b by exact_mod_cast hab)) (by norm_num : (1:ℝ) < 2)
  have lo : 2^k*a ≤ b := by exact_mod_cast (le_div_iff₀ ha').mp hlo
  have hi : b ≤ 2^(k+1)*a := by exact_mod_cast ((div_lt_iff₀ ha').mp hhi).le
  rw [pow_succ', Nat.mul_assoc] at hi
  have hl := T.intermediate_thermal ha (by linarith) k (2*b) (by omega) (by omega)
  have he := (T.spectrum (cube (2*b))).thermal_antitone
    (ha.trans (Nat.le_mul_of_pos_left _ (by positivity : 0 < 2^k))) lo
  have hp : (5041*T.seed a)^(2^k) ≤ 5041*T.seed a := by
    simpa only [pow_one] using pow_le_pow_of_le_one
      (by positivity [seed_nonneg T a] : 0 ≤ 5041*T.seed a) (by linarith)
      (show 1 ≤ (2:ℕ)^k from Nat.succ_le_of_lt (by positivity))
  unfold TorusData.seed at *
  linarith only [hy, he, hl, hp]

theorem propagate (T : TorusData) {n b : ℕ} (hn : 800 ≤ n)
    (ht : passes (T.spectrum (cube (2*n))) n (1/22)) (hb : 512*n ≤ b) :
    T.seed b < 1/(3*512^3) := by
  have hy : T.seed n ≤ (239/250)/42 :=
    invert (by omega) ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  obtain ⟨a,ha,hs,hsmall⟩ := small T hn (by linarith)
  exact interpolate T ha hsmall (hs.trans hb)

#print axioms seed_nonneg
#print axioms iterate
#print axioms small
#print axioms interpolate
#print axioms propagate
end
end GapChain.ShortSteps
