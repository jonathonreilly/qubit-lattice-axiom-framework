import Thermal.Scale
import ShortSteps.Location

/-! Physical sizes and the calibrated sequence from the fixed-observable limit. -/

namespace GapChain.Thermal
open ShortSteps Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def Dense (β : ℝ) (q : ℕ) : Prop :=
  2 * missing (pressure (lengthAt q q)) β q q < q

def AtScale (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (B : ℕ) : Prop :=
  ∀ᶠ j in atTop, ∃ q : ℕ, 448 ≤ q ∧ Fits B (L^(K j : ℕ)) q ∧
    betaAt L M (K j) g₀ ≤ 3/2 * (q:ℝ) ∧ Dense (betaAt L M (K j) g₀) q

theorem calibrated {X₂ X₄} (hL : 2 ≤ L)
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {B : ℕ} (hB : 0 < B) (hno : ∀ᶠ j in atTop, ¬ SmallBox L M g₀ K B j) :
    AtScale L M g₀ K B := by
  have h := hw.inputs
  have hl : 11 / (3*Real.pi^2) < (3/8:ℝ) := by
    rw [div_lt_iff₀ (by positivity)]
    nlinarith [Real.pi_gt_d2]
  let Q := max 448 ⌈Real.log (B*24) + 3⌉₊
  have hsize := scales_grow hL h.strictMono (eventually_ge_atTop (B * lengthAt Q Q))
  filter_upwards [hno,hsize,hw.2.2.2.2.2.1.eventually (gt_mem_nhds hl)] with j hj hs hc
  change B * lengthAt Q Q ≤ L^(K j : ℕ) at hs
  obtain ⟨q,hq,hf⟩ := fit_large hB hs
  have hq' : 448 ≤ q := (le_max_left _ _).trans hq
  have hq'' : Real.log (B*24) + 3 ≤ q :=
    (Nat.le_ceil _).trans (Nat.cast_le.mpr ((le_max_right _ _).trans hq))
  let β := betaAt L M (K j) g₀
  change β / ((K j:ℝ)*Real.log L) < 3/8 at hc
  have hlog : 0 < Real.log L := Real.log_pos (by exact_mod_cast (by omega : 1 < L))
  have hk : 0 < (K j:ℝ) := Nat.cast_pos.mpr (K j).property
  have hu : β ≤ 3/2 * (q:ℝ) := by
    have he := (div_lt_iff₀ (mul_pos hk hlog)).mp hc
    have hm := log_size hB (by omega : 0 < L) hf hq''
    linarith
  have hbad : ¬ ordinary β (lengthAt q q) := fun ht =>
    hj ⟨_,length_lower (by omega : 1 ≤ q) (by omega : 2 ≤ q),hf.1,Or.inl ht⟩
  exact ⟨q,hq',hf,hu,majority hq' (h.beta_pos j) hu hbad⟩

def SparseLater (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (B r : ℕ) : Prop :=
  ∃ᶠ j in atTop, ∃ q : ℕ, 448 ≤ q ∧ Fits B (L^(K j : ℕ)) q ∧
    betaAt L M (K j) g₀ ≤ 3/2 * (q:ℝ) ∧ ¬ Dense (betaAt L M (K j) g₀) (q+r)

theorem enough (h : Inputs L M g₀ K ν S) {B r : ℕ} (hB : 0 < B)
    (hf : SparseLater L M g₀ K B r) : Occurs ordinary L M g₀ K (16^r) := by
  unfold SparseLater at hf
  refine hf.mono ?_
  rintro j ⟨q,hq,hs,hu,hd⟩
  have hl := extend_size hB hs r
  refine ⟨_,length_lower (by omega : 1 ≤ q+r) (by omega : 2 ≤ q+r),hl,?_⟩
  by_contra hbad
  exact hd (majority (q := q+r) (by omega) (h.beta_pos j) (by push_cast; linarith) hbad)

def Calibrated (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧ ∃ B : ℕ, 0 < B ∧ AtScale L M g₀ K B ∧
      ∀ r, SparseLater L M g₀ K B r → Gapped S (262144*16^r)

/-- The occurrence of dense bands is unconditional. Loss of density
at a bounded multiple of this size is an open sufficient condition. -/
theorem su2_calibrated : FixedObservableLimit Calibrated := by
  obtain ⟨L₀,h⟩ := su2_located
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_,⟨B,hB,hno,_⟩,hg⟩ := hlim g₀ hg₀
  have hl : 2 ≤ L := le_trans (by decide : 2 ≤ 13) ((le_max_right ..).trans hL)
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,B,hB,calibrated hl hw hB hno,
    fun r hs => (hg (16^r) (by positivity)).1 (enough hw.inputs hB hs)⟩

#print axioms calibrated
#print axioms enough
#print axioms su2_calibrated
end
end GapChain.Thermal
