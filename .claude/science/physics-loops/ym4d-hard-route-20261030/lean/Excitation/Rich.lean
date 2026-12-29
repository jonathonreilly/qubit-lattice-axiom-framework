import Passage

open Set
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem

namespace Excitation

/-- Data on the actual cumulants and all their canonical decompositions.
The exceptional set in the dyadic asymptotic may depend on the test. -/
def Rich (S : CumulantFamily) : Prop :=
  TotalDensities.ShortDistanceAsymptotics S ∧
  (∀ hp : IsPosSemidef (reflectionForm (centredOf S)),
    2 ≤ Module.rank ℂ (PhysicalSpace (centredOf S) hp)) ∧
  ∃ C : SystemsWithFiveBounds.LimitConstants, C.Valid ∧
    ∀ θ ∈ Ioc (0:ℝ) 1, ∃ (d : ℝ) (η : ℝ → ℝ), 0 < d ∧
      (∀ s ∈ Ioc (0:ℝ) d, η s ∈ Icc 0 (1/3)) ∧
      SystemsWithFiveBounds.LimitConditions 1 θ d η C S ∧
      ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
        ∀ ξ, SystemsWithFiveBounds.ComponentProperties 1 θ d η C (A.comp ξ)

theorem rich {S : CumulantFamily} (h : AtPassage S) : Rich S := by
  obtain ⟨p,Bs,c₅,lam,CT,g,Nw,Q,hc,hS⟩ := h
  obtain ⟨_,_,C,hC,_,_,_,hv,hs⟩ := hc.constants
  have hh : ∀ θ ∈ Ioc (0:ℝ) 1, ∃ (d : ℝ) (η : ℝ → ℝ), 0 < d ∧
      (∀ s ∈ Ioc (0:ℝ) d, η s ∈ Icc 0 (1/3)) ∧
      SystemsWithFiveBounds.LimitConditions 1 θ d η C S ∧
      ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
        ∀ ξ, SystemsWithFiveBounds.ComponentProperties 1 θ d η C (A.comp ξ) := by
    intro θ hθ
    obtain ⟨d,η,_,_,_,_,hsh⟩ := (hs θ hθ).2 _ Assembled.exists_room_function_of_apex
    have ha := hsh.ergodic Q S hS
    exact ⟨d,η,hsh.twoPointLaw.cutoff_mem.1,hsh.twoPointLaw.sharp_on_tori.ηBar_mem,
      ha.limit.conditions,ha.components⟩
  obtain ⟨_,_,_,_,hl,_⟩ := hh 1 ⟨zero_lt_one,le_rfl⟩
  exact ⟨(hv Q S hS).2,hl.two_le_rank,C,hC,hh⟩

#print axioms rich
end Excitation
