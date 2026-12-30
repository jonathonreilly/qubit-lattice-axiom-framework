import Cone

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

/-- The unconditional rate estimate and the remaining estimate use the
same calibrated Wilson measurements. -/
def StrideResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    (∀ X b n, Compare (values L M g₀ K v) X b n (8 / ((b:ℝ)+2))) ∧
    (∀ X b n, 0 < b → Compare (values L M g₀ K v) X b n (Real.exp (-2) / (b:ℝ)^2)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∀ m : ℝ, 0 < m →
        (Strides (values L M g₀ K v) m ↔ ∀ x, HasMassGap (A.comp x) m) ∧
        (Strides (values L M g₀ K v) m ↔ OneDirection (values L M g₀ K v) m)

theorem su2_stride : FixedObservableLimit StrideResult := by
  obtain ⟨L₀,h⟩ := su2_grid
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,⟨A₀,ha₀⟩,_⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,⟨A₀,ha₀⟩,wilson_upper hw hs ha₀,
    wilson_quadratic hw hs ha₀,fun A ha m hm => ?_⟩
  have h₁ := strides_iff hw hs ha hm
  exact ⟨h₁,h₁.trans (criterion hw hs ha hm).symm⟩

#print axioms su2_stride
end
end Paired
