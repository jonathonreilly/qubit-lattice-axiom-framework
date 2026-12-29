import Narrow

/-! An exact alternative for a scalar component. The physical upper
bound on late readings in this range remains open. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {σ : TupleFunctional}
    {q r δ : ℝ} {N : ℕ} {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}

theorem fast_sum (hs : HasUniqueVacuum σ) (hf : Phase.Fast σ q)
    (hN : 1 ≤ expense N * (1-q)) (W : PositiveSpan) (t : ℕ) :
    massSum N (obs σ W) t ≤ expense N * obs σ W t := by
  have hc := (constants N).1
  have hp (i) : 0 ≤ obs σ W i := by
    obtain ⟨_,hr,_⟩ := id hs
    rw [readout hr,orbit]
    exact sq_nonneg _
  have hl (i) : obs σ W i ≤ expense N * (obs σ W i - obs σ W (i+1)) := by
    obtain ⟨Y,hy⟩ := Phase.age q i W
    have hb := hf Y
    rw [hy σ hs] at hb
    have he : obs σ W (i+1) ≤ q * obs σ W i := sub_nonpos.mp hb
    linarith only [mul_le_mul_of_nonneg_left he hc.le,mul_le_mul_of_nonneg_right hN (hp i)]
  calc
    _ ≤ ∑ i ∈ Finset.range (period N), expense N * (obs σ W (t+i) - obs σ W (t+(i+1))) :=
      Finset.sum_le_sum fun i _ => hl (t+i)
    _ ≤ _ := by
      rw [← Finset.mul_sum,Finset.sum_range_sub' (fun i => obs σ W (t+i)),Nat.add_zero]
      exact mul_le_mul_of_nonneg_left (sub_le_self _ (hp _)) hc.le

theorem avoid (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (hq : Phase.Best A q) (hu : q < 1) (F : ℕ → PositiveSpan → ℕ → ℝ) :
    ∃ N : ℕ, 0 < N ∧ ∀ δ : ℝ, ¬ Failure A F N δ := by
  obtain ⟨x,hx⟩ := hq.2.2.1
  obtain ⟨n,hn⟩ := exists_nat_gt (1/(1-q))
  have hp := sub_pos.mpr hu
  have hN : 1 ≤ expense (n+1) * (1-q) := by
    apply ((div_lt_iff₀ hp).mp hn).le.trans
    apply mul_le_mul_of_nonneg_right _ hp.le
    unfold expense Momentum.costAt
    push_cast
    linarith only [Nat.cast_nonneg (α := ℝ) n]
  refine ⟨n+1,Nat.succ_pos _,fun δ hf => ?_⟩
  obtain ⟨X,h⟩ := hf
  obtain ⟨t,h₁,_⟩ := (h 0).exists
  exact (h₁ x).2.2.not_ge (fast_sum (Excitation.unique hs A ha x) hx hN _ _)

theorem alternative (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hs : Rich S) (ha : A.IsCanonical (centredOf S)) (hq : Phase.Best A q) :
    (∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔
      ∃ N : ℕ, 0 < N ∧ ∃ δ : ℝ, 0 < δ ∧ ¬ Failure A (values L M g₀ K v) N δ := by
  rw [Phase.positive_iff hs ha hq]
  constructor
  · intro hu
    obtain ⟨N,hn,he⟩ := avoid hs ha hq hu (values L M g₀ K v)
    exact ⟨N,hn,1,zero_lt_one,he 1⟩
  · rintro ⟨N,hn,δ,hd,hf⟩
    obtain ⟨r,hr,h₁,h₂,h₃⟩ := choose_factor N hd
    by_contra! h
    exact hf (failure hw hs ha hq hn hr (h₁.trans_le h) h₂ h₃)

def Criterion (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∃ q, Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔
          ∃ N : ℕ, 0 < N ∧ ∃ δ : ℝ, 0 < δ ∧ ¬ Failure A (values L M g₀ K v) N δ) ∧
        (∀ N : ℕ, 0 < N → ∀ r : ℝ, 0 < r → r < q → ∀ δ : ℝ,
          expense N * (1-r) ≤ δ → 1/2 < r^(period N) → Failure A (values L M g₀ K v) N δ)

theorem su2_criterion : FixedObservableLimit Criterion := by
  obtain ⟨L₀,h⟩ := su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,fun A ha => ?_⟩
  obtain ⟨q,hq,_⟩ := hx A ha
  exact ⟨q,hq,alternative hw hs ha hq,fun _ hn _ hr hu _ => failure hw hs ha hq hn hr hu⟩

#print axioms fast_sum
#print axioms avoid
#print axioms alternative
#print axioms su2_criterion
end
end SpatialRank
