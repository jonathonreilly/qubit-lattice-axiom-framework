import PrepareUnique

/-! Weighted complex exponentials as bounded continuous functions of
the nonnegative frequency. Uniform approximation on the closed upper
half-plane by entire functions with truncated frequencies. -/

noncomputable section
open Filter Topology Complex Set
open scoped NNReal BoundedContinuousFunction
namespace StressCharge.Preparation

abbrev Waves := ℝ≥0 →ᵇ ℂ

def osc (z : ℂ) (p : ℝ) := Complex.exp (z * (↑p * I))

theorem osc_bound {z : ℂ} (hz : z ∈ roof) {p : ℝ} (hp : 0 ≤ p) : ‖osc z p‖ ≤ 1 := by
  rw [osc,norm_exp,Real.exp_le_one_iff]
  simp only [mul_re,mul_im,ofReal_im,ofReal_re,I_re,I_im]
  have g : 0 ≤ z.im := hz
  nlinarith

open scoped Classical

def beam (z : ℂ) : Waves :=
  if h : z ∈ roof then
    BoundedContinuousFunction.ofNormedAddCommGroup
      (fun p : ℝ≥0 => osc z p / ↑(1+(p:ℝ)))
      (by
        unfold osc
        apply Continuous.div
        · fun_prop
        · fun_prop
        · intro p
          exact Complex.ofReal_ne_zero.mpr (by positivity))
      1 (by
        intro p
        rw [norm_div,Complex.norm_real,Real.norm_of_nonneg (by positivity)]
        exact (div_le_one (by positivity : 0 < 1+(p:ℝ))).mpr
          ((osc_bound h p.coe_nonneg).trans (le_add_of_nonneg_right p.coe_nonneg)))
  else 0

theorem beam_apply {z : ℂ} (hz : z ∈ roof) (p : ℝ≥0) :
    beam z p = osc z p / ↑(1+(p:ℝ)) := by
  rw [beam,dif_pos hz]
  rfl

def topFreq (n : ℕ) : Waves :=
  BoundedContinuousFunction.ofNormedAddCommGroup
    (fun p : ℝ≥0 => ↑(min (p:ℝ) n) * I)
    (by fun_prop) n (by
      intro p
      rw [norm_mul,norm_I,mul_one,Complex.norm_real,Real.norm_of_nonneg
        (le_min p.coe_nonneg (Nat.cast_nonneg _))]
      exact min_le_right _ _)

def cutBeam (n : ℕ) (z : ℂ) : Waves := NormedSpace.exp (z • topFreq n) * beam 0

theorem cut_apply (n : ℕ) (z : ℂ) (p : ℝ≥0) :
    cutBeam n z p = osc z (min (p:ℝ) n) / ↑(1+(p:ℝ)) := by
  let ev : Waves →+* ℂ := {
    toFun := fun f => f p
    map_one' := rfl
    map_zero' := rfl
    map_add' := fun _ _ => rfl
    map_mul' := fun _ _ => rfl }
  have c : Continuous ev := (BoundedContinuousFunction.evalCLM ℂ p (β := ℂ)).continuous
  change ev (NormedSpace.exp (z • topFreq n)) * beam 0 p = _
  rw [NormedSpace.map_exp ev c,← Complex.exp_eq_exp_ℂ,beam_apply (show (0:ℂ) ∈ roof by simp [roof])]
  change osc z (min (p:ℝ) n) * (osc 0 p / _) = _
  simp [osc,div_eq_mul_inv]

theorem cut_entire (n : ℕ) : Differentiable ℂ (cutBeam n) := by
  have h : Differentiable ℂ (NormedSpace.exp : Waves → Waves) :=
    fun _ => (hasFDerivAt_exp (𝕂 := ℂ)).differentiableAt
  have k : Differentiable ℂ (fun z : ℂ => z • topFreq n) := by fun_prop
  exact (h.comp k).mul (differentiable_const _)

theorem beam_lim : TendstoUniformlyOn cutBeam beam atTop roof := by
  apply Metric.tendstoUniformlyOn_iff.mpr
  intro ε he
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop (4/ε))]
    with n hn
  intro z hz
  rw [dist_eq_norm]
  refine lt_of_le_of_lt ?_ (half_lt_self he)
  apply (BoundedContinuousFunction.norm_le (half_pos he).le).mpr
  intro p
  change ‖beam z p - cutBeam n z p‖ ≤ _
  rw [beam_apply hz,cut_apply,← sub_div,norm_div,Complex.norm_real,
    Real.norm_of_nonneg (by positivity : 0 ≤ 1+(p:ℝ))]
  rcases le_total (p:ℝ) n with e|e
  · rw [min_eq_left e,sub_self,norm_zero,zero_div]
    positivity
  rw [min_eq_right e]
  apply (div_le_iff₀ (by positivity : 0 < 1+(p:ℝ))).mpr
  refine (norm_sub_le _ _).trans ((add_le_add (osc_bound hz p.coe_nonneg)
    (osc_bound hz (Nat.cast_nonneg _))).trans ?_)
  have a := (div_le_iff₀ he).mp (hn.trans e)
  linarith

theorem beam_cont : ContinuousOn beam roof :=
  beam_lim.continuousOn (Eventually.of_forall fun n => (cut_entire n).continuous.continuousOn).frequently

theorem beam_diff : DifferentiableOn ℂ beam sky :=
  (beam_lim.mono (show sky ⊆ roof from fun z hz => (show 0 < z.im from hz).le)).tendstoLocallyUniformlyOn.differentiableOn
    (Eventually.of_forall fun n => (cut_entire n).differentiableOn) open_sky

#print axioms cut_entire
#print axioms beam_lim
#print axioms beam_cont
#print axioms beam_diff
end StressCharge.Preparation
