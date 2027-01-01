import Thermal.RibbonPair

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {f g : Config N → ℝ}

def ribbonCov (β : ℝ) (E : Finset (Site N)) (f g : Config N → ℝ) (U : Config N) :=
  ribbonMean β E (fun V => f V * g V) U - ribbonMean β E f U * ribbonMean β E g U

theorem ribbon_pair_integral (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (hf : Continuous f) (hg : Continuous g) :
    (∫ z, ribbonTest β E U f g z ∂twinHaar N) =
      ribbonIntegral β E (fun V => f V * g V) U * ribbonMass β E U -
      ribbonIntegral β E g U * ribbonIntegral β E f U := by
  let K (Y : Config N) := density β (refit E U Y)
  let H (h : Config N → ℝ) (Y : Config N) := K Y * h (refit E U Y)
  have hc : Continuous K := (ribbon_density_cont β).comp (refit_fibre_cont E U)
  have hh {h : Config N → ℝ} (he : Continuous h) : Continuous (H h) :=
    hc.mul (he.comp (refit_fibre_cont E U))
  have h1 : Continuous (fun z : Config N × Config N =>
      H (fun V => f V * g V) z.1 * K z.2) :=
    ((hh (hf.mul hg)).comp continuous_fst).mul (hc.comp continuous_snd)
  have h2 : Continuous (fun z : Config N × Config N => H g z.1 * H f z.2) :=
    ((hh hg).comp continuous_fst).mul ((hh hf).comp continuous_snd)
  have he (z : Config N × Config N) : ribbonTest β E U f g z =
      H (fun V => f V * g V) z.1 * K z.2 - H g z.1 * H f z.2 := by
    dsimp only [ribbonTest,H,K]
    ring
  simp_rw [he]
  unfold twinHaar
  rw [integral_sub (ribbon_int h1) (ribbon_int h2),integral_prod_mul,integral_prod_mul]
  rfl

theorem ribbon_cov_normalize (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (hf : Continuous f) (hg : Continuous g) :
    |ribbonCov β E f g U| * (ribbonMass β E U)^2 =
      |∫ z, ribbonTest β E U f g z ∂twinHaar N| := by
  rw [ribbon_pair_integral β E U hf hg,← abs_of_nonneg (sq_nonneg (ribbonMass β E U)),← abs_mul]
  congr 1
  unfold ribbonCov ribbonMean
  have hm := (ribbon_pos β E U).ne'
  field_simp

#print axioms ribbon_pair_integral
#print axioms ribbon_cov_normalize
end
end GapChain.Thermal
