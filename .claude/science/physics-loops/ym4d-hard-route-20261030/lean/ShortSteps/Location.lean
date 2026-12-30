import Onset
import Bracket

namespace GapChain.ShortSteps
open Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem at_or_before {τ : ℕ → ℝ} (ht : firstTimes τ) {i : ℕ} {β : ℝ}
    (hβ : 0 < β) (he : β ≤ τ i) : ordinary β (size i) := by
  have hl : pressure (size i) β ≤ high := by
    rcases he.eq_or_lt with he | he
    · rw [he,(ht i).2.1]
    · exact ((ht i).2.2 _ hβ he).le
  have hp := (pressure_le (by norm_num : (0:ℝ) < 65/64)).mp hl
  exact hp.trans (mul_le_mul_of_nonneg_right (by norm_num) (Wilson.partition_pos _ _).le)

def Bracketed (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (B : ℕ) (τ : ℕ → ℝ) : Prop :=
  ∀ᶠ j in atTop, ∃ i, straddles B (L^(K j : ℕ)) i ∧ τ i < betaAt L M (K j) g₀

theorem bracketed (hL : Conventions.IsAdmissibleBlockingFactor L) (h : Inputs L M g₀ K ν S)
    {B : ℕ} (hb : 0 < B) (hno : ∀ᶠ j in atTop, ¬ SmallBox L M g₀ K B j)
    {τ : ℕ → ℝ} (ht : firstTimes τ) : Bracketed L M g₀ K B τ := by
  have hp : 2 ≤ L := by have := hL.2; omega
  filter_upwards [hno,scales_grow hp h.strictMono (eventually_ge_atTop (B*size 0))] with j hj he
  obtain ⟨i,hi⟩ := straddle hb he
  exact ⟨i,hi,lt_of_not_ge fun hle =>
    hj ⟨size i,(sizes i).1,hi.1,Or.inl (at_or_before ht (h.beta_pos j) hle)⟩⟩

/-- Compare the remaining distance in coupling with the sum of
reciprocal responses in a fixed number r of subsequent steps. -/
def Covers (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (B : ℕ) (τ σ : ℕ → ℝ) (r : ℕ) : Prop :=
  ∃ᶠ j in atTop, ∃ i, straddles B (L^(K j : ℕ)) i ∧
    betaAt L M (K j) g₀ - τ i ≤ delay σ i r

theorem suffices_delay (hL : Conventions.IsAdmissibleBlockingFactor L) (h : Inputs L M g₀ K ν S)
    {B r : ℕ} (hb : 0 < B) {τ σ : ℕ → ℝ} (ht : firstTimes τ) (hs : windows τ σ)
    (hc : Covers L M g₀ K B τ σ r) : Gapped S (262144*2^r) := by
  apply conclude hL h
  apply from_ordinary hL h (by positivity)
  unfold Covers at hc
  refine hc.mono ?_
  rintro j ⟨i,hi,hw⟩
  exact ⟨size (i+r),(sizes _).1,front_size hb hi r,
    at_or_before ht (h.beta_pos j) (by linarith only [hw,delay_le hs i r])⟩

/-- Use one extraction for the obstruction and every upper test.
The crossing bound holds unconditionally. Covers is an open input. -/
def Located (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧ Rapid L M g₀ K ∧
    (∃ B : ℕ, 0 < B ∧ (∀ᶠ j in atTop, ¬ SmallBox L M g₀ K B j) ∧
      ∀ τ σ, firstTimes τ → windows τ σ → Bracketed L M g₀ K B τ ∧
        ∀ r, Covers L M g₀ K B τ σ r → Gapped S (262144*2^r)) ∧
    ∀ A : ℕ, 0 < A →
      (Occurs ordinary L M g₀ K A → Gapped S (262144*A)) ∧
      (Occurs signedTest L M g₀ K A → Gapped S (1024*A))

theorem su2_located : FixedObservableLimit Located := by
  obtain ⟨L₀,h⟩ := Excitation.select
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hp⟩ := hlim g₀ hg₀
  have hs := Excitation.rich hp
  have ht := lower_size hadm hw.inputs hs
  have hrapid := crossings hadm hw ht
  obtain ⟨B,hB,hno⟩ := ht
  refine ⟨K,v,ν,S,X₂,X₄,hw,hs,hrapid,⟨B,hB,hno,fun τ σ hτ hσ =>
    ⟨bracketed hadm hw.inputs hB hno hτ,fun _ => suffices_delay hadm hw.inputs hB hτ hσ⟩⟩,
    fun _ ha => ⟨fun ho => conclude hadm hw.inputs (from_ordinary hadm hw.inputs ha ho),
      fun ho => conclude hadm hw.inputs (from_signed hw.inputs ha ho)⟩⟩

#print axioms at_or_before
#print axioms bracketed
#print axioms suffices_delay
#print axioms su2_located
end
end GapChain.ShortSteps
