import Crossing

namespace GapChain.ShortSteps
noncomputable section

theorem cost_mono {y u : ℝ} (hy : 0 ≤ y) (hu : y ≤ u) :
    cost y ≤ cost u := by
  unfold cost extra
  exact add_le_add (by linarith) (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (by linarith) (by linarith) _) (by norm_num))

/-- Multiply the old upper bound by d. Only the last two hypotheses
require arithmetic at the endpoint U of the permitted interval. -/
theorem side (T : TorusData) (R : Box) (hv : R.Valid) (i : Axis)
    {n m : ℕ} (hn : 3 ≤ n) (hm : n ≤ m) (hr : 1000*m ≤ 1201*n)
    {y U d : ℝ} (hy : (T.spectrum (R.replace i (2*n))).thermal n ≤ y)
    (hu : y ≤ U) (hd : 0 ≤ d) (hs : d*U < 1)
    (hc : cost U * (1+(d*U)^2) ≤ 2*d) :
    (T.spectrum (R.replace i (2*m))).thermal n ≤ d*y := by
  have hy₀ := ((T.spectrum (R.replace i (2*n))).thermal_nonneg n).trans hy
  have hd' := mul_le_mul_of_nonneg_left hu hd
  have hz : 0 ≤ cost y := by unfold cost extra; positivity
  refine invert hn (compare T R hv i hn (by omega) (by omega) hy)
    (by positivity) (by positivity) (hd'.trans_lt hs) ?_
  calc
    cost y * y * (1+(d*y)^2) = cost y * (1+(d*y)^2) * y := by ring
    _ ≤ cost U * (1+(d*U)^2) * y := by
      apply mul_le_mul_of_nonneg_right _ hy₀
      exact mul_le_mul (cost_mono hy₀ hu)
        (add_le_add_right (pow_le_pow_left₀ (by positivity) hd' 2) 1)
        (by positivity) (hz.trans (cost_mono hy₀ hu))
    _ ≤ 2*d*y := mul_le_mul_of_nonneg_right hc hy₀
    _ = _ := by ring

def growth : ℝ := 1.237 * (1.230 * 1.224)

theorem growth_pow : growth ^ 6 ≤ 42 := by
  norm_num [growth]

/-- Lengthen all three spatial sides. The two fixed spectators
in each use of crossing include any sides already changed. -/
theorem grow (T : TorusData) {n m : ℕ} (hn : 3 ≤ n)
    (hm : n ≤ m) (hr : 1000*m ≤ 1201*n) {y : ℝ}
    (hy : T.seed n ≤ y) (hu : y ≤ 1/42) :
    (T.spectrum (cube (2*m))).thermal n ≤ growth * y := by
  have hb : 3 ≤ 2*n := by omega
  have ht : 3 ≤ 2*m := by omega
  let R₁ : Box := ⟨2*m,2*n,2*n⟩
  let R₂ : Box := ⟨2*m,2*m,2*n⟩
  have h₁ : (T.spectrum R₁).thermal n ≤ 1.224*y :=
    side T (cube (2*n)) ⟨hb,hb,hb⟩ .x hn hm hr hy hu
      (by norm_num) (by norm_num) (by norm_num [cost, extra])
  have h₂ : (T.spectrum R₂).thermal n ≤ 1.230*(1.224*y) :=
    side T R₁ ⟨ht,hb,hb⟩ .y hn hm hr h₁ (mul_le_mul_of_nonneg_left hu (by norm_num))
      (by norm_num) (by norm_num) (by norm_num [cost, extra])
  have h₃ : (T.spectrum (cube (2*m))).thermal n ≤ 1.237*(1.230*(1.224*y)) :=
    side T R₂ ⟨ht,ht,hb⟩ .z hn hm hr h₂
      (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hu (by norm_num)) (by norm_num))
      (by norm_num) (by norm_num) (by norm_num [cost, extra])
  unfold growth
  rwa [mul_assoc, mul_assoc]

/-- Extra integer time controls every individual summand. Taking
fifth powers here avoids taking a fractional power of an infinite sum. -/
theorem time_gain (B : BoxSpectrum) {n m : ℕ} (hn : 3 ≤ n) (hm : 6*n ≤ 5*m) :
    B.thermal m ^ 5 ≤ B.thermal n ^ 6 := by
  let r := (B.thermal n) ^ (1/5 : ℝ)
  have hr : 0 ≤ r := Real.rpow_nonneg (B.thermal_nonneg _) _
  have hr5 : r^5 = B.thermal n := by
    unfold r
    rw [← Real.rpow_mul_natCast (B.thermal_nonneg n)]
    norm_num
  have hpoint (j : ℕ) : B.ratio j ^ (m-n) ≤ r := by
    apply (pow_le_pow_iff_left₀ (pow_nonneg (B.nonneg j) _) hr (by decide : 5 ≠ 0)).mp
    rw [← pow_mul, hr5]
    exact (pow_le_pow_of_le_one (B.nonneg j) (B.le_one j)
      (show n ≤ (m-n)*5 by omega)).trans (B.member_le hn j)
  have hl : B.thermal m ≤ B.thermal n * r := by
    calc
      B.thermal m ≤ ∑' j, B.ratio j ^ n * r := by
        apply (B.summable (show 3 ≤ m by omega)).tsum_le_tsum _ ((B.summable hn).mul_right r)
        intro j
        calc
          B.ratio j ^ m = B.ratio j ^ n * B.ratio j ^ (m-n) := by
            rw [← pow_add, Nat.add_sub_of_le (show n ≤ m by omega)]
          _ ≤ _ := mul_le_mul_of_nonneg_left (hpoint j) (pow_nonneg (B.nonneg j) _)
      _ = _ := ((B.summable hn).hasSum.mul_right r).tsum_eq
  exact (pow_le_pow_left₀ (B.thermal_nonneg _) hl 5).trans_eq
    (by rw [mul_pow, hr5, pow_succ (B.thermal n) 5])

theorem step (T : TorusData) {n m : ℕ} (hn : 3 ≤ n)
    (hm : 6*n ≤ 5*m) (hr : 1000*m ≤ 1201*n) (hu : T.seed n ≤ 1/42) :
    (42*T.seed m)^5 ≤ (42*T.seed n)^6 := by
  have h := grow T hn (by omega : n ≤ m) hr (le_refl _) hu
  have ht : T.seed m ^ 5 ≤ (growth*T.seed n)^6 :=
    (time_gain _ hn hm).trans (pow_le_pow_left₀ ((T.spectrum _).thermal_nonneg _) h 6)
  rw [mul_pow] at ht
  rw [mul_pow, mul_pow]
  calc
    _ ≤ 42^5 * (42 * T.seed n ^ 6) := mul_le_mul_of_nonneg_left
      (ht.trans (mul_le_mul_of_nonneg_right growth_pow (by positivity))) (by norm_num)
    _ = _ := by ring

#print axioms cost_mono
#print axioms side
#print axioms growth_pow
#print axioms grow
#print axioms time_gain
#print axioms step
end
end GapChain.ShortSteps
