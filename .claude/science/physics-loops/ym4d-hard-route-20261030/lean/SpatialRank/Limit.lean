import Slow

/-! Calibrated limits of the SU(2) Wilson energy.
The upper bound q < 1 needed for a positive mass remains open. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

def Result (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∃ q, Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔ q < 1) ∧
        (∀ r : ℝ, 0 < r → r < q → Many A (values L M g₀ K v) r) ∧
        (∃ r : ℝ, 0 < r ∧ r < 1 ∧ Many A (values L M g₀ K v) r)

theorem su2 : FixedObservableLimit Result := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  have hcopy := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A₀,_,_,hA₀,_⟩ := hcopy
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,⟨A₀,hA₀⟩,fun A ha => ?_⟩
  have hZ := (hallA A ha).1
  obtain ⟨q,hq⟩ := Phase.optimum ha (fun x => (hZ x).1) (Z := Z) (fun x => (hZ x).2.1)
  have hm (r : ℝ) (hr : 0 < r) (hu : r < q) : Many A (values L M g₀ K v) r := by
    obtain ⟨W,b,hb,hW⟩ := Phase.below hs ha hq hr hu
    exact many hw hs ha hr W hb hW
  exact ⟨q,hq,Phase.positive_iff hs ha hq,hm,
    q/2,half_pos hq.1,(half_lt_self hq.1).trans_le hq.2.1,hm _ (half_pos hq.1) (half_lt_self hq.1)⟩

#print axioms su2
end
end SpatialRank
