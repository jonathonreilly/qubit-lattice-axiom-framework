import PrepareOrbit

/-! Invariance under even one nonzero spatial lattice step forces
invariance in time. Apply vanishing boosts to growing integer multiples
of the step. -/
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

theorem small_tilt (f : ℝ → ℝ) (a : ℝ) (h : HasDerivAt f a 0)
    {r : ℝ} (hr : 0 < r) {t : ℝ} (ht : t ≠ 0) :
    Tendsto (fun n : ℕ => (f (t / (n*r)) - f 0) * (n*r))
      atTop (𝓝 (t * a)) := by
  have l : Tendsto (fun n : ℕ => t / (n*r)) atTop (𝓝[≠] 0) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨?_,?_⟩
    · exact tendsto_const_nhds.div_atTop
        (tendsto_natCast_atTop_atTop.atTop_mul_const hr)
    · filter_upwards [eventually_gt_atTop 0] with n hn
      exact div_ne_zero ht (by positivity)
  refine ((hasDerivAt_iff_tendsto_slope_zero.mp h).comp l |>.const_mul t).congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  simp only [Function.comp_apply,zero_add,smul_eq_mul]
  field_simp

theorem period_time {r : ℝ} (hr : 0 < r) {x : H}
    (fix : act T (Wightman.space r) x = x) (t : ℝ) : tick T t x = x := by
  by_cases ht : t = 0
  · rw [ht,tick_zero]
  have f (n : ℕ) : act T (Wightman.space (n*r)) x = x := by
    induction n with
    | zero =>
      rw [show Wightman.space ((0:ℕ)*r) = 0 by ext i; fin_cases i <;> simp [Wightman.space],
        act_zero]
    | succ n ih =>
      have e : Wightman.space (↑(n+1) * r) = Wightman.space r + Wightman.space (n*r) := by
        ext i
        fin_cases i <;> simp [Wightman.space,add_mul,add_comm]
      rw [e,act_add,ih,fix]
  let b := fun n : ℕ => t / (n*r)
  let y := fun n => T.rep (boost (b n)) x
  let a := fun n => time (Real.sinh (b n) * (n*r)) +
    Wightman.space ((Real.cosh (b n)-1) * (n*r))
  have l : Tendsto b atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.atTop_mul_const hr)
  have ly : Tendsto y atTop (𝓝 x) := by
    simpa only [Function.comp_def,rep_zero] using
      ((T.rep_continuous x).tendsto _).comp ((cont_boost.tendsto _).comp l)
  have la : Tendsto a atTop (𝓝 (time t)) := by
    have s := small_tilt _ _ (Real.hasDerivAt_sinh 0) hr ht
    have c := small_tilt _ _ (Real.hasDerivAt_cosh 0) hr ht
    rw [Real.cosh_zero,mul_one] at s
    rw [Real.sinh_zero,mul_zero] at c
    apply tendsto_pi_nhds.mpr
    intro i
    fin_cases i <;> simp [a,Wightman.space,time,b] at s c ⊢ <;>
      first | exact s | exact c
  have tr : Continuous fun z => act T z x :=
    (T.rep_continuous x).comp ((continuous_id.prodMk continuous_const).subtype_mk _)
  have m : Tendsto (fun n => act T (a n) x) atTop (𝓝 (tick T t x)) :=
    (tr.tendsto _).comp la
  have h (n : ℕ) : dist (act T (a n) x) x ≤ 2 * dist (y n) x := by
    let z := time (Real.sinh (b n) * (n*r)) + Wightman.space (Real.cosh (b n) * (n*r))
    have e : z = a n + Wightman.space (n*r) := by
      ext i
      fin_cases i <;> simp [z,a,time,Wightman.space,sub_mul]
    have u : act T z (y n) = y n := (tilted T (b n) (n*r) x).trans
      (congrArg (T.rep (boost (b n))) (f n))
    have v : act T z x = act T (a n) x := by rw [e,act_add,f]
    have w : dist (act T z x) (act T z (y n)) = dist x (y n) :=
      (T.rep (pureTranslation z)).dist_map _ _
    rw [v,u,dist_comm x] at w
    linarith [dist_triangle (act T (a n) x) (y n) x]
  have u := le_of_tendsto_of_tendsto (m.dist (tendsto_const_nhds (x := x)))
    ((ly.dist (tendsto_const_nhds (x := x))).const_mul 2) (Eventually.of_forall h)
  simpa using u

include hE in
theorem period_vacuum (unique : T.UniqueVacuum) {r : ℝ} (hr : 0 < r) {x : H}
    (fix : act T (Wightman.space r) x = x) : ∃ c : ℂ, x = c • T.vacuum :=
  unique x (fixed_all hE (period_time hr fix))

#print axioms small_tilt
#print axioms period_time
#print axioms period_vacuum
end StressCharge.Preparation
