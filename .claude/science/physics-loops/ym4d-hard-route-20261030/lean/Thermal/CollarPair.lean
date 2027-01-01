import Thermal.CollarScore

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d i : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

def collarWeight (β : ℝ) (E : Finset (Site N)) (U : Config N) (f : Config N → ℝ)
    (X : Config N) := density β (refit E U X) * f (refit E U X)

theorem collar_weight_cont (β : ℝ) (E : Finset (Site N)) (U : Config N) (cf : Continuous f) :
    Continuous (collarWeight β E U f) :=
  ((ribbon_density_cont β).mul cf).comp (refit_fibre_cont E U)

theorem collar_integral_pos (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (cf : Continuous f) (pf : ∀ X, 0 < f X) : 0 < ribbonIntegral β E f U :=
  let h := collar_weight_cont β E U cf
  integral_pos_of_integrable_nonneg_nonzero (x := U) h (ribbon_int h)
    (fun _ => (mul_pos (Real.exp_pos _) (pf _)).le) (mul_pos (Real.exp_pos _) (pf _)).ne'

theorem collar_integral_one (β : ℝ) (E : Finset (Site N)) (U : Config N) :
    ribbonIntegral β E 1 U = ribbonMass β E U := by
  simp [ribbonIntegral,ribbonMass]

theorem collar_pair_cont (β : ℝ) (E : Finset (Site N)) (U : Config N)
    (cf : Continuous f) (cg : Continuous g) :
    Continuous (fun z : Config N × Config N =>
      collarWeight β E U f z.1 * collarWeight β E U g z.2) :=
  ((collar_weight_cont β E U cf).comp continuous_fst).mul
    ((collar_weight_cont β E U cg).comp continuous_snd)

theorem collar_pair_le {a b : Config N → ℝ} {K : ℝ}
    (hb : 0 < β) (hm : ((collar o i 1 E).card:ℝ) ≤ m)
    (cf : Continuous f) (cg : Continuous g) (ca : Continuous a) (cb : Continuous b)
    (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X) (U : Config N)
    (hc : ∀ X Y, f (refit E U X) * g (refit E U Y) ≤
      K * (a (refit E U (refit (ribbonCut o i) X Y)) *
        b (refit E U (refit (ribbonCut o i) Y X)))) :
    ribbonIntegral β E f U * ribbonIntegral β E g U ≤
      (Real.exp (4*β*m)*K) * (ribbonIntegral β E a U * ribbonIntegral β E b U) := by
  let S := ribbonCut o i
  let A (z : Config N × Config N) := collarWeight β E U a z.1 * collarWeight β E U b z.2
  have ha : Continuous A := collar_pair_cont β E U ca cb
  change (∫ X, collarWeight β E U f X ∂haar N) * (∫ Y, collarWeight β E U g Y ∂haar N) ≤
    _ * ((∫ X, collarWeight β E U a X ∂haar N) * (∫ Y, collarWeight β E U b Y ∂haar N))
  rw [← integral_prod_mul,← integral_prod_mul,← exchange_integral S ha,← integral_const_mul]
  refine integral_mono (ribbon_int (collar_pair_cont β E U cf cg))
    (ribbon_int ((ha.comp (exchange_cont S)).const_mul _)) ?_
  rintro ⟨X,Y⟩
  have h := mul_le_mul (collar_flip hb hm U X Y) (hc X Y)
    (mul_pos (pf _) (pg _)).le
    (mul_pos (Real.exp_pos _) (mul_pos (Real.exp_pos _) (Real.exp_pos _))).le
  dsimp only [A,collarWeight,exchange,S]
  linear_combination h

theorem collar_before (hf : ribbonReads E (fun x => ribbonHeight o x ≤ r) f)
    (hi : r ≤ i) (U X Y : Config N) :
    f (refit E U (refit (ribbonCut o i) X Y)) = f (refit E U Y) := by
  apply hf
  rintro ⟨x,j⟩ (h|h|h)
  · simp [refit,show j ≠ 1 from h]
  · simp [refit,show x ∉ E from h]
  have hx : x ∈ ribbonCut o i := (ribbon_cut_mem ..).mpr (le_trans h hi)
  by_cases hj : j = 1 <;> simp [refit,hx,hj]

theorem collar_after (hg : ribbonReads E (fun x => r ≤ ribbonHeight o x) g)
    (hi : i < r) (U X Y : Config N) :
    g (refit E U (refit (ribbonCut o i) X Y)) = g (refit E U X) := by
  apply hg
  rintro ⟨x,j⟩ (h|h|h)
  · simp [refit,show j ≠ 1 from h]
  · simp [refit,show x ∉ E from h]
  have hx : x ∉ ribbonCut o i := mt (ribbon_cut_mem ..).mp (not_le.mpr (lt_of_lt_of_le hi h))
  simp [refit,hx]

#print axioms collar_weight_cont
#print axioms collar_integral_pos
#print axioms collar_integral_one
#print axioms collar_pair_cont
#print axioms collar_pair_le
#print axioms collar_before
#print axioms collar_after
end
end GapChain.Thermal
