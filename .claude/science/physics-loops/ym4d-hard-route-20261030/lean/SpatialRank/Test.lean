import Criterion

/-! The open sufficient condition involves finite Wilson readings only.
The proved upper bound uses the preceding order for normalization. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

def lag (F : ℕ → PositiveSpan → ℕ → ℝ) (N : ℕ) (X : PositiveSpan) (m j : ℕ) :=
  diff (F j (iter N X m))

def Original (F : ℕ → PositiveSpan → ℕ → ℝ) :=
  ∀ N X m t, ∀ ε : ℝ, 0 < ε → ∀ᶠ j in atTop,
    massSum N (lag F N X (m+1) j) t < expense N * lag F N X m j t + ε

def WilsonTest (F : ℕ → PositiveSpan → ℕ → ℝ) (N : ℕ) (δ : ℝ) :=
  ∀ X, ∃ m : ℕ, ∃ᶠ t in atTop, ∃ᶠ j in atTop,
    let f := lag F N X m j
    let g := lag F N X (m+1) j
    0 < g t → g t < δ * f t → massSum N g t ≤ expense N * g t

variable {S : CumulantFamily} {A : DecompositionData} {q r δ : ℝ} {N : ℕ}
    {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem original (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hs : Rich S)
    (ha : A.IsCanonical (centredOf S)) : Original (values L M g₀ K v) := by
  intro n X m t ε he
  have hl := unnormalized (mean_probe n X ha (fun x => component hs ha x n X)) m t
  have ht := (tendsto_finsetSum (Finset.range (period n)) (fun i _ =>
    readout_limit hw (iter n X (m+1)) (t+i))).sub
    ((readout_limit hw (iter n X m) t).const_mul (expense n))
  filter_upwards [ht.eventually_lt_const ((sub_nonpos.mpr hl).trans_lt he)] with j hj
  exact sub_lt_iff_lt_add'.mp hj

theorem excludes {F : ℕ → PositiveSpan → ℕ → ℝ} (h : WilsonTest F N δ) :
    ¬ Failure A F N δ := by
  rintro ⟨X,hX⟩
  obtain ⟨m,hm⟩ := h X
  obtain ⟨t,ht,_,ht'⟩ := (hm.and_eventually (hX m)).exists
  obtain ⟨j,hj,hj'⟩ := (ht.and_eventually ht').exists
  exact hj'.2.2.not_ge (hj hj'.1 hj'.2.1)

theorem from_wilson (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Phase.Best A q)
    (hn : 0 < N) (h : WilsonTest (values L M g₀ K v) N δ)
    (hr : 0 < r) (hu : r < 1) (hd : expense N * (1-r) ≤ δ) (hv : 1/2 < r^(period N)) :
    ∃ x, HasMassGap (A.comp x) (-Real.log r / 2) := by
  have hl : q ≤ r := le_of_not_gt fun he =>
    excludes h (failure hw hs ha hq hn hr he hd hv)
  have hm := half_pos (neg_pos.mpr (Real.log_neg hr hu))
  rw [← Phase.trial_iff hs ha hm,Phase.best_rates hs ha hq hm]
  rwa [sq,← Real.exp_add,show -(-Real.log r / 2) + -(-Real.log r / 2) = Real.log r by ring,
    Real.exp_log hr]

def TestResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    Original (values L M g₀ K v) ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∀ N : ℕ, 0 < N → ∀ δ : ℝ, 0 < δ → WilsonTest (values L M g₀ K v) N δ →
        (∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ∧
        ∀ r : ℝ, 0 < r → r < 1 → expense N * (1-r) ≤ δ → 1/2 < r^(period N) →
          ∃ x, HasMassGap (A.comp x) (-Real.log r / 2)

theorem su2_test : FixedObservableLimit TestResult := by
  obtain ⟨L₀,h⟩ := su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,⟨B,hB⟩,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,original hw hs hB,⟨B,hB⟩,fun A ha N hn d hd ht => ?_⟩
  obtain ⟨q,hq,_⟩ := hx A ha
  exact ⟨(alternative hw hs ha hq).mpr ⟨N,hn,d,hd,excludes ht⟩,
    fun _ => from_wilson hw hs ha hq hn ht⟩

#print axioms original
#print axioms excludes
#print axioms from_wilson
#print axioms su2_test
end
end SpatialRank
