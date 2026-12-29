import QuarticTest

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    {A : DecompositionData}

theorem quartic_baseline (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement) {B : ℝ} (hb : 0 < B) :
    QuarticTest L M g₀ K v P B 0 := by
  apply (quartic_fixed hw h ha P hb).mpr
  intro Z hz
  rw [add_zero]
  exact bounded_floor h ha Z hb.le hz.le

/-- A fixed witness polynomial fails strictly at every sufficiently
late cutoff, for each proposed improvement of the constant. -/
theorem obstruction (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) (P : Placement)
    (hf : ¬ ∃ m > 0, 0 < A.law.real (gapEvent A m))
    {B δ : ℝ} (hb : 0 < B) (hd : 0 < δ) :
    ∃ Z k, ∃ ε : ℝ, 0 < ε ∧ ∀ᶠ j in atTop,
      let σ := torus L M g₀ K v j; quarticForm B δ (σ (pair Z 0 - pair Z 1)).re (σ (stencil Z 1)).re
        (σ (pair (place P (stencil Z 0)) k)).re < -ε := by
  have hn : ¬ QuarticTest L M g₀ K v P B δ :=
    fun ht => hf ((quartic_iff hw h ha P).mp ⟨B,hb,δ,hd,ht⟩)
  unfold QuarticTest quarticAt at hn
  simp only [not_forall,not_frequently,not_le] at hn
  obtain ⟨Z,k,ε,he,hf'⟩ := hn
  exact ⟨Z,k,ε,he,hf'⟩

#print axioms quartic_baseline
#print axioms obstruction
end
end Phase
