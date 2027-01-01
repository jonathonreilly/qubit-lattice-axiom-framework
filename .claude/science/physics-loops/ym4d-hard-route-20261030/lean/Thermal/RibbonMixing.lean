import Thermal.RibbonEnvelope

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {d : ℕ} {w β : ℝ}
variable {f g : Config N → ℝ}

theorem ribbon_affine (β a b : ℝ) (hf : Continuous f) :
    wilsonMean β (fun U => a + b*f U) = a + b * wilsonMean β f := by
  have hd : Continuous (density β (n := N)) := ribbon_density_cont _
  have h1 : Continuous (fun U : Config N => a * density β U) := continuous_const.mul hd
  have h2 : Continuous (fun U : Config N => b * (density β U * f U)) :=
    continuous_const.mul (hd.mul hf)
  have he (U : Config N) : density β U * (a + b * f U) =
      a * density β U + b * (density β U * f U) := by ring
  unfold wilsonMean
  simp_rw [he]
  rw [integral_add (ribbon_int h1) (ribbon_int h2),integral_const_mul,integral_const_mul,
    add_div]
  have hZ := (partition_pos β N).ne'
  unfold partition at *
  rw [mul_div_cancel_right₀ a hZ,mul_div_assoc]

theorem ribbon_score_mean (hb : 0 < β)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) (s : Plaquettes N) :
    wilsonMean β (scorePatch β (1/2) s) ≤ 1 := by
  rw [wilsonMean,div_le_iff₀ (partition_pos _ _),one_mul]
  simp only [scorePatch,mul_left_comm (density β _) ((1/2:ℝ)^_),integral_const_mul]
  exact wilson_joint_moment hb (by norm_num : (0:ℝ) < 1/2) (by norm_num) hN s

theorem ribbon_envelope_mean (hb : 0 < β) (hw : 0 ≤ w)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j) (d : ℕ) (E : Finset (Site N)) :
    wilsonMean β (ribbonEnvelope β w d E) ≤ 6 * Real.exp (-(d * ribbonRate w)) := by
  have hc := scorePatch_cont β (1/2) (anchorSet E)
  unfold ribbonEnvelope
  rw [ribbon_affine β _ _ (ribbon_mean_cont β E hc),ribbon_project β E hc]
  have hr : ribbonRate w ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have he : Real.exp (-(d:ℝ)) ≤ Real.exp (-(d * ribbonRate w)) :=
    Real.exp_le_exp.mpr (neg_le_neg (mul_le_of_le_one_right (Nat.cast_nonneg d) hr))
  have hs := ribbon_score_mean hb hN (anchorSet E)
  linarith only [he,mul_le_mul_of_nonneg_left hs (Real.exp_pos (-(d:ℝ))).le]

/-- The absolute conditional covariance is taken before averaging
over the frozen exterior. The rate holds for every positive β. -/
theorem ribbon_mixing (ha : anchored E) (hw : 0 ≤ w) (hs : (E.card:ℝ) ≤ d*w) (hb : 0 < β)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (hf : ribbonReads E (fun x => ribbonHeight o x = 0) f)
    (hg : ribbonReads E (fun x => d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (bf : ∀ Y, |f Y| ≤ 1) (bg : ∀ Y, |g Y| ≤ 1) :
    wilsonMean β (fun U => |ribbonCov β E f g U|) ≤ 6 * Real.exp (-(d * ribbonRate w)) := by
  have hc : Continuous (ribbonCov β E f g) :=
    (ribbon_mean_cont β E (cf.mul cg)).sub
      ((ribbon_mean_cont β E cf).mul (ribbon_mean_cont β E cg))
  have he : Continuous (ribbonEnvelope β w d E) :=
    continuous_const.add (continuous_const.mul
      (ribbon_mean_cont β E (scorePatch_cont β (1/2) (anchorSet E))))
  have hd : Continuous (density β (n := N)) := ribbon_density_cont _
  refine le_trans ?_ (ribbon_envelope_mean hb hw hN d E)
  exact div_le_div_of_nonneg_right (integral_mono (ribbon_int (hd.mul hc.abs))
    (ribbon_int (hd.mul he)) (fun U => mul_le_mul_of_nonneg_left
      (ribbon_bound ha hs hb hf hg cf cg bf bg U) (Real.exp_pos _).le)) (partition_pos β N).le

#print axioms ribbon_affine
#print axioms ribbon_score_mean
#print axioms ribbon_envelope_mean
#print axioms ribbon_mixing
end
end GapChain.Thermal
