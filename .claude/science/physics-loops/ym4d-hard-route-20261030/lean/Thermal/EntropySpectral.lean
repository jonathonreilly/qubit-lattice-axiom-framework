import Thermal.EntropyRow
import Thermal.SpectralMass

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open scoped InnerProductSpace ComplexConjugate

theorem cylinder_strict (β : ℝ) (R : Box) (t : ℕ) : StrictAmp (cylinder β R t) := by
  induction t with
  | zero => exact transferKernel_pos β R
  | succ t ih =>
    rintro ⟨x,y⟩
    rw [cylinder_succ]
    have hc : Continuous (fun w => cylinder β R t (x,w) * transferKernel β R (w,y)) := by
      fun_prop
    exact integral_pos_of_integrable_nonneg_nonzero (x := 1) hc
      (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
      (fun w => (mul_pos (ih _) (transferKernel_pos β R _)).le)
      (mul_pos (ih _) (transferKernel_pos β R _)).ne'

theorem cylinder_pair (β : ℝ) (t : ℕ) (f g : C(Slice R, ℝ)) :
    ⟪trial f,(transfer β R ^ (t+1)) (trial g)⟫_ℂ =
      (pairingMass (cylinder β R t) (lastWeight g) (firstWeight f):ℂ) := by
  rw [← cylinder_operator,pairing,pairingMass,← integral_complex_ofReal]
  apply integral_congr_ae
  filter_upwards [(measurePreserving_fst (μ := sliceHaar R) (ν := sliceHaar R)).quasiMeasurePreserving.ae (trial_lp f).coeFn_toLp,
    (measurePreserving_snd (μ := sliceHaar R) (ν := sliceHaar R)).quasiMeasurePreserving.ae (trial_lp g).coeFn_toLp] with z hx hy
  change trial f z.1 = (f z.1 : ℂ) at hx
  change trial g z.2 = (g z.2 : ℂ) at hy
  simp only [hx,hy,Complex.conj_ofReal,Complex.ofReal_mul,firstWeight,lastWeight,ContinuousMap.coe_mk]

theorem cylinder_bound (β : ℝ) (t : ℕ) (f g : C(Slice R, ℝ)) :
    pairingMass (cylinder β R t) (lastWeight g) (firstWeight f) ≤
      ‖transfer β R‖^(t+1)*‖trial f‖*‖trial g‖ := by
  have hn : ‖transfer β R ^ (t+1)‖ ≤ ‖transfer β R‖ ^ (t+1) := by
    induction t with
    | zero => simp
    | succ t ih =>
      rw [pow_succ _ (t+1),pow_succ _ (t+1)]
      exact (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right ih (norm_nonneg _))
  have hh := (norm_inner_le_norm (𝕜 := ℂ) (trial f) ((transfer β R ^ (t+1)) (trial g))).trans
    (mul_le_mul_of_nonneg_left (((transfer β R ^ (t+1)).le_opNorm _).trans
      (mul_le_mul_of_nonneg_right hn (norm_nonneg _))) (norm_nonneg _))
  rw [cylinder_pair,Complex.norm_real,Real.norm_eq_abs] at hh
  exact (le_abs_self _).trans (hh.trans_eq (by ring))

theorem cost_pos {k : PairFn (Slice R)} (hk : StrictAmp k) : 0 < costMass k := by
  have hc : Continuous (fun z => k z^2) := by fun_prop
  exact integral_pos_of_integrable_nonneg_nonzero (x := (1,1)) hc
    (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun z => sq_nonneg _) (sq_pos_of_pos (hk _)).ne'

theorem cost_spectral {s : List (Edge R)} (hs : ∀ e, e ∈ s) {q : C(Slice R, ℝ)}
    (hq : ∀ y, 0 < q y) {β ε : ℝ} {t : ℕ} (he : ε ≤ 1)
    (hc : chainCost s (cylinder β R t) (lastWeight q) ≤ ε * costMass (cylinder β R t)) :
    (1-ε)^2 * costMass (cylinder β R t) ≤ ‖transfer β R‖^(2*(t+1)) := by
  have hk := cylinder_strict β R t
  have hm := cost_pos hk
  obtain ⟨u,hu,hu'⟩ := row_factor hs hk hq
  have hh : (1-ε)*costMass (cylinder β R t) ≤ ‖transfer β R‖^(t+1)*‖trial u‖*‖trial q‖ :=
    le_trans (by linarith only [hu',hc]) (cylinder_bound β t u q)
  have hh' := pow_le_pow_left₀ (mul_nonneg (sub_nonneg.mpr he) hm.le) hh 2
  rw [mul_pow,mul_pow,mul_pow,← pow_mul,Nat.mul_comm (t+1),mul_assoc _ (‖trial u‖^2),hu] at hh'
  exact le_of_mul_le_mul_right (by linarith only [hh']) hm

#print axioms cylinder_strict
#print axioms cylinder_pair
#print axioms cylinder_bound
#print axioms cost_pos
#print axioms cost_spectral
end
end GapChain.Thermal
