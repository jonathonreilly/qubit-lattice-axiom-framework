import ShortSteps.Comparison

/-! A stress test on the earlier local sign example, not a Wilson premise. -/

namespace GapChain.Thermal
open Filter ShortSteps Wilson
noncomputable section

theorem sign_large {β : ℝ} (hβ : 0 ≤ β) (r : ℝ) :
    ∀ᶠ n : ℕ in atTop, 10082 * starRatio n β ≤ Real.exp (-r*n) := by
  have ht : Tendsto (fun n : ℕ => relative β ^ sites (cube (2*n))) atTop (nhds 0) := by
    apply (tendsto_pow_atTop_nhds_zero_of_lt_one (relative_lt hβ).1 (relative_lt hβ).2).comp
    refine tendsto_atTop.2 fun m => ?_
    filter_upwards [eventually_ge_atTop m,eventually_gt_atTop 0] with n hn hp
    change m ≤ 2*n*(2*n)*(2*n)
    exact (le_trans hn (by omega : n ≤ 2*n)).trans
      ((Nat.le_mul_of_pos_right _ (by omega : 0 < 2*n)).trans
        (Nat.le_mul_of_pos_right _ (by omega : 0 < 2*n)))
  have he := ht.eventually (gt_mem_nhds
    (div_pos (Real.exp_pos (-r)) (by norm_num : (0:ℝ) < 20164)))
  filter_upwards [he,eventually_ge_atTop 3] with n hu hn
  let a := sites (cube (2*n))
  have hv : (cube (2*n)).Valid := by unfold Box.Valid cube; dsimp; omega
  have hx : starRatio n β = contrast (a*n) β := by
    unfold starRatio
    rw [star_box β hv hn,star_box β hv (by omega),contrast_eq _ hβ,
      show sites (cube (2*n))*(2*n) = 2*(sites (cube (2*n))*n) by ring]
  have hp : 0 ≤ relative β := (relative_lt hβ).1
  have hlog : starRatio n β ≤ 2*relative β^(a*n) := by
    rw [hx,contrast]
    have h₁ := Real.log_le_sub_one_of_pos (by positivity : 0 < 1+relative β^(a*n))
    have h₂ := Real.log_nonneg (show 1 ≤ 1+(relative β^(a*n))^2 by
      exact le_add_of_nonneg_right (sq_nonneg _))
    linarith
  change relative β^a < Real.exp (-r)/20164 at hu
  have hq := pow_le_pow_left₀ (pow_nonneg hp a) hu.le n
  rw [← pow_mul,div_pow,← Real.exp_nat_mul,mul_comm (n:ℝ)] at hq
  have hh := (le_div_iff₀ (by positivity : (0:ℝ) < 20164^n)).mp hq
  have hd : (20164:ℝ) ≤ 20164^n := by
    simpa only [pow_one] using pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 20164)
      (by omega : 1 ≤ n)
  linarith only [hlog,hh,mul_le_mul_of_nonneg_left hd (pow_nonneg hp (a*n))]

theorem sign_contrast {L : ℕ} (hL : 2 ≤ L) {K : ℕ → ℕ} (hK : StrictMono K)
    {β : ℕ → ℝ} (hp : ∀ j, 0 ≤ β j)
    (hc : Tendsto (fun j => β j / ((K j:ℝ)*Real.log L)) atTop
      (nhds (11 / (3*Real.pi^2)))) (A : ℕ) (r : ℕ → ℝ) :
    ∀ᶠ j in atTop,
      (∀ n, 3 ≤ n → n ≤ A*L^(K j) →
        (23/22)*starZ (β j) (sides (2*n) (cube (2*n))) <
          starZ (β j) (sides n (cube (2*n)))^2) ∧
      ∀ᶠ n : ℕ in atTop, 10082 * starRatio n (β j) ≤ Real.exp (-r j*n) := by
  filter_upwards [star_failure hL hK hc A 0] with j hj
  exact ⟨hj _ (hp j) (by linarith),sign_large (hp j) (r j)⟩

#print axioms sign_large
#print axioms sign_contrast
end
end GapChain.Thermal
