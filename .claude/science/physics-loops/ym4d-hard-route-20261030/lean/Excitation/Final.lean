import Motion
import Cross
import Unique
import Four
import Finite

/-! Calibrated SU(2) plaquette-energy observables. The rate test below
is an equivalence. Its positive-rate premise remains open. -/

open Filter MeasureTheory
open scoped Topology
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem
open GapChain TorusRedraw.Fixed

namespace Excitation

def Result (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Rich S ∧ Signal (values L M g₀ K v) (centredOf S) ∧
    (∀ V : Submodule ℂ PositiveSpan, Module.Finite ℂ V → Restricted (values L M g₀ K v) V) ∧
    ∃ Z : PositiveSpan,
      (∀ k, Tendsto (fun j => diff (values L M g₀ K v j Z) k)
        atTop (𝓝 (obs (centredOf S) Z k))) ∧
      (∀ k, 0 < obs (centredOf S) Z k ∧
        obs (centredOf S) Z (k+1) < obs (centredOf S) Z k) ∧
      (0 < Real.log (obs (centredOf S) Z 0 / obs (centredOf S) Z 1) / 2) ∧
      ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
        (∀ ξ, HasUniqueVacuum (A.comp ξ) ∧ Excites (A.comp ξ) Z ∧
          ∀ k, 0 < obs (A.comp ξ) Z k ∧ obs (A.comp ξ) Z (k+1) < obs (A.comp ξ) Z k) ∧
        (∀ m : ℝ, (∀ ξ, HasMassGap (A.comp ξ) m) →
          m ≤ Real.log (obs (centredOf S) Z 0 / obs (centredOf S) Z 1) / 2) ∧
        (∀ m : ℝ, 0 < m →
          (Test (values L M g₀ K v) m ↔ ∀ ξ, HasMassGap (A.comp ξ) m) ∧
          (FourTimes (values L M g₀ K v) m ↔ ∀ ξ, HasMassGap (A.comp ξ) m))

theorem su2 : FixedObservableLimit Result := by
  obtain ⟨L₀,h⟩ := select
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hp⟩ := hlim g₀ hg
  have hs := rich hp
  obtain ⟨C,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,hl,_⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  obtain ⟨_,hr,_⟩ := hl.reconstruction.2.2
  obtain ⟨Z,hZ⟩ := common_test hs
  have hsimple := unique hs
  have hcopy := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A₀,_,_,hA₀,_⟩ := hcopy
  have s₀ := hsimple A₀ hA₀
  have e₀ := hZ A₀ hA₀
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,signal hw hs hr,(fun V _ => restricted hw hr V),
    Z,readout_limit hw Z,
    mean_motion hA₀ s₀ e₀,(ceiling hA₀ s₀ e₀).1,fun A hA => ?_⟩
  have s := hsimple A hA
  have e := hZ A hA
  exact ⟨fun ξ => ⟨s ξ,e ξ,motion (s ξ) (e ξ)⟩,(ceiling hA s e).2,
    fun m hm => ⟨(test_iff hw m).trans (all_iff hA s hm),four_iff hw hr hA s hm⟩⟩

#print axioms su2
end Excitation
