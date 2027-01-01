import PrepareOrbit

/-! A one-sided sign test for every vector. Integrate the sine in time
before taking a short-time limit, so there is no moment hypothesis. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def freq (d p : RealVec4) : ℝ := d 0*p 0 - (d 1*p 1 + d 2*p 2 + d 3*p 3)

theorem phase_ray (d p : RealVec4) (t : ℝ) :
    minkowskiPhase (t • d) p = Complex.exp (↑(t * freq d p) * Complex.I) := by
  rw [phase_real]
  simp only [Pi.smul_apply, smul_eq_mul, freq]
  congr 3
  ring

theorem freq_cont (d : RealVec4) : Continuous (freq d) := by
  unfold freq
  fun_prop

include hE in
theorem ray_value (d : RealVec4) (x : H) (t : ℝ) :
    (⟪x, ray T d t x⟫_ℂ).im =
      ∫ p, Real.sin (t * freq d p) ∂diagPos hE.isPVM x := by
  have b := phase_bound (t • d)
  have e := eq_of_hasWeakIntegrals (hE.translation_eq (t • d))
    (hasWeakIntegrals_pvmIntegral hE.isPVM facts calcFacts weakFacts b)
  have k : ray T d t = pvmIntegral E (minkowskiPhase (t • d)) := e
  rw [k,inner_pvmIntegral_self hE.isPVM facts calcFacts weakFacts b]
  refine (integral_im (integrable_diagPos hE.isPVM facts x b)).symm.trans ?_
  apply integral_congr_ae
  filter_upwards with p
  change (minkowskiPhase _ _).im = _
  rw [phase_ray,Complex.exp_ofReal_mul_I_im]

theorem sine_mean {a : ℝ} (ha : 0 < a) {f : ℝ} (hf : 0 ≤ f) :
    0 ≤ ∫ t in Set.Ioc (0:ℝ) a, Real.sin (t * f) := by
  rw [← intervalIntegral.integral_of_le ha.le]
  rcases hf.eq_or_lt with h|h
  · simp [← h]
  rw [intervalIntegral.integral_comp_mul_right Real.sin h.ne',integral_sin,
    zero_mul,Real.cos_zero,smul_eq_mul]
  exact mul_nonneg (by positivity) (sub_nonneg.mpr (Real.cos_le_one _))

include hE in
theorem ray_positive {d : RealVec4} (hd : ∀ p ∈ closedFutureCone, 0 ≤ freq d p) :
    Positive (ray T d) := by
  intro x
  by_contra! neg
  obtain ⟨a,ha,h⟩ := mem_nhdsGT_iff_exists_Ioc_subset.mp neg
  let g := fun t => (⟪x,ray T d t x⟫_ℂ).im
  have hn (t : ℝ) (ht : t ∈ Set.Ioc 0 a) : g t < 0 := by
    have z : g t / t < 0 := h ht
    simpa using (div_lt_iff₀ ht.1).mp z
  have hc : Continuous g :=
    Complex.continuous_im.comp (continuous_const.inner (𝕜 := ℂ) (ray_cont T d x))
  have z := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (g := fun _ => 0) ha hc.continuousOn continuous_const.continuousOn
    (fun t ht => (hn t ht).le) ⟨a,⟨ha.le,le_rfl⟩,hn a ⟨ha,le_rfl⟩⟩
  rw [intervalIntegral.integral_of_le ha.le,intervalIntegral.integral_zero] at z
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  let F := fun t p => Real.sin (t * freq d p)
  have c : Continuous (Function.uncurry F) :=
    Real.continuous_sin.comp (continuous_fst.mul ((freq_cont d).comp continuous_snd))
  have i : Integrable (Function.uncurry F)
      ((volume.restrict (Set.Ioc 0 a)).prod (diagPos hE.isPVM x)) := by
    apply Integrable.of_bound c.aestronglyMeasurable 1
    exact Eventually.of_forall fun q => by rw [Real.norm_eq_abs]; exact Real.abs_sin_le_one _
  have r (t : ℝ) : g t = ∫ p, F t p ∂diagPos hE.isPVM x := ray_value hE _ _ _
  simp_rw [r] at z
  rw [integral_integral_swap i] at z
  apply (not_lt_of_ge _ z)
  apply integral_nonneg_of_ae
  filter_upwards [ae_mem_diagPos hE.isPVM facts hE.supportedOn x] with p hp
  exact sine_mean ha (hd p hp)

#print axioms phase_ray
#print axioms ray_value
#print axioms sine_mean
#print axioms ray_positive
end StressCharge.Preparation
