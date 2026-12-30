import ParityTorus
import Crossing

namespace GapChain.ShortSteps
open Filter
noncomputable section

theorem rare_sign {β : ℝ} (hb : 0 ≤ β) (V : ℕ) :
    1 - relative β ^ V ≤ V * (2 * Real.exp (-12*β)) := by
  have hq := relative_lt hb
  have h : 1 - relative β ≤ 2*Real.exp (-12*β) := by
    unfold relative
    rw [sub_le_comm, le_div_iff₀ (even_pos β)]
    unfold evenBase oddBase
    nlinarith [sq_nonneg (Real.exp (-12*β))]
  induction V with
  | zero => simp
  | succ V ih =>
    rw [pow_succ, Nat.cast_succ]
    nlinarith only [ih,h,mul_nonneg
      (sub_nonneg.mpr (pow_le_one₀ hq.1 hq.2.le (n := V))) (sub_nonneg.mpr hq.2.le)]

theorem freeze {β : ℝ} (hb : 0 ≤ β) {A L K n : ℕ} (hL : 0 < L)
    {ε : ℝ} (hε : 0 < ε) (hs : n ≤ A*L^K) (hlarge : 16*(A:ℝ)^4 ≤ ε*((K:ℝ)*Real.log L/5))
    (hcal : 0.35*((K:ℝ)*Real.log L) ≤ β) :
    1 - relative β ^ (sites (cube (2*n))*n) ≤ ε := by
  let V := sites (cube (2*n))*n
  have hp : (0:ℝ) < L := by exact_mod_cast hL
  have hv : (V:ℝ) = 8*(n:ℝ)^4 := by
    unfold V sites cube
    dsimp
    push_cast
    ring
  have he : 2*(V:ℝ) ≤ ε*Real.exp (12*β) := calc
    _ = 16*(n:ℝ)^4 := by rw [hv]; ring
    _ ≤ 16*((A:ℝ)*(L:ℝ)^K)^4 := by
      have : (n:ℝ) ≤ (A:ℝ)*(L:ℝ)^K := by exact_mod_cast hs
      gcongr
    _ = 16*(A:ℝ)^4 * ((L:ℝ)^K)^4 := by ring
    _ ≤ ε*Real.exp (K*Real.log L/5) * ((L:ℝ)^K)^4 :=
      mul_le_mul_of_nonneg_right (hlarge.trans (mul_le_mul_of_nonneg_left
        (by linarith [Real.add_one_le_exp ((K:ℝ)*Real.log L/5)]) hε.le)) (by positivity)
    _ = ε*Real.exp (K*Real.log L/5 + 4*(K*Real.log L)) := by
      rw [mul_assoc,Real.exp_add,show (4:ℝ) = ↑(4:ℕ) by norm_num,Real.exp_nat_mul,
        Real.exp_nat_mul,Real.exp_log hp]
    _ ≤ _ := mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (by linarith)) hε.le
  refine (rare_sign hb V).trans ?_
  rw [neg_mul,Real.exp_neg]
  have hp' := Real.exp_pos (12*β)
  field_simp
  linarith

theorem fixed_limit {β : ℝ} (hb : 0 ≤ β) :
    Tendsto (fun n : ℕ => relative β ^ (sites (cube (2*n))*n)) atTop (nhds 0) := by
  apply (tendsto_pow_atTop_nhds_zero_of_lt_one (relative_lt hb).1 (relative_lt hb).2).comp
  refine tendsto_atTop.2 fun m => ?_
  filter_upwards [eventually_ge_atTop m,eventually_gt_atTop 0] with n hn hp
  exact hn.trans (Nat.le_mul_of_pos_left _ (by unfold sites cube; dsimp; positivity))

variable {L : ℕ} (hL : 2 ≤ L) {K : ℕ → ℕ} (hK : StrictMono K)
    {β : ℕ → ℝ}
    (hc : Tendsto (fun j => β j / ((K j:ℝ)*Real.log L)) atTop
      (nhds (11 / (3*Real.pi^2))))
include hL hK hc

theorem uniform_freeze (A : ℕ) (B : ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ j in atTop, ∀ a, 0 ≤ a → β j - B ≤ a →
      ∀ n, n ≤ A*L^(K j) → 1 - relative a ^ (sites (cube (2*n))*n) ≤ ε := by
  have hl : 0 < Real.log L := Real.log_pos (by exact_mod_cast (by omega : 1 < L))
  have hlim : (0.36:ℝ) < 11 / (3*Real.pi^2) := by
    rw [lt_div_iff₀ (by positivity)]
    nlinarith [Real.pi_lt_d2,Real.pi_pos]
  obtain ⟨m,hm⟩ := exists_nat_gt (80*(A:ℝ)^4 / (ε*Real.log L))
  obtain ⟨p,hp⟩ := exists_nat_gt (100*B / Real.log L)
  filter_upwards [hc.eventually (lt_mem_nhds hlim),hK.tendsto_atTop (eventually_gt_atTop m),
    hK.tendsto_atTop (eventually_gt_atTop p)] with j hj hmj hpj
  intro a ha hshift n hs
  have hkp : (0:ℝ) < K j := Nat.cast_pos.mpr ((Nat.zero_le m).trans_lt hmj)
  have hc' := (lt_div_iff₀ (mul_pos hkp hl)).mp hj
  have hlarge : 16*(A:ℝ)^4 ≤ ε*((K j:ℝ)*Real.log L/5) := by
    have h' := hm.trans (by exact_mod_cast hmj : (m:ℝ) < K j)
    linarith only [(div_lt_iff₀ (mul_pos hε hl)).mp h']
  have hB := (div_lt_iff₀ hl).mp (hp.trans (by exact_mod_cast hpj : (p:ℝ) < K j))
  exact freeze ha (by omega : 0 < L) hε hs hlarge (by linarith only [hc',hshift,hB])

/-- Even allowing any fixed physical size factor A, the comparison
model eventually fails every ordinary two-volume test simultaneously. -/
theorem no_seed (A : ℕ) (B : ℝ) :
    ∀ᶠ j in atTop, ∀ a, ∀ ha : 0 ≤ a, β j - B ≤ a → ∀ n, 3 ≤ n → n ≤ A*L^(K j) →
      ¬ passes ((parityTorus ha).spectrum (cube (2*n))) n (1/22) := by
  filter_upwards [uniform_freeze hL hK hc A B (by norm_num : (0:ℝ) < 1/2)] with j hj
  intro a ha hshift n hn hs
  have hf := hj a ha hshift n hs
  intro hpass
  have hsmall := invert hn hpass (by norm_num) (by norm_num : (0:ℝ) ≤ 1/10)
    (by norm_num) (by norm_num)
  change (paritySpectrum ha (cube (2*n))).thermal n ≤ _ at hsmall
  rw [parity_thermal _ _ (by omega)] at hsmall
  linarith

#print axioms rare_sign
#print axioms freeze
#print axioms fixed_limit
#print axioms uniform_freeze
#print axioms no_seed
end
end GapChain.ShortSteps
