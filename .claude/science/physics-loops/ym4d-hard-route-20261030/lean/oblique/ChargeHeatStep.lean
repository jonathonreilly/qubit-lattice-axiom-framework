import ChargeCompare

/-! Split a finite-cutoff heat integral at an intermediate energy.
Its increment is positive and controlled by the exponential weight. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

variable {t : ℝ} (ht : 0 < t)

include hE ht in
theorem at_projection (x : H) (v : ℝ) :
    heat hE (E (low v) x) t =
      ∫ p, (low v).1.indicator (kernel t) p ∂diagPos hE.isPVM x := by
  have b := hyper_bdd (show 0 ≤ t/2 by positivity) (show 0 ≤ Complex.I.im by simp)
  have f : ∀ p, ‖hyper (t/2) Complex.I p‖^2 = kernel t p := by
    intro p
    rw [(at_i _ _).1,Complex.norm_real,kernel,Real.norm_of_nonneg (Real.exp_pos _).le,
      sq,← Real.exp_add,kernel]
    ring_nf
  have l := norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts b (E (low v) x)
  simp_rw [f] at l
  have m := mark_bound (low v)
  have q := norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts (multiplied b m) x
  have d := (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).1 _ _ b m
  rw [d,mark,pvmIntegral_indicator_one hE.isPVM facts weakFacts] at q
  apply l.symm.trans
  apply q.trans
  apply integral_congr_ae
  filter_upwards with p
  by_cases h : p ∈ (low v).1 <;> simp [h,f]

include hE ht in
theorem heat_diff (x : H) (v : ℝ) :
    heat hE (E (low v) x) t ≤ heat hE x t ∧
    heat hE x t ≤ heat hE (E (low v) x) t + Real.exp (-t*v) * ‖x‖^2 := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  have a := heat_integrable hE x ht
  have b := a.indicator (low v).2
  rw [at_projection hE ht,heat]
  constructor
  · apply integral_mono b a
    intro p
    by_cases h : p ∈ (low v).1
    · rw [Set.indicator_of_mem h]
    · rw [Set.indicator_of_notMem h]
      exact (Real.exp_pos _).le
  · have e : Real.exp (-t*v) * ‖x‖^2 =
        ∫ _ : RealVec4, Real.exp (-t*v) ∂diagPos hE.isPVM x := by
      rw [integral_const,mass hE,smul_eq_mul,mul_comm]
    rw [e,← integral_add b (integrable_const _)]
    apply integral_mono a (b.add (integrable_const _))
    intro p
    simp only [Pi.add_apply]
    by_cases h : p ∈ (low v).1
    · rw [Set.indicator_of_mem h]
      exact le_add_of_nonneg_right (Real.exp_pos _).le
    · rw [Set.indicator_of_notMem h,zero_add,kernel,Real.exp_le_exp]
      exact mul_le_mul_of_nonpos_left (le_of_not_ge h) (by linarith)

include hE ht in
theorem trivial_heat (x : H) : heat hE x t ≤ ‖x‖^2 := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  rw [heat,← mass hE]
  refine (le_abs_self _).trans ?_
  rw [← Real.norm_eq_abs,← one_mul ((diagPos hE.isPVM x).real _)]
  apply norm_integral_le_of_norm_le_const
  filter_upwards with p
  rw [kernel,Real.norm_of_nonneg (Real.exp_pos _).le,Real.exp_le_one_iff]
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr ht.le) (abs_nonneg _)

#print axioms at_projection
#print axioms heat_diff
#print axioms trivial_heat
end StressCharge.Wightman.Pulse
