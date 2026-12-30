import Window

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {r b q : ℝ}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

/-- Phase and Wilson inequalities for the same array, simultaneously
on its entire coefficient sphere. The finite cutoff can depend on t. -/
def Full {I : Type} [Fintype I] (A : DecompositionData)
    (F : ℕ → PositiveSpan → ℕ → ℝ) (r c : ℝ) (k : ℕ) (Y : I → PositiveSpan) :=
  ∀ t : ℕ,
    (∀ x, ∀ z : Vec I, ‖z‖ = 1 → c * r^t < Phase.defect (A.comp x) r (mix Y z) (k+t)) ∧
    ∀ᶠ j in atTop, ∀ z : Vec I, ‖z‖ = 1 → c * r^t < reading (F j) r (mix Y z) (k+t)

theorem transfer (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    {I : Type} [Fintype I] {Y : I → PositiveSpan} {k : ℕ} (hr : 0 < r) (hb : 0 < b)
    (h : ∀ x, ∀ z : Vec I, ‖z‖ = 1 → b < Phase.defect (A.comp x) r (mix Y z) k) :
    Full A (values L M g₀ K v) r (b/2) k Y := by
  have := ha.compact
  have := ha.isProb
  intro t
  have hh (x) (z : Vec I) (hz : ‖z‖ = 1) :=
    persist (Excitation.unique hs A ha x) hr (h x z hz).le t
  constructor
  · exact fun x z hz => (mul_lt_mul_of_pos_right (half_lt_self hb) (pow_pos hr t)).trans_le
      (hh x z hz)
  filter_upwards [all_coefficients hw Y r (k+t) (show 0 < b/2 * r^t by positivity)] with j hj
  intro z hz
  have hi := (Phase.continuous_defect ha r (mix Y z) (k+t)).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _) (μ := A.law)
  have hl : b * r^t ≤ Phase.defect (centredOf S) r (mix Y z) (k+t) := by
    rw [← mean_defect ha]
    simpa using integral_mono (integrable_const (μ := A.law) (b * r^t)) hi (fun x => hh x z hz)
  linarith only [hl,(abs_lt.mp (hj z hz)).1]

def Arrays (A : DecompositionData) (F : ℕ → PositiveSpan → ℕ → ℝ) (r : ℝ) :=
  ∃ X k, ∃ c > 0, ∀ᶠ D : ℝ in atTop, ∀ (I : Type) [Fintype I] (s : I → Site),
    Function.Injective s → ∀ᶠ n in atTop,
      Full A F r c k (products (array s D (moved X)) n)

theorem paired (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Phase.Best A q)
    (hr : 0 < r) (hu : r < q) : Arrays A (values L M g₀ K v) (r^2) := by
  obtain ⟨X,δ,hd,h⟩ := Phase.below hs ha hq hr hu
  obtain ⟨k,b,hb,hh⟩ := uniform_age hs ha X hr (fun x => hd.trans_le (h x))
  have h1 : r^2 ≤ 1 := pow_le_one₀ hr.le (hu.le.trans hq.2.1)
  refine ⟨X,k,b/2/2,by positivity,?_⟩
  filter_upwards [at_age hs ha (sq_nonneg _) h1 hb hh] with D hD
  intro I inst s hi
  filter_upwards [hD I s hi] with n hn
  exact transfer hw hs ha (sq_pos_of_pos hr) (half_pos hb) hn

def Result (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∃ q, Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔ q < 1) ∧
        (∀ r : ℝ, 0 < r → r < q → Arrays A (values L M g₀ K v) (r^2)) ∧
        (∃ r : ℝ, 0 < r ∧ r < 1 ∧ Arrays A (values L M g₀ K v) r)

theorem su2 : FixedObservableLimit Result := by
  obtain ⟨L₀,h⟩ := SpatialRank.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,fun A ha => ?_⟩
  obtain ⟨q,hq,hgap,_⟩ := hx A ha
  have h0 := half_pos hq.1
  have h1 := half_lt_self hq.1
  exact ⟨q,hq,hgap,fun _ => paired hw hs ha hq,_,sq_pos_of_pos h0,
    pow_lt_one₀ h0.le (h1.trans_le hq.2.1) (by decide),paired hw hs ha hq h0 h1⟩

#print axioms transfer
#print axioms paired
#print axioms su2
end
end Paired
