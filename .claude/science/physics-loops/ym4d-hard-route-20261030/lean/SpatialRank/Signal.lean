import Superposition
import Wilson

/-! The same finite test can have fast early steps and a persistent
late violation at any factor strictly below the optimal factor. -/

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace SpatialRank
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    {A : DecompositionData} {S : CumulantFamily} {σ : TupleFunctional}

theorem positive_mean (ha : A.IsCanonical σ) {Z : PositiveSpan} {r a : ℝ} {t : ℕ}
    (h : ∀ x, 0 < a * Phase.defect (A.comp x) r Z t) : 0 < a * Phase.defect σ r Z t := by
  have := ha.compact
  have := ha.isProb
  have := inhabited ha
  let f x := a * Phase.defect (A.comp x) r Z t
  have hf : Continuous f := continuous_const.mul (Phase.continuous_defect ha r Z t)
  obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty hf.continuousOn
  have hi := hf.integrable_of_hasCompactSupport (μ := A.law) (HasCompactSupport.of_compactSpace _)
  have hb : f u ≤ ∫ x, f x ∂A.law := by
    simpa using integral_mono (integrable_const (μ := A.law) (f u)) hi
      (fun x => hu (Set.mem_univ x))
  rw [← mean_defect ha,← integral_const_mul]
  exact (h u).trans_le hb

theorem torus_sign (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (ha : A.IsCanonical (centredOf S)) {Z : PositiveSpan} {r a : ℝ} {t : ℕ}
    (h : ∀ x, 0 < a * Phase.defect (A.comp x) r Z t) :
    ∀ᶠ j in atTop, 0 < a * reading (values L M g₀ K v j) r Z t := by
  have ht := ((readout_limit hw Z (t+1)).sub ((readout_limit hw Z t).const_mul r)).const_mul a
  exact ht.eventually_const_lt (positive_mean ha h)

def Signal (A : DecompositionData) (F : ℕ → PositiveSpan → ℕ → ℝ) (a r : ℝ) (H : ℕ) :=
  ∃ (W : PositiveSpan) (k : ℕ), H < k ∧
    (∀ i : Fin H, ∀ x, Phase.defect (A.comp x) a W (i.val+1) < 0) ∧
    (∀ᶠ j in atTop, ∀ i : Fin H, reading (F j) a W (i.val+1) < 0) ∧
    ∀ t ≥ k, (∀ x, 0 < Phase.defect (A.comp x) r W t) ∧
      ∀ᶠ j in atTop, 0 < reading (F j) r W t

theorem signal (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hs : Rich S)
    (ha : A.IsCanonical (centredOf S)) {N : ℕ} {Z : PositiveSpan} {q r d : ℝ}
    (hd : 0 < d) (hz : ∀ x, Start Z N d (A.comp x)) (hq : Phase.Best A q)
    (hr : 0 < r) (hu : r < q) (H : ℕ) :
    Signal A (values L M g₀ K v) (1 - 1 / expense N) r H := by
  obtain ⟨m,hm⟩ := (finite_horizon hs ha hd hz H).exists
  obtain ⟨W,k,hk,he,hl⟩ := switch hs ha hq hr hu _ H hm
  refine ⟨W,k,hk,he,eventually_all.mpr (fun i => ?_),fun t ht => ?_⟩
  · have h := torus_sign hw ha (Z := W) (r := 1 - 1 / expense N) (a := -1) (t := i.val+1)
      (fun x => by rw [neg_one_mul,neg_pos]; exact he i x)
    simpa using h
  · have hh (x) : 0 < Phase.defect (A.comp x) r W t := by
      have h₀ : 0 < Phase.slope r (obs (A.comp x) W) k := div_pos (hl x) (pow_pos hr k)
      have h₁ := h₀.trans_le (Phase.increasing hr
        (Phase.obs_curved (Excitation.unique hs A ha x) W r) ht)
      have h₂ := (lt_div_iff₀ (pow_pos hr t)).mp h₁
      rw [zero_mul] at h₂
      exact h₂
    refine ⟨hh,?_⟩
    have h := torus_sign hw ha (Z := W) (r := r) (a := 1) (t := t)
      (fun x => by rw [one_mul]; exact hh x)
    simpa using h

def SignalResult (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧ Rich S ∧
    (∃ A : DecompositionData, A.IsCanonical (centredOf S)) ∧
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∃ a q : ℝ, 0 < a ∧ a < 1 ∧ Phase.Best A q ∧
        ((∃ m : ℝ, 0 < m ∧ ∃ x, HasMassGap (A.comp x) m) ↔ q < 1) ∧
        ∀ r : ℝ, 0 < r → r < q → ∀ H, Signal A (values L M g₀ K v) a r H

theorem su2_signals : FixedObservableLimit SignalResult := by
  obtain ⟨L₀,h⟩ := su2_windows
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,X,hx⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hA,fun A ha => ?_⟩
  obtain ⟨N,d,hd,hz,_⟩ := hx A ha
  obtain ⟨Y,hy⟩ := common_entry hs
  obtain ⟨q,hq⟩ := Phase.optimum ha (Excitation.unique hs A ha) (hy A ha)
  have hc : 1 < expense N := by unfold expense Momentum.costAt; linarith [Nat.cast_nonneg (α := ℝ) N]
  have hp := (constants N).1
  refine ⟨1 - 1 / expense N,q,sub_pos.mpr ?_,sub_lt_self _ (by positivity),hq,
    Phase.positive_iff hs ha hq,fun r hr hu => signal hw hs ha hd hz hq hr hu⟩
  rwa [div_lt_iff₀ hp,one_mul]

#print axioms positive_mean
#print axioms torus_sign
#print axioms signal
#print axioms su2_signals
end
end SpatialRank
