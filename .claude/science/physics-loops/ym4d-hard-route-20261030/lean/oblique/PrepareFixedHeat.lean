import PrepareHeat

/-! A test at one positive time sees Cauchy convergence at every
fixed energy cutoff. A separate short-time estimate controls the
tails in the other direction. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

variable {t : ℝ} (ht : 0 < t)

include ht in
theorem fixed_heat (x : H) (v : ℝ) :
    ‖E (low v) x‖^2 ≤ Real.exp (t*v) * heat hE x t := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  have a := norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts (mark_bound (low v)) x
  unfold mark at a
  rw [pvmIntegral_indicator_one hE.isPVM facts weakFacts] at a
  rw [a,heat,← integral_const_mul]
  have i : Integrable (fun p => ‖mark (low v) p‖^2) (diagPos hE.isPVM x) := by
    refine Integrable.of_bound ((mark_bound (low v)).1.norm.pow_const 2).aestronglyMeasurable 1
      (.of_forall fun p => ?_)
    by_cases h : p ∈ (low v).1 <;> simp [mark,h]
  refine integral_mono i ((heat_integrable hE x ht).const_mul _) fun p => ?_
  change ‖mark (low v) p‖^2 ≤ Real.exp (t*v) * kernel t p
  by_cases h : p ∈ (low v).1
  · rw [mark,Set.indicator_of_mem h,norm_one,one_pow,kernel,← Real.exp_add,Real.one_le_exp_iff]
    linarith only [mul_le_mul_of_nonneg_left (show |p 0| ≤ v from h) ht.le]
  rw [mark,Set.indicator_of_notMem h,norm_zero,zero_pow (by decide : 2 ≠ 0),kernel]
  positivity

include ht in
theorem tail_heat (x : H) (v : ℝ) :
    heat hE x t ≤ heat hE (E (low v) x) t + Real.exp (-(t/2)*v) * heat hE x (t/2) := by
  have a := heat_integrable hE x ht
  have b := a.indicator (low v).2
  have c := (heat_integrable hE x (half_pos ht)).const_mul (Real.exp (-(t/2)*v))
  rw [at_projection hE ht,heat,heat,← integral_const_mul,← integral_add b c]
  apply integral_mono a (b.add c)
  intro p
  simp only [Pi.add_apply]
  by_cases h : p ∈ (low v).1
  · rw [Set.indicator_of_mem h]
    exact le_add_of_nonneg_right (mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le)
  rw [Set.indicator_of_notMem h,zero_add,kernel,kernel,← Real.exp_add,Real.exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left (show v ≤ |p 0| from le_of_not_ge h) ht.le]

include ht in
theorem continuous_heat : Continuous (fun x => heat hE x t) := by
  have b := hyper_bdd (show 0 ≤ t/2 by positivity) (show 0 ≤ Complex.I.im by simp)
  have f : ∀ p, ‖hyper (t/2) Complex.I p‖^2 = kernel t p := by
    intro p
    rw [(at_i _ _).1,Complex.norm_real,kernel,Real.norm_of_nonneg (Real.exp_pos _).le,
      sq,← Real.exp_add,kernel]
    ring_nf
  have h (x : H) : heat hE x t = ‖pvmIntegral E (hyper (t/2) Complex.I) x‖ ^ 2 := by
    rw [norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts b,heat]
    simp_rw [f]
  simp_rw [h]
  exact ((pvmIntegral E _).continuous.norm.pow _)

#print axioms fixed_heat
#print axioms tail_heat
#print axioms continuous_heat
end StressCharge.Preparation
