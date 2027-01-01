import Thermal.Plaquette

namespace GapChain.Thermal
open Wilson MeasureTheory
open scoped InnerProductSpace
noncomputable section
variable {R : Box}

theorem choose_mean {u f : C(Slice R, ℝ)} (hu : 0 < ‖trial u‖^2)
    (hf : ∀ x, |f x| ≤ 1) :
    ∃ α : ℝ, |α| ≤ 1 ∧ ⟪trial u,trial (centered f α*u)⟫_ℂ = 0 := by
  let μ := sliceHaar R
  let a := ∫ x, f x * (u x)^2 ∂μ
  let m := ‖trial u‖^2
  have hi : Integrable (fun x => f x * u x^2) μ :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun x => u x^2) μ :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have he : |a| ≤ m := by
    rw [← Real.norm_eq_abs,show m = _ from trial_norm u]
    apply norm_integral_le_of_norm_le hj
    filter_upwards with x
    rw [Real.norm_eq_abs,abs_mul,abs_of_nonneg (sq_nonneg (u x))]
    exact mul_le_of_le_one_left (sq_nonneg _) (hf x)
  refine ⟨a/m,by rw [abs_div,abs_of_pos hu,div_le_iff₀ hu,one_mul]; exact he,?_⟩
  rw [trial_inner,Complex.ofReal_eq_zero]
  have ht (x : Slice R) : u x * (centered f (a/m)*u) x = f x * u x^2 - a/m * u x^2 := by
    simp only [centered,ContinuousMap.const_apply,ContinuousMap.mul_apply,ContinuousMap.sub_apply]
    ring
  simp_rw [ht]
  rw [integral_sub hi (hj.const_mul _),integral_const_mul,← trial_norm]
  exact sub_eq_zero.mpr (div_mul_cancel₀ a (show m ≠ 0 from hu.ne')).symm

theorem form_square {β : ℝ} (hb : 0 ≤ β) (f u : C(Slice R, ℝ)) (c : ℝ) :
    2*c*form β f u - c^2*form β u u ≤ form β f f := by
  let k := transferKernel β R
  let μ := (sliceHaar R).prod (sliceHaar R)
  let w := f - c • u
  have hi (a b : C(Slice R, ℝ)) : Integrable (fun z => k z * (a z.1 * b z.2)) μ :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  have hp := (transfer_positive hb R).re_inner_nonneg_right (trial w)
  rw [trial_pair] at hp
  change 0 ≤ form β w w at hp
  have he : form β w w =
      form β f f - c*form β f u - c*form β u f + c^2*form β u u := by
    have hi₁ : Integrable (fun z => k z * (f z.1 * f z.2) - c * (k z * (f z.1 * u z.2))) μ :=
      (hi f f).sub ((hi f u).const_mul _)
    have hi₂ : Integrable (fun z => k z * (f z.1 * f z.2) - c * (k z * (f z.1 * u z.2)) -
        c * (k z * (u z.1 * f z.2))) μ := hi₁.sub ((hi u f).const_mul _)
    unfold form
    rw [← integral_const_mul,← integral_const_mul,← integral_const_mul,
      ← integral_sub (hi f f) ((hi f u).const_mul _),
      ← integral_sub hi₁ ((hi u f).const_mul _),
      ← integral_add hi₂ ((hi u u).const_mul _)]
    · apply integral_congr_ae
      exact ae_of_all _ fun z => by
        simp only [w,k,ContinuousMap.smul_apply,ContinuousMap.sub_apply,smul_eq_mul]
        ring
  rw [he,form_symm hb u f] at hp
  linarith only [hp]

#print axioms choose_mean
#print axioms form_square
end
end GapChain.Thermal
