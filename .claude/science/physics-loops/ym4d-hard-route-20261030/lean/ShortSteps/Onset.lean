import Threshold
import Calibration

namespace GapChain.ShortSteps
open Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

/-- The ordered sequence fits even inside every fixed positive
fraction of the physical scale. The slack 3/8 < 0.38 absorbs B. -/
theorem inside {L : ℕ} (hL : 2 ≤ L) {K : ℕ → ℕ+} (hK : StrictMono K)
    {β : ℕ → ℝ} (hp : ∀ j, 0 < β j)
    (hc : Tendsto (fun j => β j / ((K j:ℝ)*Real.log L)) atTop
      (nhds (11 / (3*Real.pi^2)))) (B : ℕ) :
    ∀ᶠ j in atTop, B*size ⌈14*β j⌉₊ ≤ L^(K j : ℕ) := by
  have hlim : 11 / (3*Real.pi^2) < (3/8:ℝ) := by
    rw [div_lt_iff₀ (by positivity)]
    nlinarith [Real.pi_gt_d2]
  have hde : ∀ᶠ d : ℕ in atTop, B*1920 ≤ L^d :=
    tendsto_pow_atTop_atTop_of_one_lt (show 1 < L by omega) (eventually_ge_atTop (B*1920))
  obtain ⟨d,hd⟩ := hde.exists
  have hm : StrictMono fun j => (K j : ℕ) := fun _ _ hij => hK hij
  filter_upwards [hc.eventually (gt_mem_nhds hlim),
    hm.tendsto_atTop (eventually_ge_atTop (76*d))] with j hj hk
  change 76*d ≤ (K j:ℕ) at hk
  change β j / ((K j:ℝ)*Real.log L) < 3/8 at hj
  have hl : 0 < Real.log L := Real.log_pos (by exact_mod_cast (by omega : 1 < L))
  have hk' : (0:ℝ) < ((K j : ℕ) : ℝ) := Nat.cast_pos.mpr (K j).property
  have hb := (div_lt_iff₀ (mul_pos hk' hl)).mp hj
  have hkd : (76:ℝ)*d ≤ ((K j : ℕ) : ℝ) := by exact_mod_cast hk
  have he : d ≤ (K j:ℕ) := by omega
  have hr : β j ≤ 0.38 * (↑((K j:ℕ)-d) * Real.log L) := by
    rw [Nat.cast_sub he]
    linarith only [hb,mul_le_mul_of_nonneg_right hkd hl.le]
  refine (Nat.mul_le_mul_left B (steps_fit (by omega) (hp j) hr)).trans ?_
  rw [← mul_assoc]
  exact (Nat.mul_le_mul_right _ hd).trans_eq (by rw [← pow_add,Nat.add_sub_of_le he])

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem reaches_small (h : Inputs L M g₀ K ν S) {B j : ℕ}
    (hj : ¬ SmallBox L M g₀ K B j) {k : ℕ} (hk : B*size k ≤ L^(K j : ℕ)) :
    reaches k (betaAt L M (K j) g₀) := by
  refine ⟨h.beta_pos j,?_⟩
  by_contra! hl
  apply hj
  refine ⟨size k,(sizes k).1,hk,Or.inl ?_⟩
  have ht := (pressure_le (by norm_num : (0:ℝ) < 65/64)).mp hl.le
  exact ht.trans (mul_le_mul_of_nonneg_right (by norm_num) (Wilson.partition_pos _ _).le)

/-- No failure-of-gap premise. The large action responses already
occur below the physical length, from nontriviality alone. -/
theorem crossings {X₂ X₄} (hL : Conventions.IsAdmissibleBlockingFactor L)
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (hth : Threshold L M g₀ K) : Rapid L M g₀ K := by
  obtain ⟨B,_,hB⟩ := hth
  have h := hw.inputs
  have hp : 2 ≤ L := by have := hL.2; omega
  have hall (k : ℕ) : ∃ b, reaches k b := by
    obtain ⟨j,hj,hk⟩ := (hB.and (scales_grow hp h.strictMono
      (eventually_ge_atTop (B*size k)))).exists
    exact ⟨_,reaches_small h hj hk⟩
  obtain ⟨τ,ht⟩ := first_all hall
  obtain ⟨σ,hs⟩ := ordered ht
  refine ⟨τ,σ,ht,hs,?_⟩
  filter_upwards [hB,inside hp h.strictMono h.beta_pos hw.2.2.2.2.2.1 B] with j hj hfit
  let β := betaAt L M (K j) g₀
  let N := ⌈14*β⌉₊
  have hf : τ N ≤ β := by
    by_contra! hlate
    exact ((ht N).2.2 β (h.beta_pos j) hlate).not_ge (reaches_small h hj hfit).2
  have hc := (cumulative hs N).trans_lt (by linarith [(ht 0).1] : τ N - τ 0 < β)
  exact ⟨hf,hc,majority hs (Nat.le_ceil (14*β)) hc⟩

#print axioms inside
#print axioms reaches_small
#print axioms crossings
end
end GapChain.ShortSteps
