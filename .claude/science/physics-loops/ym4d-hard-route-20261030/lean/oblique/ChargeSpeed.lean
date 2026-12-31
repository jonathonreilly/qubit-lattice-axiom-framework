import ChargeInterval

/-! Speed of a time translation in a spectral subspace. The input of
the lower estimate need not be in the domain of the Hamiltonian. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def low (b : ℝ) : FourBorelSet :=
  ⟨{p | |p 0| ≤ b}, measurableSet_le (measurable_pi_apply 0).abs measurable_const⟩

def tick (T : HermitianScalarTheory H) (t : ℝ) := T.rep (pureTranslation (time t))

theorem tick_zero (x : H) : tick T 0 x = x := by
  have e : pureTranslation (time 0) = boost 0 := by
    apply Subtype.ext
    simp only [pureTranslation,boost,ConeTubeLorentz.realBoostMatrix_zero]
    exact Prod.ext (by ext i; fin_cases i <;> simp [time]) rfl
  rw [tick,e,rep_zero]

def speed (T : HermitianScalarTheory H) (x : H) (t : ℝ) := ‖tick T t x - x‖ / ‖t‖

def rate (t : ℝ) (p : RealVec4) := ‖wave t p - 1‖ / ‖t‖

theorem rate_le (p : RealVec4) {t : ℝ} (ht : t ≠ 0) : rate t p ≤ |p 0| := by
  rw [rate,div_le_iff₀ (norm_pos_iff.mpr ht),wave,mul_comm _ Complex.I]
  refine le_trans Real.norm_exp_I_mul_ofReal_sub_one_le ?_
  rw [norm_mul, Real.norm_eq_abs (p 0),mul_comm]

theorem rate_limit (p : RealVec4) :
    Tendsto (fun t => rate t p) (𝓝[≠] 0) (𝓝 |p 0|) := by
  have d := ((((hasDerivAt_id' (0:ℝ)).mul_const (p 0)).ofReal_comp).mul_const
    Complex.I).cexp
  have a := (hasDerivAt_iff_tendsto_slope_zero.mp d).norm
  simpa [rate,wave,norm_smul,div_eq_mul_inv,mul_comm] using a

include hE in
theorem mass (x : H) : (diagPos hE.isPVM x).real Set.univ = ‖x‖^2 := by
  have e := inner_apply_eq_diagPos hE.isPVM facts x FourBorelSet.univ
  rw [hE.isPVM.univ_eq,ComplexHilbert.idOp,ContinuousLinearMap.id_apply,
    inner_self_eq_norm_sq_to_K] at e
  apply Complex.ofReal_injective
  rw [Complex.ofReal_pow]
  exact e.symm

include hE in
theorem on_support {B : FourBorelSet} {x : H} (hx : E B x = x) :
    ∀ᵐ p ∂diagPos hE.isPVM x, p ∈ B.1 := by
  have h := mul_apply_eq_inter hE.isPVM facts B.compl B
  have e : (⟨B.compl.1 ∩ B.1,B.compl.2.inter B.2⟩ : FourBorelSet) =
      ⟨∅,MeasurableSet.empty⟩ := Subtype.ext (Set.compl_inter_self _)
  rw [e,apply_empty hE.isPVM facts] at h
  have z : E B.compl x = 0 := by
    rw [← hx]
    change (E B.compl * E B) x = 0
    rw [h]
    rfl
  filter_upwards [(project_iff hE _ _).mp z] with p hp using not_not.mp hp

theorem step_bound (t : ℝ) : IsBddMeasurableFun (fun p => wave t p - 1) := by
  refine ⟨(wave_bound t).1.sub measurable_const,2,fun p =>
    (norm_sub_le _ _).trans ?_⟩
  rw [wave,Complex.norm_exp_ofReal_mul_I]
  norm_num

include hE in
theorem speed_sq (x : H) (t : ℝ) :
    speed T x t ^ 2 = ∫ p, rate t p ^ 2 ∂diagPos hE.isPVM x := by
  have a := pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 1 (-1) (wave_bound t)
    (show IsBddMeasurableFun (fun _ => 1) from ⟨measurable_const,1,fun _ => by simp⟩)
  rw [(pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).2.2.2] at a
  simp only [one_mul,mul_one,← sub_eq_add_neg,one_smul,neg_smul] at a
  have e := norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts (step_bound t) x
  rw [a,_root_.sub_apply,time_integral hE,ComplexHilbert.idOp,ContinuousLinearMap.id_apply] at e
  simp only [speed,tick,rate,div_pow,integral_div,e]

include hE in
theorem slow {b : ℝ} (hb : 0 ≤ b) {x : H} (hx : E (low b) x = x)
    {t : ℝ} (ht : t ≠ 0) : speed T x t ≤ b * ‖x‖ := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  apply (sq_le_sq₀ (by unfold speed; positivity) (by positivity)).mp
  rw [speed_sq hE,mul_pow,← mass hE]
  refine (le_abs_self _).trans ?_
  rw [← Real.norm_eq_abs]
  apply norm_integral_le_of_norm_le_const
  filter_upwards [on_support hE hx] with p hp
  rw [Real.norm_of_nonneg (sq_nonneg _)]
  exact pow_le_pow_left₀ (by unfold rate; positivity) ((rate_le p ht).trans hp) _

#print axioms rate_limit
#print axioms on_support
#print axioms speed_sq
#print axioms slow
end StressCharge.Wightman
