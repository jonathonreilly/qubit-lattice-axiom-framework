import PrepareVelocity

/-! A bounded spectral multiplier with a linear energy majorant is
small on a slow unit vector. Its uniform bound only chooses the cutoff
and disappears from the conclusion. -/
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
  {v : H} {u K ε : ℝ}

theorem point_error (hu : 0 < u) (he : 0 < ε) {M : ℝ} {z : ℂ} {p : RealVec4}
    (a : ‖z‖ ≤ M) (b : u * ‖z‖ ≤ ε * (u + 2 * p 0)) :
    u^2 * ‖z‖^2 ≤ ε^2 * (2*u^2 + 8 * clip (u*M/ε) p) := by
  have h := pow_le_pow_left₀ (by positivity) b 2
  rw [mul_pow,mul_pow] at h
  rw [clip]
  rcases le_total ((u*M/ε)^2) (|p 0|^2) with l|l
  · rw [min_eq_left l]
    have m := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) a 2) (sq_nonneg u)
    have e : ε^2 * (u*M/ε)^2 = u^2 * M^2 := by field_simp
    nlinarith [mul_nonneg (sq_nonneg ε) (sq_nonneg u),
      mul_nonneg (sq_nonneg u) (sq_nonneg M)]
  · rw [min_eq_right l,sq_abs]
    refine h.trans (mul_le_mul_of_nonneg_left ?_ (sq_nonneg ε))
    nlinarith [sq_nonneg (u-2*p 0)]

include hE in
theorem multiplier_error (hv : ‖v‖ = 1) (hu : 0 < u) (h : Pulse.SlowAt T v (K*u))
    (he : 0 < ε) {f : RealVec4 → ℂ} (b : IsBddMeasurableFun f)
    (m : ∀ p ∈ closedFutureCone, u * ‖f p‖ ≤ ε * (u + 2*p 0)) :
    ‖pvmIntegral E f v‖ ≤ ε * Real.sqrt (2 + 8*K^2) := by
  have := isFiniteMeasure_diagPos hE.isPVM facts v
  obtain ⟨M,a⟩ := b.2
  let r := u*M/ε
  have i : Integrable (clip r) (diagPos hE.isPVM v) := by
    have c : Continuous (clip r) := by unfold clip; fun_prop
    apply Integrable.of_bound c.aestronglyMeasurable (r^2)
    filter_upwards with p
    rw [clip,Real.norm_of_nonneg (le_min (sq_nonneg _) (sq_nonneg _))]
    exact min_le_left _ _
  apply (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hu)
  rw [norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts b,← integral_const_mul]
  let g := fun p : RealVec4 => ε^2 * (2*u^2 + 8*clip r p)
  have ig : Integrable g (diagPos hE.isPVM v) :=
    ((integrable_const _).add (i.const_mul _)).const_mul _
  refine (integral_mono_of_nonneg (Eventually.of_forall fun p =>
    mul_nonneg (sq_nonneg _) (sq_nonneg _)) ig ?_).trans ?_
  · filter_upwards [ae_mem_diagPos hE.isPVM facts hE.supportedOn v] with p hp
    exact point_error hu he (a p) (m p hp)
  unfold g
  rw [integral_const_mul,integral_add (integrable_const _) (i.const_mul _),
    integral_const_mul (8:ℝ),integral_const,mass hE,hv,smul_eq_mul,mul_pow,Real.sq_sqrt (by positivity)]
  linarith only [mul_le_mul_of_nonneg_left (moment hE h r) (sq_nonneg ε)]

#print axioms point_error
#print axioms multiplier_error
end StressCharge.Preparation
