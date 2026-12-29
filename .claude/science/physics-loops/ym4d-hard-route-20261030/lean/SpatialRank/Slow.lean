import Arrays
import Uniform

/-! One subspace for all ages. For a mixed law the same subspace
works at sufficiently late cutoffs for each fixed age. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {A : DecompositionData} {σ : TupleFunctional} {r ε δ : ℝ}

theorem mean_persistent (ha : A.IsCanonical σ) (hs : ∀ x, HasUniqueVacuum (A.comp x))
    (Z : PositiveSpan) (hr : 0 < r) (k : ℕ) :
    Phase.defect σ r Z 0 * r^k ≤ Phase.defect σ r Z k := by
  have := ha.compact
  have := ha.isProb
  have hi (i) : Integrable (fun x => Phase.defect (A.comp x) r Z i) A.law :=
    (Phase.continuous_defect ha r Z i).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  rw [← mean_defect ha,← mean_defect ha r Z k,← integral_mul_const]
  exact integral_mono ((hi 0).mul_const _) (hi k) (fun x => Phase.persistent (hs x) hr le_rfl k)

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    {ι : Type} [Fintype ι]

def PhaseSpace (σ : TupleFunctional) (X : ι → PositiveSpan) (r ε c : ℝ) :=
  ∃ V : Submodule ℂ (Vec ι), Large ε V ∧
    ∀ k, ∀ z ∈ V, ‖z‖ = 1 → c * r^k < Phase.defect σ r (mix X z) k

def Measured (F : ℕ → PositiveSpan → ℕ → ℝ) (X : ι → PositiveSpan) (r ε c : ℝ) :=
  ∃ V : Submodule ℂ (Vec ι), Large ε V ∧
    ∀ k : ℕ, ∀ᶠ j in atTop, ∀ z ∈ V, ‖z‖ = 1 → c * r^k < reading (F j) r (mix X z) k

theorem propagate (hs : HasUniqueVacuum σ) (hr : 0 < r) (hd : 0 < δ) {d : ℝ}
    (hl : δ ≤ d) (X : ι → PositiveSpan)
    (h : Typical ε (δ/2) d (fun z => Phase.defect σ r (mix X z) 0)) :
    PhaseSpace σ X r ε (δ/4) := by
  obtain ⟨V,hV,h⟩ := h
  refine ⟨V,hV,fun k z hz hu => ?_⟩
  have h0 : δ/4 < Phase.defect σ r (mix X z) 0 := by
    linarith only [hl,hd,(abs_lt.mp (h z hz hu)).1]
  exact (mul_lt_mul_of_pos_right h0 (pow_pos hr k)).trans_le
    (Phase.persistent hs hr le_rfl k)

theorem propagate_mean (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (ha : A.IsCanonical (centredOf S)) (hs : ∀ x, HasUniqueVacuum (A.comp x))
    (hr : 0 < r) (hd : 0 < δ) {d : ℝ} (hl : δ ≤ d) (X : ι → PositiveSpan)
    (h : Typical ε (δ/2) d (fun z => Phase.defect (centredOf S) r (mix X z) 0)) :
    Measured (values L M g₀ K v) X r ε (δ/4) := by
  obtain ⟨V,hV,h⟩ := h
  refine ⟨V,hV,fun k => ?_⟩
  have hδ := mul_pos (show 0 < δ/4 by positivity) (pow_pos hr k)
  filter_upwards [all_coefficients hw X r k hδ] with j hj
  intro z hz hu
  have h0 : δ/2 < Phase.defect (centredOf S) r (mix X z) 0 := by
    linarith only [hl,(abs_lt.mp (h z hz hu)).1]
  have hh := (mul_lt_mul_of_pos_right h0 (pow_pos hr k)).trans_le
    (mean_persistent ha hs _ hr k)
  linarith only [hh,(abs_lt.mp (hj z hu)).1]

def Many (A : DecompositionData) (F : ℕ → PositiveSpan → ℕ → ℝ) (r : ℝ) :=
  ∃ Z : PositiveSpan, ∃ c : ℝ, 0 < c ∧ ∀ ε : ℝ, 0 < ε →
    ∀ᶠ D : ℝ in atTop, ∀ (ι : Type) [Fintype ι] (s : ι → Site), Function.Injective s →
      (∀ x, PhaseSpace (A.comp x) (array s D Z) r ε c) ∧
      Measured F (array s D Z) r ε c

theorem many (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hr : 0 < r) (Z : PositiveSpan)
    (hd : 0 < δ) (h : ∀ x, δ ≤ Phase.defect (A.comp x) r Z 0) :
    Many A (values L M g₀ K v) r := by
  have := ha.compact
  have := ha.isProb
  have hξ := Excitation.unique hs A ha
  have hm : δ ≤ Phase.defect (centredOf S) r Z 0 := by
    rw [← mean_defect ha]
    have hi : Integrable (fun x => Phase.defect (A.comp x) r Z 0) A.law :=
      (Phase.continuous_defect ha r Z 0).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
    simpa using integral_mono (integrable_const (μ := A.law) δ) hi h
  refine ⟨Z,δ/4,by positivity,fun ε he => ?_⟩
  filter_upwards [arrays hw hs ha Z r he (half_pos hd)] with D hD
  intro I inst s hi
  obtain ⟨hp,V,hV,hc,_⟩ := hD I s hi 0
  exact ⟨fun x => propagate (hξ x) hr hd (h x) _ (hp x),
    propagate_mean hw ha hξ hr hd hm _ ⟨V,hV,hc⟩⟩

#print axioms mean_persistent
#print axioms propagate
#print axioms propagate_mean
#print axioms many
end
end SpatialRank
