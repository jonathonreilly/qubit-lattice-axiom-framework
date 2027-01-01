import Thermal.LiftBlockGauge

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {β : ℝ} {f g : Config N → ℝ}

theorem mean_diff (β : ℝ) {D : Config N → ℝ} (hf : Continuous f) (hg : Continuous g)
    (hd : Continuous D) (h : ∀ U, |f U - g U| ≤ D U) :
    |wilsonMean β f - wilsonMean β g| ≤ wilsonMean β D := by
  have hw : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  have hi {F : Config N → ℝ} (hc : Continuous F) :
      Integrable (fun U => density β U * F U) (haar N) :=
    (hw.mul hc).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [wilsonMean,wilsonMean,wilsonMean,← sub_div,abs_div,abs_of_pos (partition_pos β N),
    ← integral_sub (hi hf) (hi hg)]
  refine div_le_div_of_nonneg_right ((abs_integral_le_integral_abs).trans
    (integral_mono ((hi hf).sub (hi hg)).abs (hi hd) ?_)) (partition_pos β N).le
  intro U
  dsimp only
  have hp : 0 < density β U := Real.exp_pos _
  rw [← mul_sub,abs_mul,abs_of_pos hp]
  exact mul_le_mul_of_nonneg_left (h U) hp.le

theorem mean_bounded (β : ℝ) (hf : Continuous f) (h : ∀ U, |f U| ≤ 1) :
    |wilsonMean β f| ≤ 1 := by
  have he := mean_diff (f := f) (g := fun _ => 0) (D := fun _ => 1) β hf continuous_const
    continuous_const (fun U => by rw [sub_zero]; exact h U)
  have ht : wilsonMean β (fun _ : Config N => 1) = 1 := by
    simp only [wilsonMean,mul_one]
    exact div_self (partition_pos β N).ne'
  rw [ht] at he
  simpa only [wilsonMean,mul_zero,integral_zero,zero_div,sub_zero] using he

theorem mean_plus (β : ℝ) (hf : Continuous f) (hg : Continuous g) :
    wilsonMean β (fun U => f U + g U) = wilsonMean β f + wilsonMean β g := by
  have hw : Continuous (density β (n := N)) :=
    Continuous.rexp (continuous_const.mul (continuous_action _))
  have hi {F : Config N → ℝ} (hc : Continuous F) :
      Integrable (fun U => density β U * F U) (haar N) :=
    (hw.mul hc).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  simp only [wilsonMean,mul_add]
  rw [integral_add (hi hf) (hi hg),add_div]

theorem mean_half (β : ℝ) (f : Config N → ℝ) :
    wilsonMean β (fun U => f U / 2) = wilsonMean β f / 2 := by
  simp only [wilsonMean,← mul_div_assoc,integral_div]
  rw [div_right_comm]

theorem product_delta {a b x y : ℝ} (hx : |x| ≤ 1) (hb : |b| ≤ 1) :
    |a*b-x*y| ≤ |a-x| + |b-y| := by
  rw [show a*b-x*y = (a-x)*b + x*(b-y) by ring]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul,abs_mul]
  exact add_le_add (mul_le_of_le_one_right (abs_nonneg _) hb)
    (mul_le_of_le_one_left (abs_nonneg _) hx)

theorem cov_means (β : ℝ) (f g : Config N → ℝ) :
    wilsonCov β f g = wilsonMean β (fun U => f U*g U) - wilsonMean β f * wilsonMean β g := by
  simp only [wilsonCov,wilsonProduct,wilsonMean,mul_assoc]

theorem block_mean_error {k : ℕ} {A : Plaquettes N} {F : C(Config N,ℝ)}
    (hb : 64 ≤ β) (hk : 0 < k) (hn : ∀ i, k ≤ N i)
    (hf : seesBlock A F) (hf' : ∀ X, |F X| ≤ 1) :
    |wilsonMean β F - wilsonMean β (localBlock β k A F)| ≤ wilsonMean β (blockBound β k A) / 2 := by
  rw [← mean_preserved β F.continuous,← mean_half]
  exact mean_diff β (lift_mean_cont β F.continuous) (local_block_cont ..)
    ((block_bound_cont ..).div_const _) (local_block_error hb hk hn hf hf')

#print axioms mean_diff
#print axioms mean_bounded
#print axioms mean_plus
#print axioms mean_half
#print axioms product_delta
#print axioms cov_means
#print axioms block_mean_error
end
end GapChain.Thermal
