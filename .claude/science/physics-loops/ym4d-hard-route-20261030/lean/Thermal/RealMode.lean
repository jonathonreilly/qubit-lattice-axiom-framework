import Thermal.RealPair

/-! Real continuous representatives of positive eigenmodes. -/

namespace GapChain.Thermal
open MeasureTheory Wilson Kernel
noncomputable section
variable {R : Box}

def realMode (β l : ℝ) (f : C(Slice R, ℝ)) :=
  ∀ x, (∫ y, transferKernel β R (x,y) * f y ∂sliceHaar R) = l * f x

theorem real_mode {β l : ℝ} (hb : 0 ≤ β) (hl : 0 < l)
    {v : Space (sliceHaar R)} (hv : ‖v‖ = 1) (he : transfer β R v = (l:ℂ) • v) :
    ∃ f : C(Slice R, ℝ), realMode β l f ∧ 0 < ‖trial f‖^2 := by
  let μ := sliceHaar R
  let k := transferKernel β R
  have hi : Integrable (fun y => ‖v y‖) μ := ((Lp.memLp v).integrable (by norm_num)).norm
  have hm (x : Slice R) : AEStronglyMeasurable (fun y => (k (x,y):ℂ) * v y) μ :=
    (show Continuous (fun y => (k (x,y):ℂ)) by fun_prop).aestronglyMeasurable.mul
      (Lp.memLp v).aestronglyMeasurable
  have hd (x : Slice R) : ∀ᵐ y ∂μ, ‖(k (x,y):ℂ) * v y‖ ≤ ‖v y‖ := by
    filter_upwards with y
    rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos (transferKernel_pos β R _)]
    exact mul_le_of_le_one_left (norm_nonneg _) (transferKernel_le_one hb R _)
  let w : C(Slice R, ℂ) := ⟨fun x => ∫ y, (k (x,y):ℂ) * v y ∂μ, by
    apply continuous_of_dominated (bound := fun y => ‖v y‖) hm hd hi
    exact ae_of_all _ fun _ => by fun_prop⟩
  have hw : ∀ᵐ x ∂μ, w x = (l:ℂ) * v x := by
    have hh := transfer_apply β R v
    rw [he] at hh
    filter_upwards [hh,Lp.coeFn_smul (l:ℂ) v] with x hx hy
    rw [hy,Pi.smul_apply] at hx
    exact hx.symm
  let f (p : ℂ →L[ℝ] ℝ) : C(Slice R, ℝ) := ⟨_,p.continuous.comp w.continuous⟩
  have hf (p : ℂ →L[ℝ] ℝ) : realMode β l (f p) := by
    intro x
    change (∫ y, k (x,y) * p (w y) ∂μ) = l * p (∫ y, (k (x,y):ℂ) * v y ∂μ)
    rw [← p.integral_comp_comm (hi.mono' (hm x) (hd x)),← integral_const_mul]
    apply integral_congr_ae
    filter_upwards [hw] with y hy
    simp only [hy,← Complex.real_smul,map_smul,smul_eq_mul]
    ring
  by_contra! hn
  have hz (p : ℂ →L[ℝ] ℝ) : ∀ᵐ x ∂μ, p (w x) = 0 := by
    have heq : trial (f p) = 0 := norm_eq_zero.mp (sq_eq_zero_iff.mp
      (le_antisymm (hn _ (hf p)) (sq_nonneg _)))
    filter_upwards [(trial_lp (f p)).coeFn_toLp,Lp.coeFn_zero ℂ 2 μ] with x hx hx'
    change trial (f p) x = (p (w x):ℂ) at hx
    rw [heq,hx'] at hx
    exact Complex.ofReal_eq_zero.mp hx.symm
  have hv₀ : v = 0 := by
    apply Lp.ext
    filter_upwards [hw,hz Complex.reCLM,hz Complex.imCLM,Lp.coeFn_zero ℂ 2 μ] with x hx hr hi' h₀
    have hw₀ : w x = 0 := Complex.ext hr hi'
    rw [h₀]
    exact (mul_eq_zero.mp (hx.symm.trans hw₀)).resolve_left (by exact_mod_cast hl.ne')
  simp [hv₀] at hv

#print axioms real_mode
end
end GapChain.Thermal
