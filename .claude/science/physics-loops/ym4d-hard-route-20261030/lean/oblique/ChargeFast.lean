import ChargeSpeed

/-! Lower speed via a bounded truncation. Only the scalar measures of
individual vectors are integrated. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

theorem rate_meas (t : ℝ) : Measurable fun p => rate t p ^ 2 :=
  (((wave_bound t).1.sub measurable_const).norm.div_const _).pow_const _

def clipped (a t : ℝ) (p : RealVec4) := min (a^2) (rate t p ^ 2)

include hE in
theorem clipped_limit {a : ℝ} (ha : 0 ≤ a) {x : H} (hx : E (low a) x = 0) :
    Tendsto (fun t => ∫ p, clipped a t p ∂diagPos hE.isPVM x)
      (𝓝[≠] 0) (𝓝 ((a * ‖x‖)^2)) := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  have k : (a * ‖x‖)^2 = ∫ _p : RealVec4, a^2 ∂diagPos hE.isPVM x := by
    rw [integral_const,mass hE,smul_eq_mul,mul_pow,mul_comm]
  rw [k]
  apply tendsto_integral_filter_of_dominated_convergence (fun _ => a^2)
  · exact Eventually.of_forall fun t => (measurable_const.min (rate_meas t)).aestronglyMeasurable
  · apply Eventually.of_forall
    intro t
    filter_upwards with p
    rw [Real.norm_of_nonneg (show 0 ≤ clipped a t p from
      le_min (sq_nonneg _) (sq_nonneg _))]
    exact min_le_left _ _
  · exact integrable_const _
  · filter_upwards [(project_iff hE _ _).mp hx] with p hp
    have h : a ≤ |p 0| := (not_le.mp hp).le
    have u := (tendsto_const_nhds (x := a^2)).min ((rate_limit p).pow 2)
    rw [min_eq_left (pow_le_pow_left₀ ha h 2)] at u
    exact u

include hE in
theorem clipped_le (a t : ℝ) (x : H) :
    (∫ p, clipped a t p ∂diagPos hE.isPVM x) ≤ speed T x t ^ 2 := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  rw [speed_sq hE]
  apply integral_mono
  · apply Integrable.of_bound (measurable_const.min (rate_meas t)).aestronglyMeasurable (a^2)
    filter_upwards with p
    rw [Real.norm_of_nonneg (le_min (sq_nonneg _) (sq_nonneg _))]
    exact min_le_left _ _
  · apply Integrable.of_bound (rate_meas t).aestronglyMeasurable ((2 / ‖t‖)^2)
    filter_upwards with p
    rw [Real.norm_of_nonneg (sq_nonneg _)]
    apply pow_le_pow_left₀ (by unfold rate; positivity)
    apply div_le_div_of_nonneg_right _ (norm_nonneg _)
    refine (norm_sub_le _ _).trans ?_
    rw [wave,Complex.norm_exp_ofReal_mul_I]
    norm_num
  · exact fun p => min_le_right _ _

include hE in
theorem fast {a : ℝ} (ha : 0 ≤ a) {x : H} (hx : E (low a) x = 0)
    {f : ℝ → ℝ} {c : ℝ} (lim : Tendsto f (𝓝[≠] 0) (𝓝 c))
    (h : ∀ t : ℝ, t ≠ 0 → speed T x t ≤ f t) :
    a * ‖x‖ ≤ c := by
  have pos : ∀ᶠ t : ℝ in 𝓝[≠] 0, t ≠ 0 := self_mem_nhdsWithin
  have hn : ∀ t : ℝ, 0 ≤ speed T x t := fun _ => by unfold speed; positivity
  have hc := ge_of_tendsto lim (pos.mono fun t ht => (hn t).trans (h t ht))
  apply (sq_le_sq₀ (by positivity) hc).mp
  apply le_of_tendsto_of_tendsto (clipped_limit hE ha hx) (lim.pow 2)
  filter_upwards [pos] with t ht
  exact (clipped_le hE a t x).trans (pow_le_pow_left₀ (hn _) (h t ht) _)

#print axioms clipped_limit
#print axioms clipped_le
#print axioms fast
end StressCharge.Wightman
