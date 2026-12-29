import Alternative

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- The assertion for δ = 0 has no additional hypothesis.
Strictness at any one normalization would yield a massive phase. -/
def WithQuartic (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (A : DecompositionData) (D : SystemsWithFiveBounds.LimitConstants),
      A.IsCanonical (centredOf S) ∧ D.Valid ∧
      ∀ P : Placement,
        (∀ B > 0, QuarticTest L M g₀ K v P B 0) ∧
        ((∃ B > 0, ∃ δ > 0, QuarticTest L M g₀ K v P B δ) ↔
          ∃ m > 0, 0 < A.law.real (gapEvent A m)) ∧
        ∀ B > 0, ∀ δ > 0, QuarticTest L M g₀ K v P B δ →
          0 < guaranteedRate B δ ∧ 0 < lowerMargin B δ/2 ∧
          lowerMargin B δ/2 ≤ A.law.real (gapEvent A (guaranteedRate B δ)) ∧
          ∃ (ξ : A.space) (T : ConfigSpace.FlatSequence),
            SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
            SystemsWithFiveBounds.OSAxioms D T ∧
            ModelSeams.IsNonGaussianOnSmoothQuadruple (A.comp ξ) ∧
            Moving (A.comp ξ) ∧ HasMassGap (A.comp ξ) (guaranteedRate B δ)

theorem su2_quartic : FixedObservableLimit WithQuartic := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  have hw₁ := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,hng⟩ := hw₁
  refine ⟨A,D,hA,hD,fun P => ⟨fun _ => quartic_baseline hw hs hA P,quartic_iff hw hs hA P,?_⟩⟩
  intro B hb d hd hf
  obtain ⟨hm,hw',hp⟩ := fixed_weight hs hA hb hd ((quartic_fixed hw hs hA P hb).mp hf)
  refine ⟨hm,hw',hp,?_⟩
  have hpos := (positive_weight hs hA hm).mpr (hw'.trans_le hp)
  obtain ⟨ξ,hgap,hξ⟩ := together hs hA hm hng hpos
  obtain ⟨T,hT,hos⟩ := hseq ξ
  have hx := (hallA A hA).1 ξ
  exact ⟨ξ,T,hT,hos,hξ,moving hx.1 hx.2.1,hgap⟩

#print axioms su2_quartic
end
end Phase
