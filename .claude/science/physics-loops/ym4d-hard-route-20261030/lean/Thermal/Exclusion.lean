import Thermal.Envelope

namespace GapChain.Thermal
open ShortSteps Filter Topology
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem enough_level {q : ℕ} (hq : 448 ≤ q) {β : ℝ} (hβ : 0 < β)
    (hu : β ≤ 3/2 * (q:ℝ)) (hp : level (4^q) ≤ pressure (lengthAt q q) β) :
    Dense β q := by
  have hm := many_of_level (p := q) (q := q) hβ hp
  have hq' : (448:ℝ) ≤ q := by exact_mod_cast hq
  unfold Dense
  exact_mod_cast (show 2 * (missing (pressure (lengthAt q q)) β q q : ℝ) < q by linarith)

theorem fits_grow (hL : 2 ≤ L) (h : StrictMono K) (B Q : ℕ) :
    ∀ᶠ j in atTop, ∀ q, Fits B (L^(K j : ℕ)) q → Q ≤ q := by
  filter_upwards [scales_grow hL h (eventually_ge_atTop (16*(B*lengthAt Q Q)))] with j hj q hf
  change 16 * (B * lengthAt Q Q) ≤ L^(K j : ℕ) at hj
  by_contra! hlt
  have he : lengthAt q q ≤ lengthAt Q Q := by
    rw [diagonal, diagonal]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hlt.le)
  exact hf.2.not_ge ((Nat.mul_le_mul_left 16 (Nat.mul_le_mul_left B he)).trans hj)

theorem persistent (hL : 2 ≤ L) (h : Inputs L M g₀ K ν S)
    {D : ℝ} (hd : 0 < D) (hl : Lower L M g₀ K D) {B : ℕ} (hb : 0 < B) (r : ℕ) :
    ∀ᶠ j in atTop, ∀ q, 448 ≤ q → Fits B (L^(K j : ℕ)) q →
      betaAt L M (K j) g₀ ≤ 3/2 * (q:ℝ) → Dense (betaAt L M (K j) g₀) (q+r) := by
  have ht : Tendsto (fun i : ℕ => 10082 * level (4^i)) atTop (𝓝 0) := by
    have hv := (tendsto_pow_atTop_nhds_zero_of_lt_one
      (by norm_num : (0:ℝ) ≤ 1/16) (by norm_num)).comp
        (tendsto_pow_atTop_atTop_of_one_lt (by decide : 1 < (4:ℕ)))
    simpa only [mul_zero,Function.comp_apply,level] using hv.const_mul 10082
  obtain ⟨Q,hQ⟩ := eventually_atTop.1 (ht.eventually
    (gt_mem_nhds (Real.exp_pos (-D * ((16^r:ℕ):ℝ)))))
  filter_upwards [fits_grow hL h.strictMono B Q,lower_at_scale hd hl (by omega) (16^r)]
    with j hj hw q hq hf hu
  have hq' := hj q hf
  have hn := length_lower (by omega : 1 ≤ q+r) (by omega : 2 ≤ q+r)
  have he := hw _ hn (extend_size hb hf r)
  have hv := (hQ (q+r) (by omega)).trans he
  refine enough_level (by omega) (h.beta_pos j) (by push_cast; linarith) ?_
  exact le_of_mul_le_mul_left hv.le (by norm_num : (0:ℝ) < 10082)

theorem no_sparse (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S)
    {B : ℕ} (hb : 0 < B) (r : ℕ) : ¬ SparseLater L M g₀ K B r := by
  obtain ⟨D,hd,hl⟩ := lower_pressure hL h hr
  have he := persistent (by have := hL.2; omega) h hd hl hb r
  intro hs
  unfold SparseLater at hs
  obtain ⟨j,⟨q,hq,hf,hu,hn⟩,hj⟩ := (hs.and_eventually he).exists
  exact hn (hj q hq hf hu)

/-- Lower bound, exclusion, and a sufficient upper test on the same witnesses. -/
def Bounds (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧ (∃ D : ℝ, 0 < D ∧ Lower L M g₀ K D) ∧
    (∃ B : ℕ, 0 < B ∧ AtScale L M g₀ K B ∧ ∀ r, ¬ SparseLater L M g₀ K B r) ∧
    ∀ m, 0 < m → Upper L M g₀ K m →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)

theorem su2_bounds : FixedObservableLimit Bounds := by
  obtain ⟨L₀,h⟩ := su2_calibrated
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,B,hB,hs,_⟩ := hlim g₀ hg₀
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,lower_pressure hadm hw.inputs hr,
    ⟨B,hB,hs,no_sparse hadm hw.inputs hr hB⟩,fun _ => upper_gap hadm hw.inputs⟩

#print axioms enough_level
#print axioms fits_grow
#print axioms persistent
#print axioms no_sparse
#print axioms su2_bounds
end
end GapChain.Thermal
