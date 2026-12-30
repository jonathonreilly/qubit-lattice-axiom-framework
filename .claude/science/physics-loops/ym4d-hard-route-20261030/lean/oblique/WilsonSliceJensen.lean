import WilsonSliceAmplify

/-!
Price the log ratio of the two path weights by the integral
of the square of just one of them.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def logPath (up : Bool) : Obs G N :=
  ⟨fun U => Real.log (path d β ct up U),
    (path d β ct up).continuous.log fun U => (path_pos _ _ _ _ U).ne'⟩

def ratio : Obs G N :=
  ⟨fun U => path d β ct true U / path d β ct false U,
    (path d β ct true).continuous.div (path d β ct false).continuous
      (fun U => (path_pos _ _ _ _ U).ne')⟩

def doubled := ∫ U, path d β ct true U * path d β ct true U ∂base G N

theorem Z_pos (G : GaugeModel) [SecondCountableTopology G.Carrier]
    (ct : Continuous G.normalizedRealTrace) (N : ℕ) [NeZero N] (β : ℝ) :
    0 < Split.Z G N β := by
  apply (integral_pos_iff_support_of_nonneg (fun U => (Real.exp_pos _).le)
    (integrable (base G N) (weight_cont ct β))).mpr
  change 0 < (base G N) (Function.support (weight β))
  rw [show Function.support (weight (G := G) (N := N) β) = Set.univ from
    Set.eq_univ_of_forall (fun _ => (Real.exp_pos _).ne'),measure_univ]
  exact zero_lt_one

theorem doubled_pos : 0 < doubled d ct β := by
  let f := path d β ct true
  have a (U : Field G N) : 0 < f U * f U :=
    mul_pos (path_pos _ _ _ _ U) (path_pos _ _ _ _ U)
  apply (integral_pos_iff_support_of_nonneg (fun U => (a U).le) (mul_int (base G N) f f)).mpr
  rw [show Function.support (fun U => f U*f U) = Set.univ from
    Set.eq_univ_of_forall (fun U => (a U).ne'),measure_univ]
  exact zero_lt_one

theorem ratio_kept : Kept d wall (ratio d ct β) := by
  intro U V
  exact congrArg₂ (· / ·) (marginal_kept d wall (piece d β true) U V)
    (marginal_kept d wall (piece d β false) U V)

variable [IsProbabilityMeasure (law G N β)]

omit [IsProbabilityMeasure (law G N β)] in
theorem mean_ratio :
    (∫ U, ratio d ct β U ∂law G N β) = doubled d ct β / Split.Z G N β := by
  rw [law_int ct,← marginal_int d wall (weight_cont ct β) (ratio d ct β).continuous
    (ratio_kept d ct β)]
  congr 1
  apply integral_congr_ae
  filter_upwards with U
  simp only [ratio,ContinuousMap.coe_mk]
  rw [← factorize d β ct U,mul_assoc,
    mul_div_cancel₀ _ (path_pos d β ct false U).ne']

theorem jensen :
    (∫ U, logPath d ct β true U - logPath d ct β false U ∂law G N β) ≤
      Real.log (doubled d ct β) - Real.log (Split.Z G N β) := by
  let μ := law G N β
  let f := ratio d ct β
  let m := doubled d ct β / Split.Z G N β
  have b := doubled_pos d ct β
  have z := Z_pos G ct N β
  have hp : 0 < m := div_pos b z
  have a : ∀ U, logPath d ct β true U - logPath d ct β false U ≤ f U / m - 1 + Real.log m := by
    intro U
    have r : 0 < f U := div_pos (path_pos d β ct true U) (path_pos d β ct false U)
    have h := Real.log_le_sub_one_of_pos (div_pos r hp)
    rw [Real.log_div r.ne' hp.ne',sub_le_iff_le_add] at h
    simpa only [f,ratio,logPath,ContinuousMap.coe_mk,
      Real.log_div (path_pos d β ct true U).ne' (path_pos d β ct false U).ne'] using h
  have i : Integrable (fun U => f U / m) μ := (integrable μ f.continuous).div_const m
  have l : Integrable (fun U => logPath d ct β true U - logPath d ct β false U) μ :=
    (integrable μ (logPath d ct β true).continuous).sub (integrable μ (logPath d ct β false).continuous)
  have e := integral_mono l ((i.sub (integrable_const 1)).add (integrable_const (Real.log m))) a
  simp only [Pi.add_apply,Pi.sub_apply] at e
  have p : Integrable (fun U => f U/m - 1) μ := i.sub (integrable_const 1)
  rw [integral_add p (integrable_const _),integral_sub i (integrable_const _),integral_div,
    mean_ratio d ct β,div_self hp.ne'] at e
  simpa [μ,m,Real.log_div b.ne' z.ne'] using e

#print axioms doubled_pos
#print axioms mean_ratio
#print axioms jensen
end ObliqueWilson.Time.Information
