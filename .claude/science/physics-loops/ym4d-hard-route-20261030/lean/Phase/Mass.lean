import Bound

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- Same calibrated limit and same phase. A uniform positive
floor for the finite readings is still a premise. -/
def WithFloor (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (A : DecompositionData) (D : SystemsWithFiveBounds.LimitConstants),
      A.IsCanonical (centredOf S) ∧ D.Valid ∧
      (∀ Z B, 0 ≤ B → firstCost (centredOf S) Z ≤ B →
        2 / (B+2) ≤ loss (centredOf S) Z) ∧
      ∀ P : Placement,
        ((∃ b > 0, commonFloor L M g₀ K v P b) ↔
          ∃ m > 0, 0 < A.law.real (gapEvent A m)) ∧
        ∀ b > 0, commonFloor L M g₀ K v P b →
          b/4 ≤ A.law.real (gapEvent A (b/8)) ∧
          ∃ (ξ : A.space) (T : ConfigSpace.FlatSequence),
            SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
            SystemsWithFiveBounds.OSAxioms D T ∧
            ModelSeams.IsNonGaussianOnSmoothQuadruple (A.comp ξ) ∧
            Moving (A.comp ξ) ∧ HasMassGap (A.comp ξ) (b/8)

theorem su2_floor : FixedObservableLimit WithFloor := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  have hw₁ := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,hng⟩ := hw₁
  refine ⟨A,D,hA,hD,fun Y _ => bounded_floor hs hA Y,fun P => ⟨?_,?_⟩⟩
  · rw [← floor_iff hs hA]
    exact exists_congr fun _ => and_congr_right fun _ => common_iff hw hs hA P
  intro b hb hf
  have he := floor_mass hs hA hb ((common_iff hw hs hA P).mp hf)
  refine ⟨he,?_⟩
  have hm : 0 < b/8 := by positivity
  have hpos := (positive_weight hs hA hm).mpr (lt_of_lt_of_le (by positivity) he)
  obtain ⟨ξ,hgap,hξ⟩ := together hs hA hm hng hpos
  obtain ⟨T,hT,hos⟩ := hseq ξ
  have hx := (hallA A hA).1 ξ
  exact ⟨ξ,T,hT,hos,hξ,moving hx.1 hx.2.1,hgap⟩

#print axioms su2_floor
end
end Phase
