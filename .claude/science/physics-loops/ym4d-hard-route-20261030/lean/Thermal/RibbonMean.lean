import Thermal.RibbonCancel
import Thermal.LiftCorrelation

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def ribbonIntegral (β : ℝ) (E : Finset (Site N)) (f : Config N → ℝ) (U : Config N) :=
  ∫ Y, density β (refit E U Y) * f (refit E U Y) ∂haar N

def ribbonMass (β : ℝ) (E : Finset (Site N)) (U : Config N) :=
  ∫ Y, density β (refit E U Y) ∂haar N

def ribbonMean (β : ℝ) (E : Finset (Site N)) (f : Config N → ℝ) (U : Config N) :=
  ribbonIntegral β E f U / ribbonMass β E U

theorem refit_fibre_cont (E : Finset (Site N)) (U : Config N) :
    Continuous (refit E U) := (refit_cont E).comp (continuous_const.prodMk continuous_id)

theorem ribbon_density_cont (β : ℝ) :
    Continuous (density β (n := N)) :=
  Continuous.rexp (continuous_const.mul (continuous_action N))

theorem ribbon_pos (β : ℝ) (E : Finset (Site N)) (U : Config N) :
    0 < ribbonMass β E U := by
  have hc := (ribbon_density_cont β).comp (refit_fibre_cont E U)
  exact integral_pos_of_integrable_nonneg_nonzero (x := U) hc (ribbon_int hc)
    (fun _ => (Real.exp_pos _).le) (Real.exp_pos _).ne'

theorem ribbon_integral_cont (β : ℝ) (E : Finset (Site N)) {f : Config N → ℝ}
    (hf : Continuous f) : Continuous (ribbonIntegral β E f) := by
  have hc := ((ribbon_density_cont β).mul hf).comp (refit_cont E)
  unfold ribbonIntegral
  simpa only [Measure.restrict_univ] using
    continuous_parametric_integral_of_continuous (μ := haar N)
      (f := fun U Y => density β (refit E U Y) * f (refit E U Y))
      hc (isCompact_univ : IsCompact (Set.univ : Set (Config N)))

theorem ribbon_mean_cont (β : ℝ) (E : Finset (Site N)) {f : Config N → ℝ}
    (hf : Continuous f) : Continuous (ribbonMean β E f) := by
  have hm : Continuous (ribbonMass β E) := by
    have h := ribbon_integral_cont β E (continuous_const (y := (1:ℝ)))
    unfold ribbonIntegral at h
    unfold ribbonMass
    simpa only [mul_one] using h
  exact (ribbon_integral_cont β E hf).div hm fun U => (ribbon_pos β E U).ne'

theorem ribbon_mean_refit (β : ℝ) (E : Finset (Site N)) (f : Config N → ℝ) (U V : Config N) :
    ribbonMean β E f (refit E U V) = ribbonMean β E f U := by
  have h (Y) : refit E (refit E U V) Y = refit E U Y := by
    funext e
    simp only [refit]
    split <;> rfl
  simp only [ribbonMean,ribbonIntegral,ribbonMass,h]

theorem ribbon_marginal (β : ℝ) (E : Finset (Site N)) {f : Config N → ℝ}
    (hf : Continuous f) :
    (∫ U, ribbonIntegral β E f U ∂haar N) = ∫ U, density β U * f U ∂haar N := by
  let F (z : Config N × Config N) := density β z.1 * f z.1
  have hc : Continuous F := ((ribbon_density_cont β).mul hf).comp continuous_fst
  have h := exchange_integral E hc
  have hc' : Continuous (fun z => F (exchange E z)) := hc.comp (exchange_cont E)
  unfold twinHaar at h
  rw [integral_prod _ (ribbon_int hc'),
      integral_prod _ (ribbon_int hc)] at h
  simpa only [F,exchange,integral_const,probReal_univ,one_smul,ribbonIntegral] using h

theorem ribbon_project (β : ℝ) (E : Finset (Site N)) {f : Config N → ℝ}
    (hf : Continuous f) : wilsonMean β (ribbonMean β E f) = wilsonMean β f := by
  unfold wilsonMean
  rw [← ribbon_marginal β E (ribbon_mean_cont β E hf),← ribbon_marginal β E hf]
  congr 1
  apply integral_congr_ae
  refine ae_of_all _ fun U => ?_
  unfold ribbonIntegral
  simp only [ribbon_mean_refit,integral_mul_const]
  exact mul_div_cancel₀ _ (ribbon_pos β E U).ne'

#print axioms refit_fibre_cont
#print axioms ribbon_density_cont
#print axioms ribbon_pos
#print axioms ribbon_integral_cont
#print axioms ribbon_mean_cont
#print axioms ribbon_mean_refit
#print axioms ribbon_marginal
#print axioms ribbon_project
end
end GapChain.Thermal
