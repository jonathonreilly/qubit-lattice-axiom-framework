import Finite

/-! An actual common positive-time tuple and one spatial displacement. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

def Windows (A : DecompositionData) (σ : TupleFunctional) (F : ℕ → PositiveSpan → ℕ → ℝ)
    (Z : PositiveSpan) :=
  ∃ (N : ℕ) (d : ℝ), 0 < d ∧ (∀ x, Start Z N d (A.comp x)) ∧
    ∀ ε : ℝ, 0 < ε →
      ∀ᶠ D : ℝ in atTop, ∀ (ι : Type) [Fintype ι] (s : ι → Site), Function.Injective s →
        (∀ x, Regular (A.comp x) s D N Z ε d) ∧ Regular σ s D N Z ε d ∧
        FiniteWindow F s D N Z ε d

def WindowResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∃ X : Upper, ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      Windows A (centredOf S) (values L M g₀ K v) (posTupleVec X)

theorem su2_windows : FixedObservableLimit WindowResult := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_⟩ := hlim g₀ hg
  have hcopy := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A₀,_,_,hA₀,_⟩ := hcopy
  obtain ⟨X,hX⟩ := common_entry hs
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,⟨A₀,hA₀⟩,X,fun A ha => ?_⟩
  obtain ⟨N,d,hd,h⟩ := seed hs ha (hX A ha)
  refine ⟨N,d,hd,h,fun ε he => ?_⟩
  filter_upwards [windows hw hs ha hd h he] with D hD
  intro I inst s hi
  obtain ⟨hp,hm⟩ := hD I s hi
  exact ⟨hp,hm,finite_window hw hd hm⟩

#print axioms su2_windows
end
end SpatialRank
