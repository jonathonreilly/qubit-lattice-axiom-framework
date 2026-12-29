import FiniteBand

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- A strict improvement in a bounded range of finite first differences
would give a gap with a simultaneous connected four-point signal. -/
def WithBand (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (A : DecompositionData) (D : SystemsWithFiveBounds.LimitConstants),
      A.IsCanonical (centredOf S) ∧ D.Valid ∧
      (∀ Z, 2 ≤ (firstCost (centredOf S) Z + 2) * loss (centredOf S) Z) ∧
      ∀ P : Placement,
        ((∃ s η, 0 < s ∧ s < 1/2 ∧ 0 < η ∧ η ≤ 1 ∧ FiniteBand L M g₀ K v P s η) ↔
          ∃ m > 0, 0 < A.law.real (gapEvent A m)) ∧
        ∀ s η, 0 < s → s < 1/2 → 0 < η → η ≤ 1 → FiniteBand L M g₀ K v P s η →
          s*η/4 ≤ A.law.real (gapEvent A (s^3*η/128)) ∧
          ∃ (ξ : A.space) (T : ConfigSpace.FlatSequence),
            SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
            SystemsWithFiveBounds.OSAxioms D T ∧
            ModelSeams.IsNonGaussianOnSmoothQuadruple (A.comp ξ) ∧
            Moving (A.comp ξ) ∧ HasMassGap (A.comp ξ) (s^3*η/128)

theorem su2_band : FixedObservableLimit WithBand := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  have hw₁ := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,hng⟩ := hw₁
  refine ⟨A,D,hA,hD,baseline hs hA,fun P => ⟨finite_band_iff hw hs hA P,?_⟩⟩
  intro s η hs₀ hs₁ he hu hf
  have hp := band_weight hs hA hs₀ hs₁ he hu (finite_band hw hs hA P hf)
  refine ⟨hp,?_⟩
  have hm : 0 < s^3*η/128 := by positivity
  have hpos := (positive_weight hs hA hm).mpr (lt_of_lt_of_le (by positivity) hp)
  obtain ⟨ξ,hgap,hξ⟩ := together hs hA hm hng hpos
  obtain ⟨T,hT,hos⟩ := hseq ξ
  have hx := (hallA A hA).1 ξ
  exact ⟨ξ,T,hT,hos,hξ,moving hx.1 hx.2.1,hgap⟩

#print axioms su2_band
end
end Phase
