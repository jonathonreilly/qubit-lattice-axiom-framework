import Final

/-! Return to the first differences of the actual torus moments. -/

open Filter
open scoped Topology NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation

def PositiveDrop (C : ℕ → PositiveSpan → ℕ → ℝ) (Z : PositiveSpan) : Prop :=
  ∀ k, ∃ d : ℝ, 0 < d ∧
    Tendsto (fun j => C j Z k - C j Z (k+1)) atTop (𝓝 d)

theorem first_drop {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hs : Rich S)
    {Z : PositiveSpan} (hz : ∀ k, 0 < obs (centredOf S) Z k) :
    PositiveDrop (values L M g₀ K v) Z := by
  obtain ⟨_,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,hl,_⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  obtain ⟨hp,hr,_⟩ := hl.reconstruction.2.2
  let T := timeShift (centredOf S) hp
  let Ω := vacuum (centredOf S) hp
  let x := TorusRedraw.Transfer.center Ω (posClass (centredOf S) hp Z)
  let a := orbit T x
  have h (k) : Tendsto (fun j => values L M g₀ K v j Z k) atTop (𝓝 (a k)) :=
    values_limit hw hr Z k
  intro k
  refine ⟨a k - a (k+1),?_,(h k).sub (h (k+1))⟩
  have he : obs (centredOf S) Z k = diff a k :=
    tendsto_nhds_unique (readout_limit hw Z k)
      (((h k).sub ((h (k+1)).const_mul 2)).add (h (k+2)))
  have hle : a (k+2) ≤ a (k+1) := by
    dsimp only [a,orbit,T]
    rw [advance (dynamics hr) x (k+1)]
    exact pow_le_pow_left₀ (norm_nonneg _) ((dynamics hr).contraction 1 _) 2
  have hd := hz k
  rw [he,diff] at hd
  linarith

#print axioms first_drop
end Excitation
