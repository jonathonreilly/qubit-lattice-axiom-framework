import Thermal.LocalGap
import Thermal.SwapScale

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
noncomputable section

open YangMills YangMills.Construction SeparatedTuples LimitTheorem

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- Any fixed multiple of β is eventually smaller than
every fixed positive physical length measured in links. -/
theorem beta_fits (hL : Conventions.IsAdmissibleBlockingFactor L) {X₂ X₄}
    (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {A δ : ℝ} (ha : 0 < A) (hd : 0 < δ) :
    ∀ᶠ j in atTop, mesh L K j * (A * betaAt L M (K j) g₀) ≤ δ := by
  have hl : 2 ≤ L := by have := hL.2; omega
  have hg := scales_grow hl hw.inputs.strictMono (eventually_ge_atTop ⌈(A/δ)^2⌉₊)
  filter_upwards [hg,hw.2.2.2.2.2.1.eventually (gt_mem_nhds calibration_bound)] with j hj hc
  let N := (L:ℝ)^(K j:ℕ)
  have hl' : (1:ℝ) < L := by exact_mod_cast (show 1 < L by omega)
  have hn : 0 < N := pow_pos (by linarith) _
  have hk : 0 < (K j:ℝ) := Nat.cast_pos.mpr (K j).property
  have hs : (A/δ)^2 ≤ N := by
    change ⌈(A/δ)^2⌉₊ ≤ L^(K j:ℕ) at hj
    have hh := (Nat.le_ceil ((A/δ)^2)).trans (Nat.cast_le.mpr hj)
    simpa only [Nat.cast_pow,N] using hh
  have hh : A ≤ Real.sqrt N * δ := (div_le_iff₀ hd).mp
    ((sq_le_sq₀ (div_pos ha hd).le (Real.sqrt_nonneg _)).mp
      (hs.trans_eq (Real.sq_sqrt hn.le).symm))
  have hb : betaAt L M (K j) g₀ ≤ Real.sqrt N := by
    change betaAt L M (K j) g₀ / ((K j:ℝ)*Real.log L) < 0.38 at hc
    have hb' := (div_lt_iff₀ (mul_pos hk (Real.log_pos hl'))).mp hc
    have hm := Real.log_le_sub_one_of_pos (Real.sqrt_pos.mpr hn)
    rw [Real.log_sqrt hn.le,show Real.log N = (K j:ℝ)*Real.log L from Real.log_pow _ _] at hm
    linarith only [hm,hb',Real.sqrt_nonneg N]
  simp only [mesh,PeriodicLattice.meshSize,zpow_neg,zpow_natCast]
  change N⁻¹ * (A * betaAt L M (K j) g₀) ≤ δ
  apply (inv_mul_le_iff₀ hn).mpr
  have ht := mul_le_mul_of_nonneg_right hh (Real.sqrt_nonneg N)
  linarith only [ht,mul_le_mul_of_nonneg_left hb ha.le,
    congrArg (fun x => x*δ) (Real.sq_sqrt hn.le)]

#print axioms beta_fits
end
end GapChain.Thermal
