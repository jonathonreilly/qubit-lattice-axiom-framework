import PrepareSign
import ChargeFast
import ChargeResponse

/-! A time Lipschitz bound controls all future ray rates on a bounded
range of directions. Use clipped spectral second moments, uniform in
the clipping parameter. -/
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
  {x : H} {u K : ℝ} {d : RealVec4}

def clip (a : ℝ) (p : RealVec4) := min (a^2) (|p 0|^2)

include hE in
theorem moment (h : Pulse.SlowAt T x K) (a : ℝ) :
    (∫ p, clip a p ∂diagPos hE.isPVM x) ≤ K ^ 2 := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  have l : Tendsto (fun t => ∫ p, clipped a t p ∂diagPos hE.isPVM x)
      (𝓝[≠] 0) (𝓝 (∫ p, clip a p ∂diagPos hE.isPVM x)) := by
    apply tendsto_integral_filter_of_dominated_convergence (fun _ => a^2)
    · exact Eventually.of_forall fun t => (measurable_const.min (rate_meas t)).aestronglyMeasurable
    · apply Eventually.of_forall
      intro t
      filter_upwards with p
      rw [Real.norm_of_nonneg (show 0 ≤ clipped a t p from
        le_min (sq_nonneg _) (sq_nonneg _))]
      exact min_le_left _ _
    · exact integrable_const _
    · exact Eventually.of_forall fun p => (tendsto_const_nhds (x := a^2)).min
        ((rate_limit p).pow 2)
  apply le_of_tendsto l
  have nz : ∀ᶠ t : ℝ in 𝓝[≠] 0, t ≠ 0 := self_mem_nhdsWithin
  filter_upwards [nz] with t ht
  have b : speed T x t ≤ K := (div_le_iff₀ (norm_pos_iff.mpr ht)).mpr (h t)
  exact (clipped_le hE a t x).trans (pow_le_pow_left₀ (by unfold speed; positivity) b 2)

theorem rate_aux {p : RealVec4} (hu : 0 < u) (b : 0 ≤ freq d p ∧ u * freq d p ≤ 2 * p 0)
    {t : ℝ} (ht : 0 < t) (ht' : t ≤ 1) :
    u^2 * (Real.sin (t * freq d p) / t) ≤ u^2 + clip (u/t) p := by
  rw [clip,← sub_le_iff_le_add',le_min_iff]
  constructor
  · have e : Real.sin (t * freq d p) / t ≤ 1 / t ^ 2 := by
      rw [div_le_div_iff₀ ht (by positivity)]
      nlinarith [mul_le_mul_of_nonneg_right (Real.sin_le_one (t * freq d p)) (sq_nonneg t)]
    rw [div_pow]
    nlinarith [mul_le_mul_of_nonneg_left e (sq_nonneg u),
      show u^2 * (1/t^2) = u^2 / t^2 by ring]
  · have c : Real.sin (t * freq d p) / t ≤ freq d p :=
      (div_le_iff₀ ht).mpr (by rw [mul_comm (freq d p) t]; exact Real.sin_le (mul_nonneg ht.le b.1))
    rw [sq_abs]
    nlinarith [mul_le_mul_of_nonneg_left c (sq_nonneg u),
      mul_le_mul_of_nonneg_left b.2 hu.le, sq_nonneg (u - p 0)]

include hE in
theorem ray_slow (hv : ‖x‖ = 1) (hu : 0 < u) (h : Pulse.SlowAt T x (K * u))
    (hd : ∀ p ∈ closedFutureCone, 0 ≤ freq d p ∧ u * freq d p ≤ 2 * p 0) :
    ∀ᶠ t : ℝ in 𝓝[>] 0, rate (ray T d) x t ≤ 1 + K^2 := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  filter_upwards [self_mem_nhdsWithin,eventually_nhdsWithin_of_eventually_nhds
    (ge_mem_nhds (zero_lt_one' ℝ))] with t ht ht'
  change 0 < t at ht
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hu)
  rw [rate,ray_value hE,← integral_div,← integral_const_mul]
  have a : Integrable (fun p => u^2 * (Real.sin (t * freq d p) / t))
      (diagPos hE.isPVM x) := by
    apply Integrable.const_mul
    apply Integrable.div_const
    apply Integrable.of_bound (Real.continuous_sin.comp
      (continuous_const.mul (freq_cont d))).aestronglyMeasurable 1
    exact Eventually.of_forall fun p => by rw [Real.norm_eq_abs]; exact Real.abs_sin_le_one _
  have c : Integrable (clip (u/t)) (diagPos hE.isPVM x) := by
    have m : Continuous (clip (u/t)) := by unfold clip; fun_prop
    apply Integrable.of_bound m.aestronglyMeasurable ((u/t)^2)
    filter_upwards with p
    rw [clip,Real.norm_of_nonneg (le_min (sq_nonneg _) (sq_nonneg _))]
    exact min_le_left _ _
  refine (integral_mono_ae a ((integrable_const (u^2)).add c) ?_).trans ?_
  · filter_upwards [ae_mem_diagPos hE.isPVM facts hE.supportedOn x] with p hp
    exact rate_aux hu (hd p hp) ht ht'
  · simp only [Pi.add_apply]
    rw [integral_add (integrable_const _) c,integral_const,mass hE,hv,smul_eq_mul]
    linarith [moment hE h (u/t)]

#print axioms moment
#print axioms rate_aux
#print axioms ray_slow
end StressCharge.Preparation
