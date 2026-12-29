import Band
import Dilation

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {s t : ℝ}

theorem first_dilation (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (Z : PositiveSpan) (t : ℝ) :
    firstCost (centredOf S) ((t:ℂ) • Z) = t^2 * firstCost (centredOf S) Z := by
  unfold firstCost
  rw [← average_re ha,← average_re ha,← integral_const_mul]
  apply integral_congr_ae
  refine Eventually.of_forall fun x => ?_
  obtain ⟨p,hr,_⟩ := Excitation.unique h A ha x
  change firstCost (A.comp x) ((t:ℂ) • Z) = t^2 * firstCost (A.comp x) Z
  simp only [first_eq hr,map_smul,norm_smul,Complex.norm_real,Real.norm_eq_abs,mul_pow,sq_abs]
  ring

theorem phase_dilation {σ : TupleFunctional} (h : HasUniqueVacuum σ) (Z : PositiveSpan)
    (s : ℝ) (ht : t^2 ≤ 2) :
    surplus σ s ((t:ℂ) • Z) ≤ 8 * surplus σ s Z + 2*((t^2-1)*(1-2*s))^2 := by
  obtain ⟨p,hr,_⟩ := h
  have hw : 0 ≤ s^2 * firstCost σ Z + (obs σ Z 0 - obs σ Z 1) - 2*s * obs σ Z 0 := by
    rw [first_eq hr,readout hr,readout hr,orbit,orbit,Nat.cast_zero,Nat.cast_one,(dynamics hr).zero]
    exact sub_nonneg.mpr (loss_form (dynamics hr) _ _)
  rw [surplus_scaled hr]
  have hg := square_dilation (obs σ Z 0) (1-2*s) _ hw ht
  unfold surplus penalty
  linarith only [hg]

theorem mixed_dilation (h : Rich S) (ha : A.IsCanonical (centredOf S))
    (Z : PositiveSpan) (s : ℝ) (ht : t^2 ≤ 2) :
    excess (centredOf S) s ((t:ℂ) • Z) ≤
      8 * excess (centredOf S) s Z + 2*((t^2-1)*(1-2*s))^2 := by
  have := ha.isProb
  have := ha.compact
  have hi (Y) := (surplus_cont ha s Y).integrable_of_hasCompactSupport
    (μ := A.law) (HasCompactSupport.of_compactSpace _)
  let c := 2*((t^2-1)*(1-2*s))^2
  rw [← excess_eq ha,← excess_eq ha,← integral_const_mul,
    show 2*((t^2-1)*(1-2*s))^2 = ∫ _ : A.space, c ∂A.law by simp [c],
    ← integral_add ((hi Z).const_mul (8:ℝ)) (integrable_const _)]
  exact integral_mono (hi _) (((hi Z).const_mul _).add (integrable_const _))
    (fun x => phase_dilation (Excitation.unique h A ha x) Z s ht)

#print axioms first_dilation
#print axioms phase_dilation
#print axioms mixed_dilation
end
end Phase
