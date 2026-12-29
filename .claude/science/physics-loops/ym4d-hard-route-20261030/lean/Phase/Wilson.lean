import Reflected

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- The bound b is common to all tests. The sufficiently late
cutoff can depend on the test, the age and the tolerance. -/
def WilsonBound (L M : ℕ) (g₀ : ℝ) (K v : ℕ → ℕ+) (P : Placement) (m b : ℝ) : Prop :=
  ∀ Z k, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop,
    b - ε ≤ (torus L M g₀ K v j (checkWord P m Z k)).re

theorem limit_lower {a : ℕ → ℝ} {b c : ℝ} (ht : Tendsto a atTop (𝓝 c)) :
    (∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, b - ε ≤ a j) ↔ b ≤ c := by
  constructor
  · intro h
    apply le_of_forall_pos_le_add
    intro ε hε
    apply sub_le_iff_le_add.mp
    exact le_of_tendsto_of_tendsto_of_frequently tendsto_const_nhds ht (h ε hε)
  · intro h ε hε
    have hb : b - ε < c := (sub_lt_self b hε).trans_le h
    exact (ht.eventually_const_le hb).frequently

theorem wilson_bound {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) {A : DecompositionData} (ha : A.IsCanonical (centredOf S))
    (P : Placement) {m b : ℝ} (hm : 0 < m) :
    WilsonBound L M g₀ K v P m b ↔ b ≤ A.law.real (gapEvent A m) := by
  rw [← checkWord_bound h ha P hm]
  unfold WilsonBound
  refine forall_congr' fun Z => forall_congr' fun k => ?_
  exact limit_lower ((Complex.continuous_re.tendsto _).comp
    (torus_limit hw (checkWord P m Z k)))

def WithWilsonBound (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (A : DecompositionData) (D : SystemsWithFiveBounds.LimitConstants),
      A.IsCanonical (centredOf S) ∧ D.Valid ∧
      ∀ P : Placement, ∀ m : ℝ, 0 < m →
        (∀ B : DecompositionData, B.IsCanonical (centredOf S) →
          ∀ b : ℝ, WilsonBound L M g₀ K v P m b ↔ b ≤ B.law.real (gapEvent B m)) ∧
        ((∃ b > 0, WilsonBound L M g₀ K v P m b) →
          ∃ (ξ : A.space) (T : ConfigSpace.FlatSequence),
            SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
            SystemsWithFiveBounds.OSAxioms D T ∧
            ModelSeams.IsNonGaussianOnSmoothQuadruple (A.comp ξ) ∧
            Moving (A.comp ξ) ∧ HasMassGap (A.comp ξ) m)

theorem su2_wilson : FixedObservableLimit WithWilsonBound := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  have hw₁ := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,hng⟩ := hw₁
  refine ⟨A,D,hA,hD,fun P m hm => ⟨fun B hB _ => wilson_bound hw hs hB P hm,?_⟩⟩
  rintro ⟨b,hb,hbound⟩
  have he := (wilson_bound hw hs hA P hm).mp hbound
  have hpos := (positive_weight hs hA hm).mpr (hb.trans_le he)
  obtain ⟨ξ,hgap,hξ⟩ := together hs hA hm hng hpos
  obtain ⟨T,hT,hos⟩ := hseq ξ
  have hx := (hallA A hA).1 ξ
  exact ⟨ξ,T,hT,hos,hξ,moving hx.1 hx.2.1,hgap⟩

#print axioms limit_lower
#print axioms wilson_bound
#print axioms su2_wilson
end
end Phase
