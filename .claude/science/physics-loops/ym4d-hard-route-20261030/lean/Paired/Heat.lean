import Stride

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

open ReflectionPositivity.PairMeasureOperators ReflectionPositivity.ShiftSpectralMeasure
open SpectralTheory

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}

def heatAt (t : ℝ≥0) (v : (nonnegReals : Set (Fin 1 → ℝ))) :=
  Complex.exp (-(((t+t : ℝ≥0) : ℝ) : ℂ) * ((v.val 0 : ℝ) : ℂ))

def weightAt (t : ℝ≥0) (v : Fin 2 → ℝ) := Real.exp (-((t:ℝ)+t) * v 0)

/-- Momentum.heat_law with the time parameter left free. -/
theorem heat_time (hg : GeneratorsAndFlows.GeneratorFlowTheorem)
    (hr : HasReconstruction σ p) {E : ProjectionMeasure 2 (PhysicalSpace σ p)}
    (hj : SpectralTheory.IsJointSpectralMeasure E (energyMomentumPair σ p 0))
    (x : PhysicalSpace σ p) [IsFiniteMeasure (E.spectralValueMeasure x)]
    (hc : ∀ᵐ v ∂E.spectralValueMeasure x, |v 1| ≤ v 0) (t : ℝ≥0) :
    (∫ v, weightAt t v ∂E.spectralValueMeasure x) = ‖timeShift σ p t x‖^2 := by
  obtain ⟨F,hF,_,ht⟩ := hr.2.1.2.2.2.2.2.1
  have h₀ : E.coordinateOp 0 = F.coordinateOp 0 := (hj 0).symm.trans hF
  have hf := measurable_extendByZero nonnegReals (g := heatAt t) (by
    let g : (Fin 1 → ℝ) → ℂ := fun v =>
      Complex.exp (-(((t+t : ℝ≥0) : ℝ) : ℂ) * ((v 0 : ℝ) : ℂ))
    have hm : Measurable g := by unfold g; fun_prop
    exact hm.comp measurable_subtype_coe)
  have hop := (ht (t+t)).trans (Momentum.from_coordinate hg E 0 F h₀ hf)
  have he : (⟪x,timeShift σ p (t+t) x⟫_ℂ).re = ‖timeShift σ p t x‖^2 := by
    rw [(dynamics hr).add,← (dynamics hr).symm]
    exact inner_self_eq_norm_sq (𝕜 := ℂ) _
  refine Eq.trans ?_ he
  symm
  apply Momentum.expectation E x _ _ (hf.comp (measurable_coordProj 0)) hop
  filter_upwards [hc] with v h
  have hmem : coordProj 0 v ∈ (nonnegReals : Set (Fin 1 → ℝ)) := (abs_nonneg _).trans h
  rw [Function.comp_apply,extendByZero_apply_of_mem nonnegReals (heatAt t) ⟨coordProj 0 v,hmem⟩]
  have hn : 0 ≤ v 0 := (abs_nonneg _).trans h
  simp [heatAt,weightAt,coordProj,Complex.exp_re,Complex.norm_exp,
    Real.exp_le_one_iff,NNReal.coe_add]
  exact mul_nonpos_of_nonpos_of_nonneg
    (add_nonpos (neg_nonpos.mpr t.2) (neg_nonpos.mpr t.2)) hn

