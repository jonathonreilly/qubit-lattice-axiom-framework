import Differences

/-! Integrated inequalities keep the subspace for the whole experiment. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily} {ι : Type} [Fintype ι]
    (s : ι → Site) (D : ℝ) (N : ℕ) (Z : PositiveSpan) (z : Vec ι)

theorem mean_estimates {σ : TupleFunctional} (ha : A.IsCanonical σ)
    (h : ∀ x, Estimates (expense N) (energy s D N Z z (A.comp x))) :
    Estimates (expense N) (energy s D N Z z σ) := by
  have := ha.compact
  have := ha.isProb
  let e n t x := energy s D N Z z (A.comp x) n t
  have hi (n t) : Integrable (e n t) A.law :=
    (average ha (test s D N Z z n) (t+1)).1.integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have he (n t) : energy s D N Z z σ n t = ∫ x, e n t x ∂A.law :=
    (average ha _ _).2.symm
  constructor
  · intro n t
    rw [he]
    exact integral_nonneg fun x => (h x).pos n t
  · intro n t
    rw [he,he]
    exact integral_mono (hi _ _) (hi _ _) fun x => (h x).falls n t
  · intro n
    rw [he,he,he,← integral_const_mul,← integral_add (hi _ _) (hi _ _)]
    exact integral_mono ((hi _ _).const_mul _) ((hi _ _).add (hi _ _)) fun x => (h x).convex n
  · intro n t
    rw [he,he,he,← integral_sub (hi _ _) (hi _ _),← integral_const_mul]
    exact integral_mono (hi _ _) (((hi _ _).sub (hi _ _)).const_mul _) fun x => (h x).loss n t

theorem laws (hs : Rich S) (ha : A.IsCanonical (centredOf S)) :
    (∀ x, Estimates (expense N) (energy s D N Z z (A.comp x))) ∧
    Estimates (expense N) (energy s D N Z z (centredOf S)) := by
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,h⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  have hall (x) : Estimates (expense N) (energy s D N Z z (A.comp x)) := by
    have hx := h A ha x
    obtain ⟨p,hr,_⟩ := hx.reconstruction.conditions.2.2
    exact phase_estimates s D N Z z hr (Momentum.cone hr (hx.reconstruction.energyBound p 0))
  exact ⟨hall,mean_estimates s D N Z z ha hall⟩

#print axioms mean_estimates
#print axioms laws
end
end SpatialRank
