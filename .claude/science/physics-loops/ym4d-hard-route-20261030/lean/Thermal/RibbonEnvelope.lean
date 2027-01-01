import Thermal.RibbonMajorant

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {d : ℕ} {w β : ℝ}
variable {f g : Config N → ℝ}

def ribbonEnvelope (β w : ℝ) (d : ℕ) (E : Finset (Site N)) (U : Config N) :=
  2 * Real.exp (-(d * ribbonRate w)) + 4 * Real.exp (-(d:ℝ)) *
    ribbonMean β E (scorePatch β (1/2) (anchorSet E)) U

theorem ribbon_weight_integral (β w : ℝ) (d : ℕ) (E : Finset (Site N)) (U : Config N) :
    (∫ Y, ribbonWeight β w d E U Y ∂haar N) =
      Real.exp (-(d * ribbonRate w)) * ribbonMass β E U +
        2 * Real.exp (-(d:ℝ)) * ribbonIntegral β E (scorePatch β (1/2) (anchorSet E)) U := by
  let A := Real.exp (-(d * ribbonRate w))
  let B := 2 * Real.exp (-(d:ℝ))
  let F (Y : Config N) := density β (refit E U Y)
  let G (Y : Config N) := F Y * scorePatch β (1/2) (anchorSet E) (refit E U Y)
  have hc : Continuous F := (ribbon_density_cont β).comp (refit_fibre_cont E U)
  have hg : Continuous G := hc.mul ((scorePatch_cont ..).comp (refit_fibre_cont E U))
  have h (Y) : ribbonWeight β w d E U Y = A * F Y + B * G Y := by
    dsimp only [ribbonWeight,F,G,A,B]
    ring
  simp_rw [h]
  rw [integral_add (ribbon_int (hc.const_mul A)) (ribbon_int (hg.const_mul B)),
    integral_const_mul,integral_const_mul]
  rfl

theorem ribbon_majorant_integral (β w : ℝ) (d : ℕ) (E : Finset (Site N)) (U : Config N) :
    (∫ z, ribbonMajorant β w d E U z ∂twinHaar N) =
      ribbonEnvelope β w d E U * (ribbonMass β E U)^2 := by
  let K (Y : Config N) := density β (refit E U Y)
  let F := ribbonWeight β w d E U
  have hk : Continuous K := (ribbon_density_cont β).comp (refit_fibre_cont E U)
  have hf : Continuous F := ribbon_weight_cont ..
  have h1 : Continuous (fun z : Config N × Config N => F z.1 * K z.2) :=
    (hf.comp continuous_fst).mul (hk.comp continuous_snd)
  have h2 : Continuous (fun z : Config N × Config N => K z.1 * F z.2) :=
    (hk.comp continuous_fst).mul (hf.comp continuous_snd)
  change (∫ z, F z.1 * K z.2 + K z.1 * F z.2 ∂(haar N).prod (haar N)) = _
  rw [integral_add (ribbon_int h1) (ribbon_int h2),integral_prod_mul,integral_prod_mul]
  unfold F
  rw [ribbon_weight_integral]
  change _ * ribbonMass β E U + ribbonMass β E U * _ = _
  unfold ribbonEnvelope ribbonMean
  have hm := (ribbon_pos β E U).ne'
  field_simp
  ring

theorem ribbon_bound (ha : anchored E) (hs : (E.card:ℝ) ≤ d*w) (hb : 0 < β)
    (hf : ribbonReads E (fun x => ribbonHeight o x = 0) f)
    (hg : ribbonReads E (fun x => d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (bf : ∀ Y, |f Y| ≤ 1) (bg : ∀ Y, |g Y| ≤ 1)
    (U : Config N) : |ribbonCov β E f g U| ≤ ribbonEnvelope β w d E U := by
  let S (i : Fin d) := ribbonCut o i.val
  let D := ribbonJump (d := d) β E U o
  have hc := ribbon_test_cont β E U cf cg
  have hd (i : Fin d) : Continuous (D i) := ribbon_jump_cont ..
  have he := ribbon_sieve S D hc hd (ribbon_switch_test β U hf hg)
    (ribbon_jump_exchange β U o) Finset.univ
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos (ribbon_pos β E U))
  rw [ribbon_cov_normalize β E U cf cg,he,← ribbon_majorant_integral]
  refine abs_integral_le_integral_abs.trans (integral_mono ?_
    (ribbon_int (ribbon_majorant_cont ..)) (fun z => ribbon_majorize o ha hs hb bf bg U z))
  exact ribbon_int (hc.mul (continuous_finsetProd _ fun i _ => unpaired_cont.comp (hd i))).abs

#print axioms ribbon_weight_integral
#print axioms ribbon_majorant_integral
#print axioms ribbon_bound
end
end GapChain.Thermal
