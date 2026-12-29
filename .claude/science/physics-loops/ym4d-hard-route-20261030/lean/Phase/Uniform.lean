import Optimum

/-! A single witness forces failure at every later age. The torus
cutoff may depend on that age. There is no phase parameter in
the spectral factor extracted from the shifted moments. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData}

theorem persistent {σ : TupleFunctional} (hs : HasUniqueVacuum σ)
    {Z : PositiveSpan} {r δ : ℝ} (hr : 0 < r) (hδ : δ ≤ defect σ r Z 0) (k : ℕ) :
    δ * r^k ≤ defect σ r Z k := by
  have ht := obs_curved hs Z r
  refine (le_div_iff₀ (pow_pos hr k)).mp ?_
  have h0 : δ ≤ slope r (obs σ Z) 0 := by simpa [slope,defect] using hδ
  exact h0.trans (increasing hr ht (Nat.zero_le k))

def Slow (A : DecompositionData) (C : ℕ → PositiveSpan → ℕ → ℝ) (r : ℝ) :=
  ∃ (Z : PositiveSpan) (δ : ℝ), 0 < δ ∧ ∀ k : ℕ,
    (∀ ξ, δ * r^k ≤ defect (A.comp ξ) r Z k) ∧
    ∀ᶠ j in atTop, δ * r^k / 2 < diff (C j Z) (k+1) - r * diff (C j Z) k

theorem uniform {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {X₂ : TestSpaces.SepTupleOfCard 2} {X₄ : TestSpaces.SepTupleOfCard 4}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (h : Rich S)
    (ha : A.IsCanonical (centredOf S)) {q : ℝ} (hq : Best A q)
    {r : ℝ} (hr : 0 < r) (hu : r < q) : Slow A (values L M g₀ K v) r := by
  have := ha.compact
  have := ha.isProb
  have hs := Excitation.unique h A ha
  have hm : 0 < -Real.log r / 2 := half_pos (neg_pos.mpr (Real.log_neg hr (hu.trans_le hq.2.1)))
  have he : Real.exp (-(-Real.log r / 2))^2 = r := by
    rw [sq,← Real.exp_add,show -(-Real.log r / 2) + -(-Real.log r / 2) = Real.log r by ring,
      Real.exp_log hr]
  have bad : ¬∃ ξ, HasMassGap (A.comp ξ) (-Real.log r / 2) := by
    rw [← trial_iff h ha hm, best_rates h ha hq hm,he]
    exact hu.not_ge
  obtain ⟨_,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  obtain ⟨Z,δ,hδ,hZ⟩ := witness ha hs (fun ξ => (hp A ha ξ).clustering) hm bad
  rw [he] at hZ
  refine ⟨Z,δ,hδ,fun k => ?_⟩
  have hk (ξ) := persistent (hs ξ) hr (hZ ξ) k
  refine ⟨hk,?_⟩
  have hi (i) : Integrable (fun ξ => obs (A.comp ξ) Z i) A.law :=
    (average ha Z i).1.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hl : δ * r^k ≤ obs (centredOf S) Z (k+1) - r * obs (centredOf S) Z k := by
    rw [← (average ha Z (k+1)).2,← (average ha Z k).2,← integral_const_mul,
      ← integral_sub (hi _) ((hi _).const_mul _)]
    have hmono := integral_mono (integrable_const (μ := A.law) (δ * r^k))
      ((hi (k+1)).sub ((hi k).const_mul r)) hk
    simpa using hmono
  have lim := (readout_limit hw Z (k+1)).sub ((readout_limit hw Z k).const_mul r)
  exact lim.eventually_const_lt ((half_lt_self (mul_pos hδ (pow_pos hr k))).trans_le hl)

def Result (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    ∃ (A : DecompositionData) (D : SystemsWithFiveBounds.LimitConstants) (q : ℝ),
      A.IsCanonical (centredOf S) ∧ D.Valid ∧ Best A q ∧
      (∀ ξ, Moving (A.comp ξ) ∧ ∃ T : ConfigSpace.FlatSequence,
        SystemsWithFiveBounds.HasSchwingerSequence (A.comp ξ) T ∧
        SystemsWithFiveBounds.OSAxioms D T) ∧
      ((∃ m : ℝ, 0 < m ∧ ∃ ξ, HasMassGap (A.comp ξ) m) ↔ q < 1) ∧
      (∀ m : ℝ, 0 < m →
        (Trial (centredOf S) m ↔ q ≤ Real.exp (-m)^2) ∧
        (Trial (centredOf S) m ↔ ∃ ξ, HasMassGap (A.comp ξ) m) ∧
        ((∃ ξ, HasMassGap (A.comp ξ) m) ↔
          ∀ Z, ∃ ξ, defect (A.comp ξ) (Real.exp (-m)^2) Z 0 ≤ 0)) ∧
      (∀ r : ℝ, 0 < r → r < q → Slow A (values L M g₀ K v) r)

theorem su2 : FixedObservableLimit Result := by
  obtain ⟨L₀,h⟩ := Excitation.su2
  refine ⟨L₀,fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd hL
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hs,_,_,Z,_,_,_,hallA⟩ := hlim g₀ hg
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  have hcopy := hw
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,A,D,hD,hA,hseq,_⟩ := hcopy
  obtain ⟨all,_,_⟩ := hallA A hA
  obtain ⟨q,hq⟩ := optimum hA (fun x => (all x).1) (fun x => (all x).2.1)
  exact ⟨A,D,q,hA,hD,hq,fun ξ => ⟨moving (all ξ).1 (all ξ).2.1,hseq ξ⟩,
    positive_iff hs hA hq,fun m hm => ⟨best_rates hs hA hq hm,trial_iff hs hA hm,select hs hA hm⟩,
    fun r hr hu => uniform hw hs hA hq hr hu⟩

#print axioms persistent
#print axioms uniform
#print axioms su2
end
end Phase
