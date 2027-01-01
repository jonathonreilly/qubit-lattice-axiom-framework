import Thermal.RibbonIntegral

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {E : Finset (Site N)} {d : ℕ} {w β : ℝ}
variable {f g : Config N → ℝ}

def ribbonWeight (β w : ℝ) (d : ℕ) (E : Finset (Site N)) (U Y : Config N) :=
  density β (refit E U Y) * (Real.exp (-(d * ribbonRate w)) +
    2 * Real.exp (-(d:ℝ)) * scorePatch β (1/2) (anchorSet E) (refit E U Y))

def ribbonMajorant (β w : ℝ) (d : ℕ) (E : Finset (Site N)) (U : Config N)
    (z : Config N × Config N) :=
  ribbonWeight β w d E U z.1 * density β (refit E U z.2) +
    density β (refit E U z.1) * ribbonWeight β w d E U z.2

theorem ribbon_weight_cont (β w : ℝ) (d : ℕ) (E : Finset (Site N)) (U : Config N) :
    Continuous (ribbonWeight β w d E U) :=
  ((ribbon_density_cont β).comp (refit_fibre_cont E U)).mul
    (continuous_const.add (continuous_const.mul
      ((scorePatch_cont β (1/2) (anchorSet E)).comp (refit_fibre_cont E U))))

theorem ribbon_majorant_cont (β w : ℝ) (d : ℕ) (E : Finset (Site N)) (U : Config N) :
    Continuous (ribbonMajorant β w d E U) := by
  have hc := ribbon_weight_cont β w d E U
  have hd := (ribbon_density_cont β).comp (refit_fibre_cont E U)
  exact ((hc.comp continuous_fst).mul (hd.comp continuous_snd)).add
    ((hd.comp continuous_fst).mul (hc.comp continuous_snd))

theorem ribbon_majorize (o : Fin (N 0)) (ha : anchored E)
    (hs : (E.card:ℝ) ≤ d*w) (hb : 0 < β)
    (hf : ∀ Y, |f Y| ≤ 1) (hg : ∀ Y, |g Y| ≤ 1) (U : Config N) (z : Config N × Config N) :
    |ribbonTest β E U f g z * ∏ i : Fin d, unpaired (ribbonJump β E U o i z)| ≤
      ribbonMajorant β w d E U z := by
  let V := refit E U z.1
  let W := refit E U z.2
  let D (i : Fin d) := ribbonJump β E U o i z
  have hc : ((anchorSet E).card:ℝ) ≤ d*w :=
    le_trans (Nat.cast_le.mpr (show (anchorSet E).card ≤ E.card from Finset.card_image_le)) hs
  have ht := ribbon_budget hc V W D (ribbon_charge o d ha hb U z.1 z.2)
  have h0 : 0 ≤ ∏ i, unpaired (D i) :=
    Finset.prod_nonneg fun i _ => (unpaired_range _).1
  have hv : 0 < density β V := Real.exp_pos _
  have hw : 0 < density β W := Real.exp_pos _
  have hh : |ribbonTest β E U f g z| ≤ density β V * density β W * 2 := by
    change |density β V * density β W * (f V - f W) * g V| ≤ _
    rw [abs_mul,abs_mul,abs_of_pos (mul_pos hv hw)]
    have hh := (abs_sub (f V) (f W)).trans (add_le_add (hf V) (hf W))
    have h0' := mul_nonneg (mul_pos hv hw).le (abs_nonneg (f V - f W))
    exact (mul_le_of_le_one_right h0' (hg V)).trans
      (mul_le_mul_of_nonneg_left (by linarith only [hh]) (mul_pos hv hw).le)
  rw [abs_mul,abs_of_nonneg h0]
  refine (mul_le_mul hh ht h0 (mul_nonneg (mul_pos hv hw).le (by norm_num))).trans_eq ?_
  dsimp only [ribbonMajorant,ribbonWeight,V,W]
  ring

#print axioms ribbon_weight_cont
#print axioms ribbon_majorant_cont
#print axioms ribbon_majorize
end
end GapChain.Thermal
