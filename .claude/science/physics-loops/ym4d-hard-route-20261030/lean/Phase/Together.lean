import Distribution

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- Same extraction, scalar observables and component. The strictly
subunit upper bound on the mixed statistics is a hypothesis. -/
def WithDistribution (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (A : DecompositionData) (D : SystemsWithFiveBounds.LimitConstants),
      A.IsCanonical (centredOf S) ∧ D.Valid ∧
      ∀ m : ℝ, 0 < m →
        (∀ B : DecompositionData, B.IsCanonical (centredOf S) →
          ∀ b : ℝ, ceilingAt (centredOf S) m b ↔ 1-b ≤ B.law.real (gapEvent B m)) ∧
        ((∃ b < 1, ceilingAt (centredOf S) m b) →
          ∃ (ξ : A.space) (T : ConfigSpace.FlatSequence),
            SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
            SystemsWithFiveBounds.OSAxioms D T ∧
            ModelSeams.IsNonGaussianOnSmoothQuadruple (A.comp ξ) ∧
            Moving (A.comp ξ) ∧ HasMassGap (A.comp ξ) m)

theorem su2_distribution : FixedObservableLimit WithDistribution := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,hng⟩ := hw
  refine ⟨A,D,hA,hD,fun m hm => ⟨fun B hB _ => distribution hs hB hm,?_⟩⟩
  intro hpos
  obtain ⟨ξ,hgap,hξ⟩ := together hs hA hm hng hpos
  obtain ⟨T,hT,hos⟩ := hseq ξ
  have he := (hallA A hA).1 ξ
  exact ⟨ξ,T,hT,hos,hξ,moving he.1 he.2.1,hgap⟩

#print axioms su2_distribution
end
end Phase
