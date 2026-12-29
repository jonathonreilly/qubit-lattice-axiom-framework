import Bridge
import Sparse

/-! Apply the spatial estimates to the calibrated SU(2) scalar limit.
The choice of tuple for an obstruction is allowed to depend on
the component and on the requested lower edge. -/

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

theorem cone (hr : HasReconstruction σ hp)
    (he : SystemsWithFiveBounds.EnergyDominatesMomentum σ hp 0) : ConeLaw σ hp := by
  have hi := IntegralConstructionArgument.integralConstruction_holds
  have hc := IntegralLawsProof.spectralIntegralLaws_holds hi
  have hs := projectionValuedMeasure_concentrated_on_support
  have hg := GeneratorsAndFlows.generatorFlowTheorem_holds hc hs hi
  obtain ⟨_,⟨E,hj,rfl⟩,hcone⟩ := he
  exact cone_of_joint hg hr hj (hs 2 _ E) hcone

def Result (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) → ∀ ξ,
      let φ := A.comp ξ
      HasUniqueVacuum φ ∧
      (∃ hp : IsPosSemidef (reflectionForm φ),
        HasReconstruction φ hp ∧ ConeLaw φ hp ∧ Windows φ hp) ∧
      (∀ N, Sparse φ N ↔ HasMassGap φ (rate N)) ∧
      ((∃ N, Sparse φ N) ↔ ∃ m : ℝ, 0 < m ∧ HasMassGap φ m) ∧
      ((¬ ∃ m : ℝ, 0 < m ∧ HasMassGap φ m) →
        ∀ N : ℕ, ∃ X : Upper, ∀ B : ℝ, ∀ᶠ k in atTop, ∀ a : ℝ, |a| ≤ N →
          ratio N ^ k * B < correlation φ X k a)

theorem su2 : FixedObservableLimit Result := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_⟩ := hlim g₀ hg
  have hcopy := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A₀,_,_,hA₀,_⟩ := hcopy
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,⟨A₀,hA₀⟩,fun A hA ξ => ?_⟩
  obtain ⟨X,hX⟩ := common_entry hs
  obtain ⟨_,_,hh⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,ha⟩ := hh 1 ⟨zero_lt_one,le_rfl⟩
  have hξ := ha A hA ξ
  obtain ⟨hp,hr,_⟩ := hξ.reconstruction.conditions.2.2
  have hc := cone hr (hξ.reconstruction.energyBound hp 0)
  exact ⟨unique hs A hA ξ,⟨hp,hr,hc,windows hr hξ.clustering (hX A hA ξ) hc⟩,
    sparse_iff hr hc,positive_iff hr hc,obstruction hr hc⟩

#print axioms cone
#print axioms su2
end
end Momentum
