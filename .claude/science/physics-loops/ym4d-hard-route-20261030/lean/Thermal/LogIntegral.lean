import Thermal.Tilt

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [Nonempty X]
  [MeasurableSpace X] [OpensMeasurableSpace X]
  (μ : Measure X) [IsProbabilityMeasure μ] [μ.IsOpenPosMeasure]

omit [Nonempty X] [μ.IsOpenPosMeasure] in
theorem diff_tilt (w f g : C(X,ℝ)) (t : ℝ) :
    HasDerivAt (fun s : ℝ => ∫ x, Real.exp ((w + s • f) x) * g x ∂μ)
      (∫ x, Real.exp ((w + t • f) x) * (f*g) x ∂μ) t := by
  let D (z : ℝ × X) := Real.exp (w z.2 + z.1*f z.2) * (f z.2 * g z.2)
  have hd : Continuous D := by unfold D; fun_prop
  obtain ⟨C,hC⟩ := ((isCompact_Icc (a := t-1) (b := t+1)).prod
    (isCompact_univ (X := X))).exists_bound_of_continuousOn hd.continuousOn
  refine (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F := fun (s : ℝ) (x : X) => Real.exp (w x + s * f x) * g x)
    (F' := fun s x => D (s,x)) (bound := fun _ => C)
    (Icc_mem_nhds (show t-1 < t by linarith) (show t < t+1 by linarith))
    (Filter.Eventually.of_forall fun s => Continuous.aestronglyMeasurable (by fun_prop))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    ((hd.comp (continuous_const.prodMk continuous_id)).aestronglyMeasurable)
    (ae_of_all μ fun x s hs => hC (s,x) ⟨hs,Set.mem_univ _⟩) (integrable_const _)
    (ae_of_all μ ?_)).2
  intro x s _
  have h := (((hasDerivAt_id' s).mul_const (f x)).const_add (w x)).exp.mul_const (g x)
  simpa only [D,one_mul,mul_assoc,mul_comm,mul_left_comm] using h

theorem free_deriv (w f : C(X,ℝ)) (t : ℝ) :
    HasDerivAt (fun s : ℝ => freeLog μ (w + s • f)) (meanTilt μ (w + t • f) f) t := by
  have h := diff_tilt μ w f 1 t
  simp only [ContinuousMap.one_apply,mul_one] at h
  exact h.log (tilt_pos μ _).ne'

theorem mean_deriv (w f g : C(X,ℝ)) (t : ℝ) :
    HasDerivAt (fun s : ℝ => meanTilt μ (w + s • f) g)
      (meanTilt μ (w + t • f) (f*g) -
       meanTilt μ (w + t • f) f * meanTilt μ (w + t • f) g) t := by
  have h := diff_tilt μ w f 1 t
  simp only [ContinuousMap.one_apply,mul_one] at h
  have hp := (tilt_pos μ (w + t • f)).ne'
  refine ((diff_tilt μ w f g t).div h hp).congr_deriv ?_
  simp only [meanTilt,LinearMap.coe_mk,AddHom.coe_mk]
  field_simp

theorem unit_slope {F D : ℝ → ℝ} (h : ∀ t, HasDerivAt F (D t) t) :
    ∃ t, F 1 - F 0 = D t := by
  obtain ⟨t,_,ht⟩ := exists_hasDerivAt_eq_slope F D zero_lt_one
    (show Continuous F from continuous_iff_continuousAt.mpr
      fun t => (h t).continuousAt).continuousOn (fun t _ => h t)
  exact ⟨t,by simpa using ht.symm⟩

theorem free_cross (w f g : C(X,ℝ)) {a b : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hf : ∀ x y, f x - f y ≤ 4*a)
    (hg : ∀ x y, g x - g y ≤ 4*b) :
    freeLog μ (w+f+g) - freeLog μ (w+f) - (freeLog μ (w+g) - freeLog μ w) ≤ 4*a*b := by
  obtain ⟨t,ht⟩ := unit_slope fun t =>
    (free_deriv μ (w+f) g t).sub (free_deriv μ w g t)
  obtain ⟨s,hs⟩ := unit_slope (mean_deriv μ (w + t • g) f g)
  simp only [Pi.sub_apply,one_smul,zero_smul,add_zero,add_right_comm w f (t • g)] at ht hs
  linarith only [ht,hs,tilt_cov μ (w + t • g + s • f) f g ha hb hf hg]

theorem free_mono (u v : C(X,ℝ)) {A : ℝ} (h : ∀ x, u x ≤ v x + A) :
    freeLog μ u ≤ freeLog μ v + A := by
  unfold freeLog
  rw [← Real.log_exp A,← Real.log_mul (tilt_pos μ v).ne' (Real.exp_pos _).ne',
    ← integral_mul_const]
  exact Real.log_le_log (tilt_pos μ u) (integral_mono
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (fun x => (Real.exp_le_exp.mpr (h x)).trans_eq (Real.exp_add _ _)))

#print axioms diff_tilt
#print axioms free_deriv
#print axioms mean_deriv
#print axioms unit_slope
#print axioms free_cross
#print axioms free_mono
end
end GapChain.Thermal
