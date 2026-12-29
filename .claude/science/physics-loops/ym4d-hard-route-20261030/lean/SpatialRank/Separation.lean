import Products
import Moments

/-! No gapless premise is needed. An arbitrary early factor and a
fixed larger late factor can be observed on one finite test. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    {A : DecompositionData} {S : CumulantFamily}

theorem separate_rates (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    {q r a : ℝ} (hq : Phase.Best A q) (hr : 0 < r) (hu : r < q) (ha₀ : 0 < a) (H : ℕ) :
    Signal A (values L M g₀ K v) a r H := by
  obtain ⟨Y,hy⟩ := arbitrary hs ha ha₀ H
  obtain ⟨W,k,hk,he,hl⟩ := switch hs ha hq hr hu Y H hy
  obtain ⟨l,h_l⟩ := eventually_atTop.mp (later_all hs ha hr (X := W) (fun x => ⟨k,hl x⟩))
  refine ⟨W,max k l,hk.trans_le (le_max_left _ _),he,eventually_all.mpr (fun i => ?_),
    fun t ht => ?_⟩
  · have h := torus_sign hw ha (Z := W) (r := a) (a := -1) (t := i.val+1)
      (fun x => by rw [neg_one_mul,neg_pos]; exact he i x)
    simpa using h
  · have hh := h_l t (le_of_max_le_right ht)
    refine ⟨hh,?_⟩
    have h := torus_sign hw ha (Z := W) (r := r) (a := 1) (t := t)
      (fun x => by rw [one_mul]; exact hh x)
    simpa using h

def SeparationResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∃ q : ℝ, Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔ q < 1) ∧
        (∀ r : ℝ, 0 < r → r < q → ∀ a : ℝ, 0 < a →
          ∀ H, Signal A (values L M g₀ K v) a r H) ∧
        (∃ r : ℝ, 0 < r ∧ r < 1 ∧ ∀ a : ℝ, 0 < a → a < r →
          ∀ H, Signal A (values L M g₀ K v) a r H)

theorem su2_separation : FixedObservableLimit SeparationResult := by
  obtain ⟨L₀,h⟩ := su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,fun A ha => ?_⟩
  obtain ⟨q,hq,hiff,_⟩ := hx A ha
  have hv (r : ℝ) (hr : 0 < r) (hu : r < q) (a : ℝ) (ha₀ : 0 < a) :=
    separate_rates hw hs ha hq hr hu ha₀
  exact ⟨q,hq,hiff,hv,q/2,half_pos hq.1,(half_lt_self hq.1).trans_le hq.2.1,
    fun a ha₀ _ => hv _ (half_pos hq.1) (half_lt_self hq.1) a ha₀⟩

#print axioms separate_rates
#print axioms su2_separation
end
end SpatialRank
