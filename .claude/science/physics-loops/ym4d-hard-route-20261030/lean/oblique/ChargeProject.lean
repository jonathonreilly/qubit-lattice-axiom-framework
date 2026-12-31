import ChargeBoost
import YangMills.Construction.HilbertSpaces.CalculusOfAProjectionValuedMeasureWithBoundedFunctionsProof
import YangMills.Construction.HilbertSpaces.CompletionsAdjointsAndWeakIntegralsAreWellDefinedProof
import YangMills.Construction.HilbertSpace.CompletionViaRiesz
import YangMills.Construction.EuclideanSpectral.ProjMeasureBasicFactsProof
import YangMills.Construction.EuclideanSpectral.BoundedCalculusFromBasicFacts

/-! Use the actual projection-valued measure of the reconstruction.
A null projection means exclusion on the entire Hilbert space. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

theorem facts : EuclideanSpectral.ProjMeasureBasicFacts :=
  EuclideanSpectral.ProjMeasureBasicFacts.holds

theorem calcFacts : EuclideanSpectral.ProjMeasureBoundedCalculus :=
  EuclideanSpectral.projMeasureBoundedCalculus_of_basicFacts facts

theorem weakFacts : HilbertWellDefined.WellDefinedStatement :=
  HilbertWellDefined.wellDefinedStatement_holds
    FormCompletion.RieszRepresentation.formCompletionIsHilbertSpace_holds

def band (u : ℝ) : FourBorelSet :=
  ⟨{p | 0 < p 0 ∧ p 0 < u}, (measurable_pi_apply 0) (measurableSet_Ioo)⟩

def mark (B : FourBorelSet) : RealVec4 → ℂ := B.1.indicator (fun _ => 1)

theorem mark_bound (B : FourBorelSet) : IsBddMeasurableFun (mark B) :=
  ⟨measurable_const.indicator B.2,1,fun p => by
    by_cases h : p ∈ B.1 <;> simp [mark,h]⟩

include hE in
theorem vanishes_iff {u : RealVec4 → ℂ} (hu : IsBddMeasurableFun u) (x : H) :
    pvmIntegral E u x = 0 ↔ ∀ᵐ p ∂diagPos hE.isPVM x, u p = 0 := by
  have := isFiniteMeasure_diagPos hE.isPVM facts x
  obtain ⟨b,hb⟩ := hu.2
  have hi : Integrable (fun p => ‖u p‖^2) (diagPos hE.isPVM x) := by
    apply Integrable.of_bound (hu.1.norm.pow_const 2).aestronglyMeasurable (b^2)
    exact Eventually.of_forall fun p => by
      rw [Real.norm_of_nonneg (sq_nonneg _)]
      exact pow_le_pow_left₀ (norm_nonneg _) (hb p) 2
  have v := integral_eq_zero_iff_of_nonneg (fun _ => sq_nonneg _) hi
  rw [← norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts hu x] at v
  simpa only [sq_eq_zero_iff, norm_eq_zero, EventuallyEq, Pi.zero_apply] using v

include hE in
theorem project_iff (B : FourBorelSet) (x : H) :
    E B x = 0 ↔ ∀ᵐ p ∂diagPos hE.isPVM x, p ∉ B.1 := by
  rw [← pvmIntegral_indicator_one hE.isPVM facts weakFacts B]
  change pvmIntegral E (mark B) x = 0 ↔ _
  rw [vanishes_iff hE (mark_bound B)]
  apply eventually_congr
  filter_upwards with p
  by_cases hp : p ∈ B.1 <;> simp [mark,hp]

include hE in
theorem subproject {B C : FourBorelSet} (h : B.1 ⊆ C.1) (x : H) :
    E C (E B x) = E B x := by
  have e : (⟨C.1 ∩ B.1, C.2.inter B.2⟩ : FourBorelSet) = B :=
    Subtype.ext (Set.inter_eq_right.2 h)
  change (E C * E B) x = _
  rw [mul_apply_eq_inter hE.isPVM facts,e]

def wave (t : ℝ) (p : RealVec4) : ℂ := Complex.exp (↑(t*p 0) * Complex.I)

theorem wave_bound (t : ℝ) : IsBddMeasurableFun (wave t) :=
  ⟨by unfold wave; fun_prop,1,fun _ => (Complex.norm_exp_ofReal_mul_I _).le⟩

include hE in
theorem time_integral (t : ℝ) (x : H) :
    pvmIntegral E (wave t) x = T.rep (pureTranslation (time t)) x := by
  have k : wave t = minkowskiPhase (time t) := by
    ext1 p
    simp [wave,minkowskiPhase,minkowskiForm,toComplex,spaceBilin,spacePart,
      time,Fin.sum_univ_three,mul_comm]
  have a := hasWeakIntegrals_pvmIntegral hE.isPVM facts calcFacts weakFacts (wave_bound t)
  rw [← eq_of_hasWeakIntegrals (show HasWeakIntegrals E (wave t)
      ((T.rep (pureTranslation (time t))).toContinuousLinearEquiv : H →L[ℂ] H) by
    rw [k]; exact hE.translation_eq _) a]
  rfl

include hE in
theorem clock_iff (t : ℝ) (x : H) :
    T.rep (pureTranslation (time t)) x = x ↔
      ∀ᵐ p ∂diagPos hE.isPVM x, wave t p = 1 := by
  have one : IsBddMeasurableFun (fun _ => 1) :=
    ⟨measurable_const,1,fun _ => by simp⟩
  have b : IsBddMeasurableFun (fun p => (1:ℂ)*wave t p + (-1)*1) := by
    refine ⟨by unfold wave; fun_prop,2,fun p => ?_⟩
    simp only [one_mul,mul_one]
    refine (norm_add_le _ _).trans ?_
    rw [wave,Complex.norm_exp_ofReal_mul_I]
    norm_num
  have v := vanishes_iff hE b x
  rw [pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 1 (-1) (wave_bound t) one,
    (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).2.2.2,
    one_smul, neg_smul, one_smul, ← sub_eq_add_neg, _root_.sub_apply,
    time_integral hE, sub_eq_zero] at v
  simpa only [one_mul,mul_one,← sub_eq_add_neg,sub_eq_zero,ComplexHilbert.idOp,ContinuousLinearMap.id_apply] using v

#print axioms vanishes_iff
#print axioms project_iff
#print axioms subproject
#print axioms time_integral
#print axioms clock_iff
end StressCharge.Wightman
