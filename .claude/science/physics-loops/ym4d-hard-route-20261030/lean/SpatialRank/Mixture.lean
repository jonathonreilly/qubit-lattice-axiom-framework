import Bounds

/-! The off-diagonal bound survives integration over phases.
There is no assertion of decay for the unfiltered mixture. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {C : SystemsWithFiveBounds.LimitConstants} {A : DecompositionData}
    {σ : TupleFunctional} {ι : Type} [Fintype ι] {s : ι → Site} {D R B r ε δ : ℝ}
    {Z : PositiveSpan}

theorem mean_defect (ha : A.IsCanonical σ) (r : ℝ) (Z : PositiveSpan) (k : ℕ) :
    ∫ x, Phase.defect (A.comp x) r Z k ∂A.law = Phase.defect σ r Z k := by
  have := ha.compact
  have := ha.isProb
  have hi (i) : Integrable (fun x => obs (A.comp x) Z i) A.law :=
    (average ha Z i).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  simp only [Phase.defect]
  rw [integral_sub (hi _) ((hi _).const_mul _),integral_const_mul,(average ha Z k).2,
    (average ha Z (k+1)).2]

theorem mixed_diagonal (ha : A.IsCanonical σ) (hs : ∀ x, HasUniqueVacuum (A.comp x))
    (r : ℝ) (Z : PositiveSpan) (a : Point) (k : ℕ) :
    σ.spanExtension (sense r (translateTest a Z) (translateTest a Z) k) =
      (Phase.defect σ r Z k : ℂ) := by
  rw [← (barycenter ha _).2,← mean_defect ha,← integral_complex_ofReal]
  apply integral_congr_ae
  filter_upwards with x
  obtain ⟨_,hr,_⟩ := hs x
  exact diagonal hr r Z a k

theorem mixture_bound (hi : Function.Injective s) (hb : Size C r Z R B)
    (hd : 0 < D) (hR : R ≤ D)
    (hD : (B * (D^2)⁻¹)^2 * cost < ε * δ^2)
    (ha : A.IsCanonical σ) (hs : ∀ x, HasUniqueVacuum (A.comp x))
    (hc : ∀ x, SystemsWithFiveBounds.InverseSquareClustering C (A.comp x)) (k : ℕ) :
    total (err (matrixAt r (array s D Z) k σ.spanExtension) (Phase.defect σ r Z k)) ≤
      ε * Fintype.card ι * δ^2 := by
  have := ha.isProb
  apply grid_total hi (fun i => mixed_diagonal ha hs r Z _ k) _ hD
  intro i j hij
  obtain ⟨hl,he⟩ := apart (hi.ne hij) hd
  unfold matrixAt
  rw [← (barycenter ha _).2, mul_assoc B,← he]
  have h : ∀ᵐ x ∂A.law,
      ‖(A.comp x).spanExtension (sense r (array s D Z i) (array s D Z j) k)‖ ≤
        B * (‖place D (s j) - place D (s i)‖^2)⁻¹ := by
    filter_upwards with x
    obtain ⟨p,hr,_⟩ := hs x
    exact hb _ p hr (hc x) _ _ (hd.trans_le hl) (hR.trans hl) k
  simpa using norm_integral_le_of_norm_le_const h

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

def reading (f : PositiveSpan → ℕ → ℝ) (r : ℝ) (Z : PositiveSpan) (k : ℕ) :=
  diff (f Z) (k+1) - r * diff (f Z) k

theorem all_coefficients (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (X : ι → PositiveSpan) (r : ℝ) (k : ℕ) (hd : 0 < δ) :
    ∀ᶠ j in atTop, ∀ z : Vec ι, ‖z‖ = 1 →
      |reading (values L M g₀ K v j) r (mix X z) k -
        Phase.defect (centredOf S) r (mix X z) k| < δ := by
  have h := uniform_quad (a := fun j => matrixAt r X k (torus L M g₀ K v j))
    (b := matrixAt r X k (centredOf S).spanExtension) (fun i j => torus_limit hw _) hd
  filter_upwards [h] with j hj
  intro z hz
  rw [reading,finite,continuum]
  exact hj z hz

#print axioms mean_defect
#print axioms mixed_diagonal
#print axioms mixture_bound
#print axioms all_coefficients
end
end SpatialRank
