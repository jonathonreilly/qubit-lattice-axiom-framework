import Thermal.Vacuum

/-! Continuous real test functions in the Wilson complex Hilbert space. -/

namespace GapChain.Thermal
open MeasureTheory Wilson Kernel
open scoped InnerProductSpace ComplexConjugate
noncomputable section
variable {R : Box}

theorem trial_lp (f : C(Slice R, ℝ)) :
    MemLp (fun x => (f x : ℂ)) 2 (sliceHaar R) :=
  (Complex.continuous_ofReal.comp f.continuous).memLp_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

def trial (f : C(Slice R, ℝ)) := (trial_lp f).toLp _

theorem trial_norm (f : C(Slice R, ℝ)) :
    ‖trial f‖^2 = ∫ x, f x ^ 2 ∂sliceHaar R := by
  rw [trial,norm_sq_toLp]
  simp only [Complex.norm_real,Real.norm_eq_abs,sq_abs]

theorem trial_inner (f g : C(Slice R, ℝ)) :
    ⟪trial f,trial g⟫_ℂ = ((∫ x, f x * g x ∂sliceHaar R : ℝ):ℂ) := by
  rw [L2.inner_def,← integral_complex_ofReal]
  apply integral_congr_ae
  filter_upwards [(trial_lp f).coeFn_toLp,(trial_lp g).coeFn_toLp] with x hx hy
  simp [trial,hx,hy,mul_comm]

def form (β : ℝ) (f g : C(Slice R, ℝ)) :=
  ∫ z, transferKernel β R z * (f z.1 * g z.2) ∂(sliceHaar R).prod (sliceHaar R)

theorem trial_pair (β : ℝ) (f g : C(Slice R, ℝ)) :
    ⟪trial f,transfer β R (trial g)⟫_ℂ = (form β f g:ℂ) := by
  unfold form
  change ⟪trial f,operator _ (transferKernel_memLp β R) (trial g)⟫_ℂ = _
  rw [pairing,← integral_complex_ofReal]
  apply integral_congr_ae
  filter_upwards [(measurePreserving_fst (μ := sliceHaar R) (ν := sliceHaar R)).quasiMeasurePreserving.ae (trial_lp f).coeFn_toLp,
    (measurePreserving_snd (μ := sliceHaar R) (ν := sliceHaar R)).quasiMeasurePreserving.ae (trial_lp g).coeFn_toLp] with z hx hy
  change trial f z.1 = (f z.1 : ℂ) at hx
  change trial g z.2 = (g z.2 : ℂ) at hy
  simp only [hx,hy,Complex.conj_ofReal,Complex.ofReal_mul]

theorem form_symm {β : ℝ} (hb : 0 ≤ β) (f g : C(Slice R, ℝ)) :
    form β f g = form β g f := by
  apply Complex.ofReal_injective
  rw [← trial_pair,← (transfer_positive hb R).isSymmetric.apply_clm,← inner_conj_symm,
    trial_pair,Complex.conj_ofReal]

theorem form_le (β : ℝ) (f : C(Slice R, ℝ)) :
    form β f f ≤ ‖transfer β R‖ * ‖trial f‖^2 := by
  have hh := (norm_inner_le_norm (𝕜 := ℂ) (trial f) (transfer β R (trial f))).trans
    (mul_le_mul_of_nonneg_left ((transfer β R).le_opNorm _) (norm_nonneg _))
  rw [trial_pair,Complex.norm_real,Real.norm_eq_abs] at hh
  exact (le_abs_self _).trans (hh.trans_eq (by ring))

theorem form_lower {β : ℝ} {u : C(Slice R, ℝ)} (hp : ∀ x, 0 ≤ u x)
    (ha : above (transferKernel β R) ‖transfer β R‖ u)
    (f : C(Slice R, ℝ)) :
    ‖transfer β R‖ * ‖trial (f*u)‖^2 ≤ form β (f^2*u) u := by
  have hi : Integrable (fun z => transferKernel β R z * ((f^2*u) z.1 * u z.2))
      ((sliceHaar R).prod (sliceHaar R)) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [trial_norm,← integral_const_mul,form,integral_prod _ hi]
  refine integral_mono (Continuous.integrable_of_hasCompactSupport
    (by fun_prop) (HasCompactSupport.of_compactSpace _))
    hi.integral_prod_left fun x => ?_
  have h := mul_le_mul_of_nonneg_left (ha x) (mul_nonneg (sq_nonneg (f x)) (hp x))
  rw [← integral_const_mul] at h
  refine le_trans (le_of_eq ?_) (h.trans_eq ?_)
  · simp only [ContinuousMap.mul_apply]
    ring
  · exact integral_congr_ae (ae_of_all _ fun y => by
      simp only [ContinuousMap.mul_apply,ContinuousMap.pow_apply]
      ring)

#print axioms trial_lp
#print axioms trial_norm
#print axioms trial_inner
#print axioms trial_pair
#print axioms form_symm
#print axioms form_le
#print axioms form_lower
end
end GapChain.Thermal