theorem joint_times (hr : HasReconstruction σ p)
    (he : SystemsWithFiveBounds.EnergyDominatesMomentum σ p 0) (x : PhysicalSpace σ p) :
    ∃ μ : Measure (Fin 2 → ℝ), IsFiniteMeasure μ ∧ (∀ᵐ v ∂μ, |v 1| ≤ v 0) ∧
      μ.real Set.univ = ‖x‖^2 ∧
      (∀ t : ℝ≥0, (∫ v, weightAt t v ∂μ) = ‖timeShift σ p t x‖^2) ∧
      (∫ v, Real.cos (v 1) ∂μ) = (⟪x,spaceShift σ p (Momentum.axis 1) x⟫_ℂ).re := by
  have hi := IntegralConstructionArgument.integralConstruction_holds
  have hc := IntegralLawsProof.spectralIntegralLaws_holds hi
  have hs := projectionValuedMeasure_concentrated_on_support
  have hg := GeneratorsAndFlows.generatorFlowTheorem_holds hc hs hi
  obtain ⟨_,⟨E,hj,rfl⟩,hcone⟩ := he
  have hE := hs 2 _ E
  let D := {v : Fin 2 → ℝ | |v 1| ≤ v 0}
  have hd : IsClosed D := isClosed_le (continuous_apply 1).abs (continuous_apply 0)
  have hf : IsFiniteMeasure (E.spectralValueMeasure x) := hE.isFiniteMeasure x
  have hv : ∀ᵐ v ∂E.spectralValueMeasure x, |v 1| ≤ v 0 := by
    have hz := (hE.support_subset_iff D hd).mp hcone
    rw [ae_iff]
    change E.spectralValueMeasure x Dᶜ = 0
    exact (E.spectralValueMeasure_apply x ⟨Dᶜ,hd.isOpen_compl.measurableSet⟩).trans
      (by rw [hz]; simp)
  exact ⟨_,hf,hv,(congrArg ENNReal.toReal (hE.spectralValueMeasure_univ x)).trans
    (ENNReal.toReal_ofReal (sq_nonneg _)),heat_time hg hr hj x hv,
    by simpa using Momentum.shift_law hg hr hj x 1⟩

theorem cosine_scaled {u E t : ℝ} (hu : |u| ≤ E) (ht : 0 ≤ t) :
    t^2 * (2*(1 - Real.cos u)) ≤ (1+2*t)^2 * (1 - Real.exp (-(t*E)))^2 := by
  have he := (abs_nonneg _).trans hu
  have h : (1+t*E)*Real.exp (-(t*E)) ≤ 1 := by
    rw [Real.exp_neg,← div_eq_mul_inv,div_le_iff₀ (Real.exp_pos _),one_mul,add_comm]
    exact Real.add_one_le_exp _
  have h₁ : 2*(1 - Real.cos u) ≤ (min E 2)^2 := by
    rcases le_total E 2 with h'|h'
    · rw [min_eq_left h']
      have hc : 1 - u ^ 2 / 2 ≤ Real.cos u := Real.one_sub_sq_div_two_le_cos
      linarith only [hc,pow_le_pow_left₀ (abs_nonneg _) hu 2,sq_abs u]
    · rw [min_eq_right h']
      linarith only [Real.neg_one_le_cos u]
  have hh : t * min E 2 ≤ (1+2*t)*(1 - Real.exp (-(t*E))) := by
    have hl : 0 ≤ 1 - Real.exp (-(t*E)) :=
      sub_nonneg.mpr (Real.exp_le_one_iff.mpr (neg_nonpos.mpr (mul_nonneg ht he)))
    rcases le_total E 2 with h'|h'
    · rw [min_eq_left h']
      linarith only [h,mul_le_mul_of_nonneg_right h' (mul_nonneg ht hl)]
    · rw [min_eq_right h']
      linarith only [h,mul_le_mul_of_nonneg_right h' (mul_nonneg ht (Real.exp_pos (-(t*E))).le)]
  apply (mul_le_mul_of_nonneg_left h₁ (sq_nonneg _)).trans
  rw [← mul_pow,← mul_pow]
  exact pow_le_pow_left₀ (mul_nonneg ht (le_min he (by norm_num))) hh _

theorem energy_scale (b E : ℝ) :
    b * (Real.exp (-b*E) * E) ≤ Real.exp (-1) := by
  have h := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (b*E-1)) (Real.exp_pos (-b*E)).le
  rw [← Real.exp_add,show b*E-1 + -b*E = -1 by ring] at h
  linarith only [h]

theorem scaled_decay (b E t : ℝ) (hb : 0 ≤ b) (ht : 0 ≤ t) :
    b * (Real.exp (-b*E) * (1 - Real.exp (-(t*E)))) ≤ t * Real.exp (-1) := by
  have hu : 1 - Real.exp (-(t*E)) ≤ t*E := by linarith only [Real.add_one_le_exp (-(t*E))]
  refine (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hu (Real.exp_pos _).le) hb).trans ?_
  rw [show b * (Real.exp (-b*E) * (t*E)) = t * (b * (Real.exp (-b*E) * E)) by ring]
  exact mul_le_mul_of_nonneg_left (energy_scale b E) ht

#print axioms heat_time
#print axioms joint_times
#print axioms cosine_scaled
#print axioms energy_scale
#print axioms scaled_decay
end
end Paired
