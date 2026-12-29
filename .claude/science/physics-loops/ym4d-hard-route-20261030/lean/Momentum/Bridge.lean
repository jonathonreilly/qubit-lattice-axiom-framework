import Application

/-! Obtain the two scalar integral formulas from a single joint
spectral measure on the cone. The marginals are identified by
uniqueness of the one-dimensional coordinate operators. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation
open ReflectionPositivity.PairMeasureOperators ReflectionPositivity.ShiftSpectralMeasure
open SpectralTheory

namespace Momentum
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

theorem calculus (E : ProjectionMeasure 2 H) : E.CalculusLaws :=
  IntegralLawsProof.spectralIntegralLaws_holds
    IntegralConstructionArgument.integralConstruction_holds 2 H E

theorem from_coordinate (hg : GeneratorsAndFlows.GeneratorFlowTheorem)
    (E : ProjectionMeasure 2 H) (r : Fin 2)
    (F : ProjectionMeasure 1 H) (h : E.coordinateOp r = F.coordinateOp 0)
    {f : (Fin 1 → ℝ) → ℂ} (hf : Measurable f) :
    F.functionalCalculus f = E.functionalCalculus (f ∘ coordProj r) := by
  let G := E.imageMeasure (coordProj r) (measurable_coordProj r)
  have he : G.coordinateOp 0 = E.coordinateOp r :=
    (calculus E).calculus_imageMeasure 1 _ (measurable_coordProj r) _ (measurable_coordFun 0)
  have eq : F = G := by
    apply ((hg H).2 1 G).eq_of_coordinateOps
    intro i
    fin_cases i
    exact h.symm.trans he.symm
  rw [eq]
  exact (calculus E).calculus_imageMeasure 1 _ (measurable_coordProj r) _ hf

theorem expectation (E : ProjectionMeasure 2 H) (x : H) [IsFiniteMeasure (E.spectralValueMeasure x)] (T : H →L[ℂ] H)
    (f : (Fin 2 → ℝ) → ℂ) (hf : Measurable f)
    (h : ofBounded T = E.functionalCalculus f)
    (g : (Fin 2 → ℝ) → ℝ)
    (he : ∀ᵐ p ∂E.spectralValueMeasure x, ‖f p‖ ≤ 1 ∧ (f p).re = g p) :
    (⟪x,T x⟫_ℂ).re = ∫ p, g p ∂E.spectralValueMeasure x := by
  have hh := (calculus E).inner_self f hf
  rw [← h] at hh
  have heq : ⟪x,T x⟫_ℂ = ∫ p, f p ∂E.spectralValueMeasure x :=
    hh ⟨x,Submodule.mem_top⟩
  rw [heq]
  have hi : Integrable f (E.spectralValueMeasure x) :=
    (integrable_const (1:ℝ)).mono' hf.aestronglyMeasurable (he.mono fun _ hh' => hh'.1)
  exact (integral_re hi).symm.trans (integral_congr_ae (he.mono fun _ hh' => hh'.2))

def heat (p : (nonnegReals : Set (Fin 1 → ℝ))) :=
  Complex.exp (-(((1+1 : ℝ≥0) : ℝ) : ℂ) * ((p.val 0 : ℝ) : ℂ))

