import Mathlib

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [Nonempty X]
  [MeasurableSpace X] [OpensMeasurableSpace X]
  (μ : Measure X) [IsProbabilityMeasure μ] [μ.IsOpenPosMeasure]

/-- Log integral of an exponential. -/
def freeLog (f : C(X,ℝ)) := Real.log (∫ x, Real.exp (f x) ∂μ)

theorem tilt_pos (w : C(X,ℝ)) : 0 < ∫ x, Real.exp (w x) ∂μ :=
  integral_pos_of_integrable_nonneg_nonzero (x := Classical.arbitrary X) (Real.continuous_exp.comp w.continuous)
    ((Real.continuous_exp.comp w.continuous).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun _ => (Real.exp_pos _).le) (Real.exp_pos _).ne'

def meanTilt (w : C(X,ℝ)) : C(X,ℝ) →ₗ[ℝ] ℝ where
  toFun f := (∫ x, Real.exp (w x) * f x ∂μ) / (∫ x, Real.exp (w x) ∂μ)
  map_add' f g := by
    simp only [ContinuousMap.add_apply,mul_add]
    rw [integral_add (Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _))
      (Continuous.integrable_of_hasCompactSupport
        (by fun_prop) (HasCompactSupport.of_compactSpace _)),add_div]
  map_smul' c f := by
    simp only [ContinuousMap.smul_apply,smul_eq_mul,RingHom.id_apply]
    simp_rw [mul_left_comm (Real.exp _) c]
    rw [integral_const_mul,mul_div_assoc]

theorem tilt_one (w : C(X,ℝ)) : meanTilt μ w 1 = 1 := by
  change (∫ x, Real.exp (w x) * 1 ∂μ) / _ = _
  simp only [mul_one,div_self (tilt_pos μ w).ne']

theorem tilt_nonneg (w f : C(X,ℝ)) (hf : ∀ x, 0 ≤ f x) : 0 ≤ meanTilt μ w f :=
  div_nonneg (integral_nonneg fun x => mul_nonneg (Real.exp_pos _).le (hf x)) (tilt_pos μ w).le

theorem tilt_var (w f : C(X,ℝ)) :
    0 ≤ meanTilt μ w (f*f) - (meanTilt μ w f)^2 := by
  let a := meanTilt μ w f
  have hh := tilt_nonneg μ w (f*f - (2*a) • f + a^2 • 1) (fun x => by
    simp only [ContinuousMap.add_apply,ContinuousMap.sub_apply,ContinuousMap.mul_apply,
      ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.one_apply]
    linarith only [sq_nonneg (f x - a)])
  rw [map_add,map_sub,map_smul,map_smul,tilt_one,smul_eq_mul,smul_eq_mul] at hh
  unfold a at hh
  linarith

theorem tilt_range (w f : C(X,ℝ)) {a : ℝ} (hf : ∀ x y, f x - f y ≤ 4*a) :
    meanTilt μ w (f*f) - (meanTilt μ w f)^2 ≤ 4*a^2 := by
  obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty f.continuous.continuousOn
  let b := f u
  have hh := tilt_nonneg μ w ((2*b+4*a) • f - f*f - (b*(b+4*a)) • 1) (fun x => by
    simp only [ContinuousMap.sub_apply,ContinuousMap.mul_apply,ContinuousMap.smul_apply,
      smul_eq_mul,ContinuousMap.one_apply]
    have he : b ≤ f x := hu (Set.mem_univ x)
    have hl : f x - b ≤ 4*a := hf x u
    linarith only [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hl)])
  rw [map_sub,map_sub,map_smul,map_smul,tilt_one,smul_eq_mul,smul_eq_mul] at hh
  linarith only [hh,sq_nonneg (meanTilt μ w f - (b+2*a))]

theorem tilt_cov (w f g : C(X,ℝ)) {a b : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hf : ∀ x y, f x - f y ≤ 4*a)
    (hg : ∀ x y, g x - g y ≤ 4*b) :
    meanTilt μ w (f*g) - meanTilt μ w f * meanTilt μ w g ≤ 4*a*b := by
  let E := meanTilt μ w
  have hd : ∀ t : ℝ, 0 ≤ (4*a^2)*(t*t) + (2*(E (f*g)-E f*E g))*t + 4*b^2 := by
    intro t
    have he := tilt_var μ w (t • f + g)
    rw [add_mul,mul_add,mul_add,smul_mul_assoc,mul_smul_comm,smul_mul_assoc,
      mul_smul_comm,mul_comm g f] at he
    simp only [map_add,map_smul,smul_eq_mul] at he
    unfold E
    linarith only [he,mul_le_mul_of_nonneg_right (tilt_range μ w f hf) (sq_nonneg t),
      tilt_range μ w g hg]
  have h := discrim_le_zero hd
  unfold discrim at h
  apply le_of_sq_le_sq _ (by positivity : 0 ≤ 4*a*b)
  unfold E at h
  linarith only [h]

#print axioms tilt_pos
#print axioms tilt_one
#print axioms tilt_nonneg
#print axioms tilt_var
#print axioms tilt_range
#print axioms tilt_cov
end
end GapChain.Thermal
