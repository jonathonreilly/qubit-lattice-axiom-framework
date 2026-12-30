import Ladder
import Budget
import Application

namespace GapChain.ShortSteps
open Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

/-- Failure of the specific scalar conclusion forces every permitted
scale eventually above the upper endpoint, at the calibrated β. -/
theorem escape {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}
    (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {A : ℕ} (hA : 0 < A) (hbad : ¬ Gapped S (262144*A)) :
    ∀ᶠ j in atTop, ∀ k, size k ≤ A*L^(K j : ℕ) → reaches k (betaAt L M (K j) g₀) := by
  have hn : ¬ Occurs ordinary L M g₀ K A :=
    fun ho => hbad (conclude hL h (from_ordinary hL h hA ho))
  unfold Occurs at hn
  filter_upwards [not_frequently.mp hn] with j hj
  intro k hk
  refine ⟨h.beta_pos j, ?_⟩
  by_contra! hl
  apply hj
  refine ⟨size k, (sizes k).1, hk, ?_⟩
  have ht := (pressure_le (by norm_num : (0:ℝ) < 65/64)).mp hl.le
  exact ht.trans (mul_le_mul_of_nonneg_right (by norm_num) (Wilson.partition_pos _ _).le)

/-- Every individual size is eventually allowed by the physical cutoff. -/
theorem all_reached {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} (hL : 2 ≤ L)
    (hmono : StrictMono fun j => (K j : ℕ))
    (h : ∀ᶠ j in atTop, ∀ k, size k ≤ 1920*L^(K j : ℕ) → reaches k (betaAt L M (K j) g₀)) :
    ∀ k, ∃ b, reaches k b := by
  intro k
  obtain ⟨j,hj,hk⟩ := (h.and (hmono.tendsto_atTop (eventually_ge_atTop (size k)))).exists
  refine ⟨_,hj k ?_⟩
  calc
    size k ≤ (K j : ℕ) := hk
    _ ≤ 2^(K j : ℕ) := by
      have hpow (m : ℕ) : m < 2^m := by
        induction m with
        | zero => decide
        | succ m ih => rw [pow_succ]; omega
      exact (hpow _).le
    _ ≤ L^(K j : ℕ) := Nat.pow_le_pow_left hL _
    _ ≤ _ := Nat.le_mul_of_pos_left _ (by decide)

def Rapid (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) : Prop :=
  ∃ τ σ, firstTimes τ ∧ windows τ σ ∧
    ∀ᶠ j in atTop,
      let β := betaAt L M (K j) g₀
      let N := ⌈14*β⌉₊
      τ N ≤ β ∧ (∑ i ∈ Finset.range N, (high-low) / slopeAt σ i) < β ∧
        2 * ((Finset.range N).filter fun i => slopeAt σ i ≤ 1/60).card < N

theorem necessary {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K}
    {S : CumulantFamily} {X₂ X₄} (hL : Conventions.IsAdmissibleBlockingFactor L)
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hbad : ¬ Gapped S (262144*1920)) : Rapid L M g₀ K := by
  have h := hw.inputs
  have hmono : StrictMono fun j => (K j : ℕ) := fun _ _ hij => h.strictMono hij
  have hp : 2 ≤ L := by have := hL.2; omega
  have hr := escape hL h (by decide : 0 < 1920) hbad
  obtain ⟨τ,ht⟩ := first_all (all_reached hp hmono hr)
  obtain ⟨σ,hs⟩ := ordered ht
  refine ⟨τ,σ,ht,hs,?_⟩
  have hc := hw.2.2.2.2.2.1
  filter_upwards [hr,hc.eventually (gt_mem_nhds calibration_bound)] with j hj hβ
  let β := betaAt L M (K j) g₀
  let N := ⌈14*β⌉₊
  have hb : 0 < β := h.beta_pos j
  have hlog : 0 < Real.log L := Real.log_pos (by exact_mod_cast (by omega : 1 < L))
  have hK : (0:ℝ) < ((K j : ℕ) : ℝ) := Nat.cast_pos.mpr (K j).property
  change β / ((K j:ℝ)*Real.log L) < 0.38 at hβ
  have hfit : size N ≤ 1920*L^(K j : ℕ) :=
    steps_fit (by omega) hb ((div_lt_iff₀ (mul_pos hK hlog)).mp hβ).le
  have hf : τ N ≤ β := by
    by_contra! hlate
    exact ((ht N).2.2 β hb hlate).not_ge (hj N hfit).2
  have hc' := (cumulative hs N).trans_lt (by linarith [(ht 0).1] : τ N - τ 0 < β)
  exact ⟨hf, hc', majority hs (Nat.le_ceil (14*β)) hc'⟩

/-- The entire ordered sequence in Rapid must work for every
sufficiently late index. It cannot be reselected after each cutoff. -/
def Alternative (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    (Gapped S (262144*1920) ∨ Rapid L M g₀ K)

theorem su2_alternative : FixedObservableLimit Alternative := by
  obtain ⟨L₀,h⟩ := su2
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,_⟩ := hlim g₀ hg₀
  refine ⟨K,v,ν,S,X₂,X₄,hw,?_⟩
  by_cases hg : Gapped S (262144*1920)
  · exact Or.inl hg
  · exact Or.inr (necessary hadm hw hg)

#print axioms escape
#print axioms all_reached
#print axioms necessary
#print axioms su2_alternative
end
end GapChain.ShortSteps