theorem heat_law (hg : GeneratorsAndFlows.GeneratorFlowTheorem)
    (hr : HasReconstruction σ hp) {E : ProjectionMeasure 2 (PhysicalSpace σ hp)}
    (hj : SpectralTheory.IsJointSpectralMeasure E (energyMomentumPair σ hp 0))
    (x : PhysicalSpace σ hp) [IsFiniteMeasure (E.spectralValueMeasure x)]
    (hc : ∀ᵐ p ∂E.spectralValueMeasure x, |p 1| ≤ p 0) :
    (∫ p, Real.exp (-(2 * p 0)) ∂E.spectralValueMeasure x) = ‖timeShift σ hp 1 x‖^2 := by
  obtain ⟨F,hF,_,ht⟩ := hr.2.1.2.2.2.2.2.1
  have h₀ : E.coordinateOp 0 = F.coordinateOp 0 := (hj 0).symm.trans hF
  have hf := measurable_extendByZero nonnegReals (g := heat) (by
    let g : (Fin 1 → ℝ) → ℂ := fun p =>
      Complex.exp (-(((1+1 : ℝ≥0) : ℝ) : ℂ) * ((p 0 : ℝ) : ℂ))
    have hm : Measurable g := by unfold g;fun_prop
    exact hm.comp measurable_subtype_coe)
  have hop := (ht (1+1)).trans (from_coordinate hg E 0 F h₀ hf)
  have he : (⟪x,timeShift σ hp (1+1) x⟫_ℂ).re = ‖timeShift σ hp 1 x‖^2 := by
    rw [(dynamics hr).add,← (dynamics hr).symm]
    exact inner_self_eq_norm_sq (𝕜 := ℂ) _
  refine Eq.trans ?_ he
  symm
  apply expectation E x _ _ (hf.comp (measurable_coordProj 0)) hop
  · filter_upwards [hc] with p h
    have hmem : coordProj 0 p ∈ (nonnegReals : Set (Fin 1 → ℝ)) := (abs_nonneg _).trans h
    rw [Function.comp_apply,extendByZero_apply_of_mem nonnegReals heat ⟨coordProj 0 p,hmem⟩]
    have hn : 0 ≤ p 0 := (abs_nonneg _).trans h
    simp [heat,coordProj,Complex.exp_re,Complex.norm_exp,one_add_one_eq_two,neg_mul,
      Real.exp_le_one_iff,hn]

theorem shift_law (hg : GeneratorsAndFlows.GeneratorFlowTheorem)
    (hr : HasReconstruction σ hp) {E : ProjectionMeasure 2 (PhysicalSpace σ hp)}
    (hj : SpectralTheory.IsJointSpectralMeasure E (energyMomentumPair σ hp 0))
    (x : PhysicalSpace σ hp) [IsFiniteMeasure (E.spectralValueMeasure x)] (a : ℝ) :
    (∫ p, Real.cos (a * p 1) ∂E.spectralValueMeasure x) = (⟪x,spaceShift σ hp (axis a) x⟫_ℂ).re := by
  obtain ⟨F,hF,ht⟩ := (hr.2.2.1.2.2.2.2.2.2 0).1
  have h₁ : E.coordinateOp 1 = F.coordinateOp 0 := (hj 1).symm.trans hF
  let f : (Fin 1 → ℝ) → ℂ := fun p => Complex.exp (Complex.I * a * p 0)
  have hf : Measurable f := by unfold f;fun_prop
  have hop := (ht a).trans (from_coordinate hg E 1 F h₁ hf)
  have heq : a • spatialBasisVec 0 = axis a := by
    ext i
    fin_cases i <;> simp [axis,spatialBasisVec]
  rw [← heq]
  symm
  apply expectation E x _ _ (hf.comp (measurable_coordProj 1)) hop
  · exact Eventually.of_forall (by intro p;simp [f,coordProj,Complex.exp_re,Complex.norm_exp])

theorem cone_of_joint (hg : GeneratorsAndFlows.GeneratorFlowTheorem)
    (hr : HasReconstruction σ hp) {E : ProjectionMeasure 2 (PhysicalSpace σ hp)}
    (hj : SpectralTheory.IsJointSpectralMeasure E (energyMomentumPair σ hp 0))
    (hs : E.SupportLaws)
    (hc : E.support ⊆ {p | |p 1| ≤ p 0}) : ConeLaw σ hp := by
  intro x
  let D : Set (Fin 2 → ℝ) := {p | |p 1| ≤ p 0}
  have hd : IsClosed D := isClosed_le (continuous_apply 1).abs (continuous_apply 0)
  have hf : IsFiniteMeasure (E.spectralValueMeasure x) := hs.isFiniteMeasure x
  have ha : ∀ᵐ p ∂E.spectralValueMeasure x, |p 1| ≤ p 0 := by
    have hz := (hs.support_subset_iff D hd).mp hc
    rw [ae_iff]
    change E.spectralValueMeasure x Dᶜ = 0
    exact (E.spectralValueMeasure_apply x ⟨Dᶜ,hd.isOpen_compl.measurableSet⟩).trans
      (by rw [hz];simp)
  exact ⟨_,hf,ha,(congrArg ENNReal.toReal (hs.spectralValueMeasure_univ x)).trans
    (ENNReal.toReal_ofReal (sq_nonneg _)), heat_law hg hr hj x ha,shift_law hg hr hj x⟩

#print axioms calculus
#print axioms from_coordinate
#print axioms expectation
#print axioms heat_law
#print axioms shift_law
#print axioms cone_of_joint
end
end Momentum
