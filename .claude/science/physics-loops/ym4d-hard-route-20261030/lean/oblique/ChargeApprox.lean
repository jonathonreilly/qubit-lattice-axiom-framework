import ChargeDomain
import ChargeMorera

/-! Approximation by finite-energy vectors. The two orders can be
approximated separately. No locality property for spectral cutoffs
is used or required. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {x y : H} {z : ℂ} {s b a M t : ℝ}

include hE in
theorem cutoff_limit (x : H) : Tendsto (fun r => E (low r) x) atTop (𝓝 x) := by
  have one : IsBddMeasurableFun (fun _ => 1) := ⟨measurable_const,1,fun _ => by simp⟩
  have m : ∀ᶠ r : ℝ in atTop, Measurable (mark (low r)) ∧
      ∀ p, ‖mark (low r) p‖ ≤ 1 := by
    refine Eventually.of_forall fun r => ⟨(mark_bound _).1,fun p => ?_⟩
    by_cases h : p ∈ (low r).1 <;> simp [mark,h]
  have v := spectral_limit hE x one m (fun p => by
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_ge_atTop |p 0|] with r hr
    exact (Set.indicator_of_mem (s := (low r).1) (a := p) hr (fun _ => (1:ℂ))).symm)
  rw [(pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).2.2.2] at v
  refine v.congr' (Eventually.of_forall fun r => ?_)
  rw [mark,pvmIntegral_indicator_one hE.isPVM facts weakFacts]

include hE in
theorem cutoff_domain (r : ℝ) (x : H) : InDomain E (E (low r) x) := by
  let f := fun p : RealVec4 => mark (low r) p * (↑(1+|p 0|:ℝ) : ℂ)
  have b : IsBddMeasurableFun f := by
    refine ⟨(mark_bound _).1.mul (by fun_prop),1+|r|,fun p => ?_⟩
    unfold f
    by_cases h : p ∈ (low r).1
    · rw [mark,Set.indicator_of_mem h,one_mul,Complex.norm_real,Real.norm_of_nonneg (by positivity)]
      exact add_le_add_right (le_trans (show |p 0| ≤ r from h) (le_abs_self _)) _
    · rw [mark,Set.indicator_of_notMem h,zero_mul,norm_zero]
      positivity
  have k := (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).1
  have e := k _ _ resolvent_bdd b
  have m : (fun p => resolvent p * f p) = mark (low r) := by
    funext p
    unfold f resolvent
    rw [mul_left_comm,← Complex.ofReal_mul,div_mul_cancel₀ _ (by positivity),
      Complex.ofReal_one,mul_one]
  rw [m,mark,pvmIntegral_indicator_one hE.isPVM facts weakFacts] at e
  exact ⟨pvmIntegral E f x,congrArg (fun A : BddOp H => A x) e⟩

include hE in
theorem by_cutoff {S : Set ℂ} {F : H → ℂ → ℂ} {C : ℝ}
    (d : ∀ y, InDomain E y → DifferentiableOn ℂ (F y) S)
    (k : ∀ y z, z ∈ S → ‖F x z - F y z‖ ≤ C * ‖x-y‖) : Half (F x) S := by
  have u : TendstoUniformlyOn (fun r => F (E (low r) x)) (F x) atTop S := by
    have t := ((tendsto_const_nhds (x := x)).sub (cutoff_limit hE x)).norm.const_mul C
    rw [sub_self,norm_zero,mul_zero] at t
    apply Metric.tendstoUniformlyOn_iff.mpr
    intro ε hε
    filter_upwards [t.eventually (gt_mem_nhds hε)] with r hr
    intro z hz
    rw [dist_eq_norm]
    exact (k _ _ hz).trans_lt hr
  have a := fun r => d _ (cutoff_domain hE r x)
  exact ⟨u.continuousOn (Frequently.of_forall fun r => (a r).continuousOn),
    (u.mono interior_subset).tendstoLocallyUniformlyOn.differentiableOn
      (Eventually.of_forall fun r => (a r).mono interior_subset) isOpen_interior⟩

#print axioms cutoff_limit
#print axioms cutoff_domain
#print axioms by_cutoff
end StressCharge.Wightman
